# numeric_extra:pcg-c — справка по методам

Закреплённая версия исходников: `snapshot 83252d9c23df`. Лицензия: Apache-2.0 OR MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_a81c2d614052124c"></a>
## `pcg32_advance`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `delta` | `c.uint64_t` | — |

```c
extern void pcg32_advance ( uint64_t delta )
```

**Native result:** `void`.

**Форма вызова [`pcg32_advance`](../random.lm2#L1383):**

```lm2
random\pcg_c\pcg32_advance(input_delta)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:2497](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2497)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e504df620dea81e7"></a>
## `pcg32_boundedrand`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bound` | `c.uint32_t` | — |

```c
extern uint32_t pcg32_boundedrand ( uint32_t bound )
```

**Native result:** `uint32_t`.

**Форма вызова [`pcg32_boundedrand`](../random.lm2#L1321):**

```lm2
random\pcg_c\pcg32_boundedrand(input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:2495](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2495)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6cacf3f78955b313"></a>
## `pcg32_random`

### Аргументы

Без аргументов.

```c
extern uint32_t pcg32_random ( void )
```

**Native result:** `uint32_t`.

**Форма вызова [`pcg32_random`](../random.lm2#L2447):**

```lm2
random\pcg_c\pcg32_random()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [pcg_variants.h:2494](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2494)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5971cc980d84298c"></a>
## `pcg32_srandom`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `seed` | `c.uint64_t` | — |
| `seq` | `c.uint64_t` | — |

```c
extern void pcg32_srandom ( uint64_t seed , uint64_t seq )
```

**Native result:** `void`.

**Форма вызова [`pcg32_srandom`](../random.lm2#L1393):**

```lm2
random\pcg_c\pcg32_srandom(input_seed input_seq)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:2496](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2496)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_74bbb2706c65b166"></a>
## `pcg64_advance`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `delta` | `c.pcg128_t` | — |

```c
extern void pcg64_advance ( pcg128_t delta )
```

**Native result:** `void`.

**Форма вызова [`pcg64_advance`](../random.lm2#L1200):**

```lm2
random\pcg_c\pcg64_advance(input_delta)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:2503](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2503)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ee018d3b2a88ffb2"></a>
## `pcg64_boundedrand`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bound` | `c.uint64_t` | — |

```c
extern uint64_t pcg64_boundedrand ( uint64_t bound )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg64_boundedrand`](../random.lm2#L1375):**

```lm2
random\pcg_c\pcg64_boundedrand(input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:2501](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2501)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8a8c907238750d0e"></a>
## `pcg64_random`

### Аргументы

Без аргументов.

```c
extern uint64_t pcg64_random ( void )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg64_random`](../random.lm2#L2455):**

```lm2
random\pcg_c\pcg64_random()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [pcg_variants.h:2500](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2500)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f92079e77ad6691a"></a>
## `pcg64_srandom`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `seed` | `c.pcg128_t` | — |
| `seq` | `c.pcg128_t` | — |

```c
extern void pcg64_srandom ( pcg128_t seed , pcg128_t seq )
```

**Native result:** `void`.

**Форма вызова [`pcg64_srandom`](../random.lm2#L1210):**

```lm2
random\pcg_c\pcg64_srandom(input_seed input_seq)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:2502](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2502)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6ccb3ebc25abf562"></a>
## `pcg_advance_lcg_128`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `c.pcg128_t` | — |
| `delta` | `c.pcg128_t` | — |
| `cur_mult` | `c.pcg128_t` | — |
| `cur_plus` | `c.pcg128_t` | — |

```c
extern pcg128_t pcg_advance_lcg_128 ( pcg128_t state , pcg128_t delta , pcg128_t cur_mult , pcg128_t cur_plus )
```

**Native result:** `pcg128_t`.

**Форма вызова [`pcg_advance_lcg_128`](../random.lm2#L1239):**

```lm2
random\pcg_c\pcg_advance_lcg_128(input_state input_delta input_cur_mult input_cur_plus)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:400](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L400)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_952fea5211ca5731"></a>
## `pcg_advance_lcg_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `c.uint16_t` | — |
| `delta` | `c.uint16_t` | — |
| `cur_mult` | `c.uint16_t` | — |
| `cur_plus` | `c.uint16_t` | — |

```c
extern uint16_t pcg_advance_lcg_16 ( uint16_t state , uint16_t delta , uint16_t cur_mult , uint16_t cur_plus )
```

Многоступенчатые function продвижения (переход вперед, возврат назад)

Используемый здесь method основан на книге Брауна «Генерация случайных чисел с произвольным stride», Труды Американского ядерного общества (ноябрь 1994).  Алгоритм очень похож на быстрое возведение в степень.

Несмотря на то, что дельта — это integer без знака, мы можем передать integer со знаком, чтобы вернуться назад, оно будет просто "the long way round".

**Native result:** `uint16_t`.

**Форма вызова [`pcg_advance_lcg_16`](../random.lm2#L1289):**

```lm2
random\pcg_c\pcg_advance_lcg_16(input_state input_delta input_cur_mult input_cur_plus)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg-advance-16.c:33](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/src/pcg-advance-16.c#L33) · [pcg_variants.h:392](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L392)


<a id="method-capi_e000c6683127fa83"></a>
## `pcg_advance_lcg_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `c.uint32_t` | — |
| `delta` | `c.uint32_t` | — |
| `cur_mult` | `c.uint32_t` | — |
| `cur_plus` | `c.uint32_t` | — |

```c
extern uint32_t pcg_advance_lcg_32 ( uint32_t state , uint32_t delta , uint32_t cur_mult , uint32_t cur_plus )
```

Многоступенчатые function продвижения (переход вперед, возврат назад)

Используемый здесь method основан на книге Брауна «Генерация случайных чисел с произвольным stride», Труды Американского ядерного общества (ноябрь 1994).  Алгоритм очень похож на быстрое возведение в степень.

Несмотря на то, что дельта — это integer без знака, мы можем передать integer со знаком, чтобы вернуться назад, оно будет просто "the long way round".

**Native result:** `uint32_t`.

**Форма вызова [`pcg_advance_lcg_32`](../random.lm2#L1346):**

```lm2
random\pcg_c\pcg_advance_lcg_32(input_state input_delta input_cur_mult input_cur_plus)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg-advance-32.c:33](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/src/pcg-advance-32.c#L33) · [pcg_variants.h:394](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L394)


<a id="method-capi_ca9649cb98eec0d8"></a>
## `pcg_advance_lcg_64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `c.uint64_t` | — |
| `delta` | `c.uint64_t` | — |
| `cur_mult` | `c.uint64_t` | — |
| `cur_plus` | `c.uint64_t` | — |

```c
extern uint64_t pcg_advance_lcg_64 ( uint64_t state , uint64_t delta , uint64_t cur_mult , uint64_t cur_plus )
```

Многоступенчатые function продвижения (переход вперед, возврат назад)

Используемый здесь method основан на книге Брауна «Генерация случайных чисел с произвольным stride», Труды Американского ядерного общества (ноябрь 1994).  Алгоритм очень похож на быстрое возведение в степень.

Несмотря на то, что дельта — это integer без знака, мы можем передать integer со знаком, чтобы вернуться назад, оно будет просто "the long way round".

**Native result:** `uint64_t`.

**Форма вызова [`pcg_advance_lcg_64`](../random.lm2#L1424):**

```lm2
random\pcg_c\pcg_advance_lcg_64(input_state input_delta input_cur_mult input_cur_plus)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg-advance-64.c:33](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/src/pcg-advance-64.c#L33) · [pcg_variants.h:396](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L396)


<a id="method-capi_99c5fdabb60cd9ad"></a>
## `pcg_advance_lcg_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `c.uint8_t` | — |
| `delta` | `c.uint8_t` | — |
| `cur_mult` | `c.uint8_t` | — |
| `cur_plus` | `c.uint8_t` | — |

```c
extern uint8_t pcg_advance_lcg_8 ( uint8_t state , uint8_t delta , uint8_t cur_mult , uint8_t cur_plus )
```

Многоступенчатые function продвижения (переход вперед, возврат назад)

Многоступенчатые function продвижения (переход вперед, возврат назад)

Используемый здесь method основан на книге Брауна «Генерация случайных чисел с произвольным stride», Труды Американского ядерного общества (ноябрь 1994).  Алгоритм очень похож на быстрое возведение в степень.

Несмотря на то, что дельта — это integer без знака, мы можем передать integer со знаком, чтобы вернуться назад, оно будет просто "the long way round".

**Native result:** `uint8_t`.

**Форма вызова [`pcg_advance_lcg_8`](../random.lm2#L1476):**

```lm2
random\pcg_c\pcg_advance_lcg_8(input_state input_delta input_cur_mult input_cur_plus)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg-advance-8.c:33](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/src/pcg-advance-8.c#L33) · [pcg_variants.h:388](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L388) · [pcg_variants.h:390](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L390)


<a id="method-capi_315539de2b3d6c0e"></a>
## `pcg_mcg_128_advance_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_128_74d4358782` | — |
| `delta` | `c.pcg128_t` | — |

```c
inline void pcg_mcg_128_advance_r ( struct pcg_state_128 * rng , pcg128_t delta )
```

**Native result:** `void`.

**Форма вызова [`pcg_mcg_128_advance_r`](../random.lm2#L1516):**

```lm2
random\pcg_c\pcg_mcg_128_advance_r(input_rng input_delta)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:625](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L625)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4e620ae50ec0a2a3"></a>
## `pcg_mcg_128_rxs_m_64_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_128_74d4358782` | — |
| `bound` | `c.uint64_t` | — |

```c
inline uint64_t pcg_mcg_128_rxs_m_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_mcg_128_rxs_m_64_boundedrand_r`](../random.lm2#L1562):**

```lm2
random\pcg_c\pcg_mcg_128_rxs_m_64_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:2069](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2069)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_77d9402eeed530c2"></a>
## `pcg_mcg_128_rxs_m_64_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_128_74d4358782` | — |

```c
inline uint64_t pcg_mcg_128_rxs_m_64_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_mcg_128_rxs_m_64_random_r`](../random.lm2#L624):**

```lm2
random\pcg_c\pcg_mcg_128_rxs_m_64_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:2061](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2061)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_485f42077a7dbeab"></a>
## `pcg_mcg_128_srandom_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_128_74d4358782` | — |
| `initstate` | `c.pcg128_t` | — |

```c
inline void pcg_mcg_128_srandom_r ( struct pcg_state_128 * rng , pcg128_t initstate )
```

**Native result:** `void`.

**Форма вызова [`pcg_mcg_128_srandom_r`](../random.lm2#L1538):**

```lm2
random\pcg_c\pcg_mcg_128_srandom_r(input_rng input_initstate)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:812](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L812)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2ea24c83e6ecc7c5"></a>
## `pcg_mcg_128_step_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_128_74d4358782` | — |

```c
inline void pcg_mcg_128_step_r ( struct pcg_state_128 * rng )
```

**Native result:** `void`.

**Форма вызова [`pcg_mcg_128_step_r`](../random.lm2#L687):**

```lm2
random\pcg_c\pcg_mcg_128_step_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:618](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L618)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e011c8c5d78fca7c"></a>
## `pcg_mcg_128_xsh_rr_64_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_128_74d4358782` | — |
| `bound` | `c.uint64_t` | — |

```c
inline uint64_t pcg_mcg_128_xsh_rr_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_mcg_128_xsh_rr_64_boundedrand_r`](../random.lm2#L1568):**

```lm2
random\pcg_c\pcg_mcg_128_xsh_rr_64_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1480](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1480)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0aa19787a855ab51"></a>
## `pcg_mcg_128_xsh_rr_64_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_128_74d4358782` | — |

```c
inline uint64_t pcg_mcg_128_xsh_rr_64_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_mcg_128_xsh_rr_64_random_r`](../random.lm2#L629):**

```lm2
random\pcg_c\pcg_mcg_128_xsh_rr_64_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1472](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1472)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_481a05759909255e"></a>
## `pcg_mcg_128_xsh_rs_64_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_128_74d4358782` | — |
| `bound` | `c.uint64_t` | — |

```c
inline uint64_t pcg_mcg_128_xsh_rs_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_mcg_128_xsh_rs_64_boundedrand_r`](../random.lm2#L1574):**

```lm2
random\pcg_c\pcg_mcg_128_xsh_rs_64_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1169](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1169)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2d7001d0e0bceea0"></a>
## `pcg_mcg_128_xsh_rs_64_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_128_74d4358782` | — |

```c
inline uint64_t pcg_mcg_128_xsh_rs_64_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_mcg_128_xsh_rs_64_random_r`](../random.lm2#L634):**

```lm2
random\pcg_c\pcg_mcg_128_xsh_rs_64_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1161](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1161)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a09850d8391e1f73"></a>
## `pcg_mcg_128_xsl_rr_64_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_128_74d4358782` | — |
| `bound` | `c.uint64_t` | — |

```c
inline uint64_t pcg_mcg_128_xsl_rr_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_mcg_128_xsl_rr_64_boundedrand_r`](../random.lm2#L1580):**

```lm2
random\pcg_c\pcg_mcg_128_xsl_rr_64_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:2233](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2233)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0898f8b101e7f21f"></a>
## `pcg_mcg_128_xsl_rr_64_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_128_74d4358782` | — |

```c
inline uint64_t pcg_mcg_128_xsl_rr_64_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_mcg_128_xsl_rr_64_random_r`](../random.lm2#L639):**

```lm2
random\pcg_c\pcg_mcg_128_xsl_rr_64_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:2225](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2225)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8b99675462eb5062"></a>
## `pcg_mcg_16_advance_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_16_7cbff6e0d7` | — |
| `delta` | `c.uint16_t` | — |

```c
inline void pcg_mcg_16_advance_r ( struct pcg_state_16 * rng , uint16_t delta )
```

**Native result:** `void`.

**Форма вызова [`pcg_mcg_16_advance_r`](../random.lm2#L1656):**

```lm2
random\pcg_c\pcg_mcg_16_advance_r(input_rng input_delta)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:473](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L473)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_384b5e895951fe18"></a>
## `pcg_mcg_16_rxs_m_8_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_16_7cbff6e0d7` | — |
| `bound` | `c.uint8_t` | — |

```c
inline uint8_t pcg_mcg_16_rxs_m_8_boundedrand_r ( struct pcg_state_16 * rng , uint8_t bound )
```

**Native result:** `uint8_t`.

**Форма вызова [`pcg_mcg_16_rxs_m_8_boundedrand_r`](../random.lm2#L1702):**

```lm2
random\pcg_c\pcg_mcg_16_rxs_m_8_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:2013](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2013)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4a0d30f716c037cc"></a>
## `pcg_mcg_16_rxs_m_8_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_16_7cbff6e0d7` | — |

```c
inline uint8_t pcg_mcg_16_rxs_m_8_random_r ( struct pcg_state_16 * rng )
```

**Native result:** `uint8_t`.

**Форма вызова [`pcg_mcg_16_rxs_m_8_random_r`](../random.lm2#L721):**

```lm2
random\pcg_c\pcg_mcg_16_rxs_m_8_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:2006](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2006)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fb07d877f4d21bae"></a>
## `pcg_mcg_16_srandom_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_16_7cbff6e0d7` | — |
| `initstate` | `c.uint16_t` | — |

```c
inline void pcg_mcg_16_srandom_r ( struct pcg_state_16 * rng , uint16_t initstate )
```

**Native result:** `void`.

**Форма вызова [`pcg_mcg_16_srandom_r`](../random.lm2#L1678):**

```lm2
random\pcg_c\pcg_mcg_16_srandom_r(input_rng input_initstate)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:710](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L710)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cf7c92c6cc9c9138"></a>
## `pcg_mcg_16_step_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_16_7cbff6e0d7` | — |

```c
inline void pcg_mcg_16_step_r ( struct pcg_state_16 * rng )
```

**Native result:** `void`.

**Форма вызова [`pcg_mcg_16_step_r`](../random.lm2#L772):**

```lm2
random\pcg_c\pcg_mcg_16_step_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:468](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L468)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_58a5d7e9a6f8b73b"></a>
## `pcg_mcg_16_xsh_rr_8_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_16_7cbff6e0d7` | — |
| `bound` | `c.uint8_t` | — |

```c
inline uint8_t pcg_mcg_16_xsh_rr_8_boundedrand_r ( struct pcg_state_16 * rng , uint8_t bound )
```

**Native result:** `uint8_t`.

**Форма вызова [`pcg_mcg_16_xsh_rr_8_boundedrand_r`](../random.lm2#L1708):**

```lm2
random\pcg_c\pcg_mcg_16_xsh_rr_8_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1424](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1424)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_abea6e4544cb03d8"></a>
## `pcg_mcg_16_xsh_rr_8_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_16_7cbff6e0d7` | — |

```c
inline uint8_t pcg_mcg_16_xsh_rr_8_random_r ( struct pcg_state_16 * rng )
```

**Native result:** `uint8_t`.

**Форма вызова [`pcg_mcg_16_xsh_rr_8_random_r`](../random.lm2#L726):**

```lm2
random\pcg_c\pcg_mcg_16_xsh_rr_8_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1417](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1417)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1253f0c848c86fef"></a>
## `pcg_mcg_16_xsh_rs_8_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_16_7cbff6e0d7` | — |
| `bound` | `c.uint8_t` | — |

```c
inline uint8_t pcg_mcg_16_xsh_rs_8_boundedrand_r ( struct pcg_state_16 * rng , uint8_t bound )
```

**Native result:** `uint8_t`.

**Форма вызова [`pcg_mcg_16_xsh_rs_8_boundedrand_r`](../random.lm2#L1714):**

```lm2
random\pcg_c\pcg_mcg_16_xsh_rs_8_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1113](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1113)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_533d0776b7e6f1a2"></a>
## `pcg_mcg_16_xsh_rs_8_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_16_7cbff6e0d7` | — |

```c
inline uint8_t pcg_mcg_16_xsh_rs_8_random_r ( struct pcg_state_16 * rng )
```

**Native result:** `uint8_t`.

**Форма вызова [`pcg_mcg_16_xsh_rs_8_random_r`](../random.lm2#L731):**

```lm2
random\pcg_c\pcg_mcg_16_xsh_rs_8_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1106](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1106)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4ba60886e68d39f8"></a>
## `pcg_mcg_32_advance_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_32_3f3bca7386` | — |
| `delta` | `c.uint32_t` | — |

```c
inline void pcg_mcg_32_advance_r ( struct pcg_state_32 * rng , uint32_t delta )
```

**Native result:** `void`.

**Форма вызова [`pcg_mcg_32_advance_r`](../random.lm2#L1838):**

```lm2
random\pcg_c\pcg_mcg_32_advance_r(input_rng input_delta)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:521](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L521)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c2232d81c13ec2d6"></a>
## `pcg_mcg_32_rxs_m_16_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_32_3f3bca7386` | — |
| `bound` | `c.uint16_t` | — |

```c
inline uint16_t pcg_mcg_32_rxs_m_16_boundedrand_r ( struct pcg_state_32 * rng , uint16_t bound )
```

**Native result:** `uint16_t`.

**Форма вызова [`pcg_mcg_32_rxs_m_16_boundedrand_r`](../random.lm2#L1762):**

```lm2
random\pcg_c\pcg_mcg_32_rxs_m_16_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:2031](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2031)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0ca0c5a6a34aeb81"></a>
## `pcg_mcg_32_rxs_m_16_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_32_3f3bca7386` | — |

```c
inline uint16_t pcg_mcg_32_rxs_m_16_random_r ( struct pcg_state_32 * rng )
```

**Native result:** `uint16_t`.

**Форма вызова [`pcg_mcg_32_rxs_m_16_random_r`](../random.lm2#L792):**

```lm2
random\pcg_c\pcg_mcg_32_rxs_m_16_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:2024](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2024)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ddf27cf90bccb526"></a>
## `pcg_mcg_32_srandom_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_32_3f3bca7386` | — |
| `initstate` | `c.uint32_t` | — |

```c
inline void pcg_mcg_32_srandom_r ( struct pcg_state_32 * rng , uint32_t initstate )
```

**Native result:** `void`.

**Форма вызова [`pcg_mcg_32_srandom_r`](../random.lm2#L1860):**

```lm2
random\pcg_c\pcg_mcg_32_srandom_r(input_rng input_initstate)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:743](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L743)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d590edc412813fd1"></a>
## `pcg_mcg_32_step_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_32_3f3bca7386` | — |

```c
inline void pcg_mcg_32_step_r ( struct pcg_state_32 * rng )
```

**Native result:** `void`.

**Форма вызова [`pcg_mcg_32_step_r`](../random.lm2#L854):**

```lm2
random\pcg_c\pcg_mcg_32_step_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:516](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L516)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f2a5d2e6d270736a"></a>
## `pcg_mcg_32_xsh_rr_16_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_32_3f3bca7386` | — |
| `bound` | `c.uint16_t` | — |

```c
inline uint16_t pcg_mcg_32_xsh_rr_16_boundedrand_r ( struct pcg_state_32 * rng , uint16_t bound )
```

**Native result:** `uint16_t`.

**Форма вызова [`pcg_mcg_32_xsh_rr_16_boundedrand_r`](../random.lm2#L1768):**

```lm2
random\pcg_c\pcg_mcg_32_xsh_rr_16_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1442](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1442)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_277c72e356ecdca0"></a>
## `pcg_mcg_32_xsh_rr_16_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_32_3f3bca7386` | — |

```c
inline uint16_t pcg_mcg_32_xsh_rr_16_random_r ( struct pcg_state_32 * rng )
```

**Native result:** `uint16_t`.

**Форма вызова [`pcg_mcg_32_xsh_rr_16_random_r`](../random.lm2#L797):**

```lm2
random\pcg_c\pcg_mcg_32_xsh_rr_16_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1435](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1435)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_87bc803d70e66f80"></a>
## `pcg_mcg_32_xsh_rs_16_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_32_3f3bca7386` | — |
| `bound` | `c.uint16_t` | — |

```c
inline uint16_t pcg_mcg_32_xsh_rs_16_boundedrand_r ( struct pcg_state_32 * rng , uint16_t bound )
```

**Native result:** `uint16_t`.

**Форма вызова [`pcg_mcg_32_xsh_rs_16_boundedrand_r`](../random.lm2#L1774):**

```lm2
random\pcg_c\pcg_mcg_32_xsh_rs_16_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1131](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1131)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8e0a5d2e735bb2ae"></a>
## `pcg_mcg_32_xsh_rs_16_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_32_3f3bca7386` | — |

```c
inline uint16_t pcg_mcg_32_xsh_rs_16_random_r ( struct pcg_state_32 * rng )
```

**Native result:** `uint16_t`.

**Форма вызова [`pcg_mcg_32_xsh_rs_16_random_r`](../random.lm2#L802):**

```lm2
random\pcg_c\pcg_mcg_32_xsh_rs_16_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1124](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1124)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_20d8d9d15e88695b"></a>
## `pcg_mcg_64_advance_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_64_2d75b18fde` | — |
| `delta` | `c.uint64_t` | — |

```c
inline void pcg_mcg_64_advance_r ( struct pcg_state_64 * rng , uint64_t delta )
```

**Native result:** `void`.

**Форма вызова [`pcg_mcg_64_advance_r`](../random.lm2#L1990):**

```lm2
random\pcg_c\pcg_mcg_64_advance_r(input_rng input_delta)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:569](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L569)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bb976145bbab438d"></a>
## `pcg_mcg_64_rxs_m_32_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_64_2d75b18fde` | — |
| `bound` | `c.uint32_t` | — |

```c
inline uint32_t pcg_mcg_64_rxs_m_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Форма вызова [`pcg_mcg_64_rxs_m_32_boundedrand_r`](../random.lm2#L1884):**

```lm2
random\pcg_c\pcg_mcg_64_rxs_m_32_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:2049](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2049)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4eabf1e7d5578f80"></a>
## `pcg_mcg_64_rxs_m_32_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_64_2d75b18fde` | — |

```c
inline uint32_t pcg_mcg_64_rxs_m_32_random_r ( struct pcg_state_64 * rng )
```

**Native result:** `uint32_t`.

**Форма вызова [`pcg_mcg_64_rxs_m_32_random_r`](../random.lm2#L874):**

```lm2
random\pcg_c\pcg_mcg_64_rxs_m_32_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:2042](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2042)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a5e7d24f6efa6373"></a>
## `pcg_mcg_64_srandom_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_64_2d75b18fde` | — |
| `initstate` | `c.uint64_t` | — |

```c
inline void pcg_mcg_64_srandom_r ( struct pcg_state_64 * rng , uint64_t initstate )
```

**Native result:** `void`.

**Форма вызова [`pcg_mcg_64_srandom_r`](../random.lm2#L2012):**

```lm2
random\pcg_c\pcg_mcg_64_srandom_r(input_rng input_initstate)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:776](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L776)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_af098140c81eb9d2"></a>
## `pcg_mcg_64_step_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_64_2d75b18fde` | — |

```c
inline void pcg_mcg_64_step_r ( struct pcg_state_64 * rng )
```

**Native result:** `void`.

**Форма вызова [`pcg_mcg_64_step_r`](../random.lm2#L963):**

```lm2
random\pcg_c\pcg_mcg_64_step_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:564](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L564)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_71d47cccf9a07b6f"></a>
## `pcg_mcg_64_xsh_rr_32_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_64_2d75b18fde` | — |
| `bound` | `c.uint32_t` | — |

```c
inline uint32_t pcg_mcg_64_xsh_rr_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Форма вызова [`pcg_mcg_64_xsh_rr_32_boundedrand_r`](../random.lm2#L1890):**

```lm2
random\pcg_c\pcg_mcg_64_xsh_rr_32_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1460](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1460)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0af115dece32ab23"></a>
## `pcg_mcg_64_xsh_rr_32_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_64_2d75b18fde` | — |

```c
inline uint32_t pcg_mcg_64_xsh_rr_32_random_r ( struct pcg_state_64 * rng )
```

**Native result:** `uint32_t`.

**Форма вызова [`pcg_mcg_64_xsh_rr_32_random_r`](../random.lm2#L879):**

```lm2
random\pcg_c\pcg_mcg_64_xsh_rr_32_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1453](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1453)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f11aa83b64a612f3"></a>
## `pcg_mcg_64_xsh_rs_32_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_64_2d75b18fde` | — |
| `bound` | `c.uint32_t` | — |

```c
inline uint32_t pcg_mcg_64_xsh_rs_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Форма вызова [`pcg_mcg_64_xsh_rs_32_boundedrand_r`](../random.lm2#L1896):**

```lm2
random\pcg_c\pcg_mcg_64_xsh_rs_32_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1149](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1149)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c16a08d7e41b3471"></a>
## `pcg_mcg_64_xsh_rs_32_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_64_2d75b18fde` | — |

```c
inline uint32_t pcg_mcg_64_xsh_rs_32_random_r ( struct pcg_state_64 * rng )
```

**Native result:** `uint32_t`.

**Форма вызова [`pcg_mcg_64_xsh_rs_32_random_r`](../random.lm2#L884):**

```lm2
random\pcg_c\pcg_mcg_64_xsh_rs_32_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1142](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1142)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_eff099859e59ff83"></a>
## `pcg_mcg_64_xsl_rr_32_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_64_2d75b18fde` | — |
| `bound` | `c.uint32_t` | — |

```c
inline uint32_t pcg_mcg_64_xsl_rr_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Форма вызова [`pcg_mcg_64_xsl_rr_32_boundedrand_r`](../random.lm2#L1902):**

```lm2
random\pcg_c\pcg_mcg_64_xsl_rr_32_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:2213](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2213)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2848bb94cae716e0"></a>
## `pcg_mcg_64_xsl_rr_32_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_64_2d75b18fde` | — |

```c
inline uint32_t pcg_mcg_64_xsl_rr_32_random_r ( struct pcg_state_64 * rng )
```

**Native result:** `uint32_t`.

**Форма вызова [`pcg_mcg_64_xsl_rr_32_random_r`](../random.lm2#L889):**

```lm2
random\pcg_c\pcg_mcg_64_xsl_rr_32_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:2206](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2206)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_deffe3a4bada7f8c"></a>
## `pcg_mcg_8_advance_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_8_ab2afbf123` | — |
| `delta` | `c.uint8_t` | — |

```c
inline void pcg_mcg_8_advance_r ( struct pcg_state_8 * rng , uint8_t delta )
```

**Native result:** `void`.

**Форма вызова [`pcg_mcg_8_advance_r`](../random.lm2#L2046):**

```lm2
random\pcg_c\pcg_mcg_8_advance_r(input_rng input_delta)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:426](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L426)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a56651c32f65409a"></a>
## `pcg_mcg_8_srandom_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_8_ab2afbf123` | — |
| `initstate` | `c.uint8_t` | — |

```c
inline void pcg_mcg_8_srandom_r ( struct pcg_state_8 * rng , uint8_t initstate )
```

**Native result:** `void`.

**Форма вызова [`pcg_mcg_8_srandom_r`](../random.lm2#L2068):**

```lm2
random\pcg_c\pcg_mcg_8_srandom_r(input_rng input_initstate)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:678](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L678)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f45dd730f271d06a"></a>
## `pcg_mcg_8_step_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_8_ab2afbf123` | — |

```c
inline void pcg_mcg_8_step_r ( struct pcg_state_8 * rng )
```

**Native result:** `void`.

**Форма вызова [`pcg_mcg_8_step_r`](../random.lm2#L993):**

```lm2
random\pcg_c\pcg_mcg_8_step_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:421](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L421)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d897b771ec04af1f"></a>
## `pcg_oneseq_128_advance_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_128_74d4358782` | — |
| `delta` | `c.pcg128_t` | — |

```c
inline void pcg_oneseq_128_advance_r ( struct pcg_state_128 * rng , pcg128_t delta )
```

**Native result:** `void`.

**Форма вызова [`pcg_oneseq_128_advance_r`](../random.lm2#L1522):**

```lm2
random\pcg_c\pcg_oneseq_128_advance_r(input_rng input_delta)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:609](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L609)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4b06a58d11c610b5"></a>
## `pcg_oneseq_128_rxs_m_64_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_128_74d4358782` | — |
| `bound` | `c.uint64_t` | — |

```c
inline uint64_t pcg_oneseq_128_rxs_m_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_oneseq_128_rxs_m_64_boundedrand_r`](../random.lm2#L1586):**

```lm2
random\pcg_c\pcg_oneseq_128_rxs_m_64_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1839](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1839)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f2900f5154f6f48d"></a>
## `pcg_oneseq_128_rxs_m_64_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_128_74d4358782` | — |

```c
inline uint64_t pcg_oneseq_128_rxs_m_64_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_oneseq_128_rxs_m_64_random_r`](../random.lm2#L644):**

```lm2
random\pcg_c\pcg_oneseq_128_rxs_m_64_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1831](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1831)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d1e139d4cafa5abb"></a>
## `pcg_oneseq_128_rxs_m_xs_128_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_128_74d4358782` | — |
| `bound` | `c.pcg128_t` | — |

```c
inline pcg128_t pcg_oneseq_128_rxs_m_xs_128_boundedrand_r ( struct pcg_state_128 * rng , pcg128_t bound )
```

**Native result:** `pcg128_t`.

**Форма вызова [`pcg_oneseq_128_rxs_m_xs_128_boundedrand_r`](../random.lm2#L1488):**

```lm2
random\pcg_c\pcg_oneseq_128_rxs_m_xs_128_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1581](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1581)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9e567e940e19edf3"></a>
## `pcg_oneseq_128_rxs_m_xs_128_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_128_74d4358782` | — |

```c
inline pcg128_t pcg_oneseq_128_rxs_m_xs_128_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `pcg128_t`.

**Форма вызова [`pcg_oneseq_128_rxs_m_xs_128_random_r`](../random.lm2#L600):**

```lm2
random\pcg_c\pcg_oneseq_128_rxs_m_xs_128_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1572](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1572)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ee8ebedc76a2be7b"></a>
## `pcg_oneseq_128_srandom_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_128_74d4358782` | — |
| `initstate` | `c.pcg128_t` | — |

```c
inline void pcg_oneseq_128_srandom_r ( struct pcg_state_128 * rng , pcg128_t initstate )
```

**Native result:** `void`.

**Форма вызова [`pcg_oneseq_128_srandom_r`](../random.lm2#L1544):**

```lm2
random\pcg_c\pcg_oneseq_128_srandom_r(input_rng input_initstate)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:801](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L801)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_271d42e3b592bafb"></a>
## `pcg_oneseq_128_step_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_128_74d4358782` | — |

```c
inline void pcg_oneseq_128_step_r ( struct pcg_state_128 * rng )
```

**Native result:** `void`.

**Форма вызова [`pcg_oneseq_128_step_r`](../random.lm2#L692):**

```lm2
random\pcg_c\pcg_oneseq_128_step_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:601](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L601)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_41828eb97a01a35d"></a>
## `pcg_oneseq_128_xsh_rr_64_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_128_74d4358782` | — |
| `bound` | `c.uint64_t` | — |

```c
inline uint64_t pcg_oneseq_128_xsh_rr_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_oneseq_128_xsh_rr_64_boundedrand_r`](../random.lm2#L1592):**

```lm2
random\pcg_c\pcg_oneseq_128_xsh_rr_64_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1247](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1247)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b6bec9dc7cf062b1"></a>
## `pcg_oneseq_128_xsh_rr_64_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_128_74d4358782` | — |

```c
inline uint64_t pcg_oneseq_128_xsh_rr_64_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_oneseq_128_xsh_rr_64_random_r`](../random.lm2#L649):**

```lm2
random\pcg_c\pcg_oneseq_128_xsh_rr_64_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1238](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1238)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9e4a0170375de54b"></a>
## `pcg_oneseq_128_xsh_rs_64_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_128_74d4358782` | — |
| `bound` | `c.uint64_t` | — |

```c
inline uint64_t pcg_oneseq_128_xsh_rs_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_oneseq_128_xsh_rs_64_boundedrand_r`](../random.lm2#L1598):**

```lm2
random\pcg_c\pcg_oneseq_128_xsh_rs_64_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:936](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L936)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2fb1a8894ec065ae"></a>
## `pcg_oneseq_128_xsh_rs_64_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_128_74d4358782` | — |

```c
inline uint64_t pcg_oneseq_128_xsh_rs_64_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_oneseq_128_xsh_rs_64_random_r`](../random.lm2#L654):**

```lm2
random\pcg_c\pcg_oneseq_128_xsh_rs_64_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:927](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L927)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_39f119b0afdb77f5"></a>
## `pcg_oneseq_128_xsl_rr_64_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_128_74d4358782` | — |
| `bound` | `c.uint64_t` | — |

```c
inline uint64_t pcg_oneseq_128_xsl_rr_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_oneseq_128_xsl_rr_64_boundedrand_r`](../random.lm2#L1604):**

```lm2
random\pcg_c\pcg_oneseq_128_xsl_rr_64_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:2111](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2111)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fde3e0f255b24e15"></a>
## `pcg_oneseq_128_xsl_rr_64_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_128_74d4358782` | — |

```c
inline uint64_t pcg_oneseq_128_xsl_rr_64_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_oneseq_128_xsl_rr_64_random_r`](../random.lm2#L659):**

```lm2
random\pcg_c\pcg_oneseq_128_xsl_rr_64_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:2102](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2102)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f3ca2055211e8cd1"></a>
## `pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_128_74d4358782` | — |
| `bound` | `c.pcg128_t` | — |

```c
inline pcg128_t pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r ( struct pcg_state_128 * rng , pcg128_t bound )
```

**Native result:** `pcg128_t`.

**Форма вызова [`pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r`](../random.lm2#L1494):**

```lm2
random\pcg_c\pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:2276](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2276)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_de869eca00a8218c"></a>
## `pcg_oneseq_128_xsl_rr_rr_128_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_128_74d4358782` | — |

```c
inline pcg128_t pcg_oneseq_128_xsl_rr_rr_128_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `pcg128_t`.

**Форма вызова [`pcg_oneseq_128_xsl_rr_rr_128_random_r`](../random.lm2#L605):**

```lm2
random\pcg_c\pcg_oneseq_128_xsl_rr_rr_128_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:2267](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2267)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e53e067c7ea173f5"></a>
## `pcg_oneseq_16_advance_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_16_7cbff6e0d7` | — |
| `delta` | `c.uint16_t` | — |

```c
inline void pcg_oneseq_16_advance_r ( struct pcg_state_16 * rng , uint16_t delta )
```

**Native result:** `void`.

**Форма вызова [`pcg_oneseq_16_advance_r`](../random.lm2#L1662):**

```lm2
random\pcg_c\pcg_oneseq_16_advance_r(input_rng input_delta)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:462](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L462)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_97bfb1fd1d0e92c1"></a>
## `pcg_oneseq_16_rxs_m_8_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_16_7cbff6e0d7` | — |
| `bound` | `c.uint8_t` | — |

```c
inline uint8_t pcg_oneseq_16_rxs_m_8_boundedrand_r ( struct pcg_state_16 * rng , uint8_t bound )
```

**Native result:** `uint8_t`.

**Форма вызова [`pcg_oneseq_16_rxs_m_8_boundedrand_r`](../random.lm2#L1720):**

```lm2
random\pcg_c\pcg_oneseq_16_rxs_m_8_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1783](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1783)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_501cd816b56f49a3"></a>
## `pcg_oneseq_16_rxs_m_8_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_16_7cbff6e0d7` | — |

```c
inline uint8_t pcg_oneseq_16_rxs_m_8_random_r ( struct pcg_state_16 * rng )
```

function генерации для RXS M

**Native result:** `uint8_t`.

**Форма вызова [`pcg_oneseq_16_rxs_m_8_random_r`](../random.lm2#L737):**

```lm2
random\pcg_c\pcg_oneseq_16_rxs_m_8_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1774](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1774) · [pcg_variants.h:1776](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1776)


<a id="method-capi_98df24e0a4a0672a"></a>
## `pcg_oneseq_16_rxs_m_xs_16_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_16_7cbff6e0d7` | — |
| `bound` | `c.uint16_t` | — |

```c
inline uint16_t pcg_oneseq_16_rxs_m_xs_16_boundedrand_r ( struct pcg_state_16 * rng , uint16_t bound )
```

**Native result:** `uint16_t`.

**Форма вызова [`pcg_oneseq_16_rxs_m_xs_16_boundedrand_r`](../random.lm2#L1640):**

```lm2
random\pcg_c\pcg_oneseq_16_rxs_m_xs_16_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1522](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1522)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_69c1e0ffad3a33d4"></a>
## `pcg_oneseq_16_rxs_m_xs_16_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_16_7cbff6e0d7` | — |

```c
inline uint16_t pcg_oneseq_16_rxs_m_xs_16_random_r ( struct pcg_state_16 * rng )
```

**Native result:** `uint16_t`.

**Форма вызова [`pcg_oneseq_16_rxs_m_xs_16_random_r`](../random.lm2#L707):**

```lm2
random\pcg_c\pcg_oneseq_16_rxs_m_xs_16_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1514](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1514)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_75e3764763cf19fa"></a>
## `pcg_oneseq_16_srandom_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_16_7cbff6e0d7` | — |
| `initstate` | `c.uint16_t` | — |

```c
inline void pcg_oneseq_16_srandom_r ( struct pcg_state_16 * rng , uint16_t initstate )
```

**Native result:** `void`.

**Форма вызова [`pcg_oneseq_16_srandom_r`](../random.lm2#L1684):**

```lm2
random\pcg_c\pcg_oneseq_16_srandom_r(input_rng input_initstate)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:701](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L701)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0560a6c6972facd6"></a>
## `pcg_oneseq_16_step_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_16_7cbff6e0d7` | — |

```c
inline void pcg_oneseq_16_step_r ( struct pcg_state_16 * rng )
```

**Native result:** `void`.

**Форма вызова [`pcg_oneseq_16_step_r`](../random.lm2#L777):**

```lm2
random\pcg_c\pcg_oneseq_16_step_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:456](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L456)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4edc5709be983b83"></a>
## `pcg_oneseq_16_xsh_rr_8_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_16_7cbff6e0d7` | — |
| `bound` | `c.uint8_t` | — |

```c
inline uint8_t pcg_oneseq_16_xsh_rr_8_boundedrand_r ( struct pcg_state_16 * rng , uint8_t bound )
```

**Native result:** `uint8_t`.

**Форма вызова [`pcg_oneseq_16_xsh_rr_8_boundedrand_r`](../random.lm2#L1726):**

```lm2
random\pcg_c\pcg_oneseq_16_xsh_rr_8_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1190](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1190)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2c3feb7e0607a66a"></a>
## `pcg_oneseq_16_xsh_rr_8_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_16_7cbff6e0d7` | — |

```c
inline uint8_t pcg_oneseq_16_xsh_rr_8_random_r ( struct pcg_state_16 * rng )
```

function генерации для XSH RR

**Native result:** `uint8_t`.

**Форма вызова [`pcg_oneseq_16_xsh_rr_8_random_r`](../random.lm2#L743):**

```lm2
random\pcg_c\pcg_oneseq_16_xsh_rr_8_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1181](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1181) · [pcg_variants.h:1183](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1183)


<a id="method-capi_34f7bac947f1ce0b"></a>
## `pcg_oneseq_16_xsh_rs_8_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_16_7cbff6e0d7` | — |
| `bound` | `c.uint8_t` | — |

```c
inline uint8_t pcg_oneseq_16_xsh_rs_8_boundedrand_r ( struct pcg_state_16 * rng , uint8_t bound )
```

**Native result:** `uint8_t`.

**Форма вызова [`pcg_oneseq_16_xsh_rs_8_boundedrand_r`](../random.lm2#L1732):**

```lm2
random\pcg_c\pcg_oneseq_16_xsh_rs_8_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:879](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L879)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fd3bdc617da22ae2"></a>
## `pcg_oneseq_16_xsh_rs_8_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_16_7cbff6e0d7` | — |

```c
inline uint8_t pcg_oneseq_16_xsh_rs_8_random_r ( struct pcg_state_16 * rng )
```

function генерации для XSH RS

**Native result:** `uint8_t`.

**Форма вызова [`pcg_oneseq_16_xsh_rs_8_random_r`](../random.lm2#L749):**

```lm2
random\pcg_c\pcg_oneseq_16_xsh_rs_8_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:870](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L870) · [pcg_variants.h:872](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L872)


<a id="method-capi_bb4ecf84019e8676"></a>
## `pcg_oneseq_32_advance_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_32_3f3bca7386` | — |
| `delta` | `c.uint32_t` | — |

```c
inline void pcg_oneseq_32_advance_r ( struct pcg_state_32 * rng , uint32_t delta )
```

**Native result:** `void`.

**Форма вызова [`pcg_oneseq_32_advance_r`](../random.lm2#L1844):**

```lm2
random\pcg_c\pcg_oneseq_32_advance_r(input_rng input_delta)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:510](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L510)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_caf983b07d91275e"></a>
## `pcg_oneseq_32_rxs_m_16_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_32_3f3bca7386` | — |
| `bound` | `c.uint16_t` | — |

```c
inline uint16_t pcg_oneseq_32_rxs_m_16_boundedrand_r ( struct pcg_state_32 * rng , uint16_t bound )
```

**Native result:** `uint16_t`.

**Форма вызова [`pcg_oneseq_32_rxs_m_16_boundedrand_r`](../random.lm2#L1780):**

```lm2
random\pcg_c\pcg_oneseq_32_rxs_m_16_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1801](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1801)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bde30eabd2d27980"></a>
## `pcg_oneseq_32_rxs_m_16_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_32_3f3bca7386` | — |

```c
inline uint16_t pcg_oneseq_32_rxs_m_16_random_r ( struct pcg_state_32 * rng )
```

**Native result:** `uint16_t`.

**Форма вызова [`pcg_oneseq_32_rxs_m_16_random_r`](../random.lm2#L807):**

```lm2
random\pcg_c\pcg_oneseq_32_rxs_m_16_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1794](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1794)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_06cb0d49ee1593be"></a>
## `pcg_oneseq_32_rxs_m_xs_32_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_32_3f3bca7386` | — |
| `bound` | `c.uint32_t` | — |

```c
inline uint32_t pcg_oneseq_32_rxs_m_xs_32_boundedrand_r ( struct pcg_state_32 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Форма вызова [`pcg_oneseq_32_rxs_m_xs_32_boundedrand_r`](../random.lm2#L1822):**

```lm2
random\pcg_c\pcg_oneseq_32_rxs_m_xs_32_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1541](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1541)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_71be1db371407af7"></a>
## `pcg_oneseq_32_rxs_m_xs_32_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_32_3f3bca7386` | — |

```c
inline uint32_t pcg_oneseq_32_rxs_m_xs_32_random_r ( struct pcg_state_32 * rng )
```

**Native result:** `uint32_t`.

**Форма вызова [`pcg_oneseq_32_rxs_m_xs_32_random_r`](../random.lm2#L841):**

```lm2
random\pcg_c\pcg_oneseq_32_rxs_m_xs_32_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1533](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1533)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6399f7e6ea7875bd"></a>
## `pcg_oneseq_32_srandom_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_32_3f3bca7386` | — |
| `initstate` | `c.uint32_t` | — |

```c
inline void pcg_oneseq_32_srandom_r ( struct pcg_state_32 * rng , uint32_t initstate )
```

**Native result:** `void`.

**Форма вызова [`pcg_oneseq_32_srandom_r`](../random.lm2#L1866):**

```lm2
random\pcg_c\pcg_oneseq_32_srandom_r(input_rng input_initstate)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:734](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L734)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_40441bda36c931a8"></a>
## `pcg_oneseq_32_step_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_32_3f3bca7386` | — |

```c
inline void pcg_oneseq_32_step_r ( struct pcg_state_32 * rng )
```

**Native result:** `void`.

**Форма вызова [`pcg_oneseq_32_step_r`](../random.lm2#L859):**

```lm2
random\pcg_c\pcg_oneseq_32_step_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:504](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L504)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1ddc73ea577e45cc"></a>
## `pcg_oneseq_32_xsh_rr_16_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_32_3f3bca7386` | — |
| `bound` | `c.uint16_t` | — |

```c
inline uint16_t pcg_oneseq_32_xsh_rr_16_boundedrand_r ( struct pcg_state_32 * rng , uint16_t bound )
```

**Native result:** `uint16_t`.

**Форма вызова [`pcg_oneseq_32_xsh_rr_16_boundedrand_r`](../random.lm2#L1786):**

```lm2
random\pcg_c\pcg_oneseq_32_xsh_rr_16_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1208](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1208)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ecbe551e0259cbd6"></a>
## `pcg_oneseq_32_xsh_rr_16_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_32_3f3bca7386` | — |

```c
inline uint16_t pcg_oneseq_32_xsh_rr_16_random_r ( struct pcg_state_32 * rng )
```

**Native result:** `uint16_t`.

**Форма вызова [`pcg_oneseq_32_xsh_rr_16_random_r`](../random.lm2#L812):**

```lm2
random\pcg_c\pcg_oneseq_32_xsh_rr_16_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1201](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1201)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3f367bcec7a5febd"></a>
## `pcg_oneseq_32_xsh_rs_16_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_32_3f3bca7386` | — |
| `bound` | `c.uint16_t` | — |

```c
inline uint16_t pcg_oneseq_32_xsh_rs_16_boundedrand_r ( struct pcg_state_32 * rng , uint16_t bound )
```

**Native result:** `uint16_t`.

**Форма вызова [`pcg_oneseq_32_xsh_rs_16_boundedrand_r`](../random.lm2#L1792):**

```lm2
random\pcg_c\pcg_oneseq_32_xsh_rs_16_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:897](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L897)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_764b87aac1d83311"></a>
## `pcg_oneseq_32_xsh_rs_16_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_32_3f3bca7386` | — |

```c
inline uint16_t pcg_oneseq_32_xsh_rs_16_random_r ( struct pcg_state_32 * rng )
```

**Native result:** `uint16_t`.

**Форма вызова [`pcg_oneseq_32_xsh_rs_16_random_r`](../random.lm2#L817):**

```lm2
random\pcg_c\pcg_oneseq_32_xsh_rs_16_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:890](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L890)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_96fbdbd062a37cb8"></a>
## `pcg_oneseq_64_advance_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_64_2d75b18fde` | — |
| `delta` | `c.uint64_t` | — |

```c
inline void pcg_oneseq_64_advance_r ( struct pcg_state_64 * rng , uint64_t delta )
```

**Native result:** `void`.

**Форма вызова [`pcg_oneseq_64_advance_r`](../random.lm2#L1996):**

```lm2
random\pcg_c\pcg_oneseq_64_advance_r(input_rng input_delta)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:558](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L558)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_94c4431a0cbfb22a"></a>
## `pcg_oneseq_64_rxs_m_32_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_64_2d75b18fde` | — |
| `bound` | `c.uint32_t` | — |

```c
inline uint32_t pcg_oneseq_64_rxs_m_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Форма вызова [`pcg_oneseq_64_rxs_m_32_boundedrand_r`](../random.lm2#L1908):**

```lm2
random\pcg_c\pcg_oneseq_64_rxs_m_32_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1819](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1819)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9847527ac1a0e84e"></a>
## `pcg_oneseq_64_rxs_m_32_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_64_2d75b18fde` | — |

```c
inline uint32_t pcg_oneseq_64_rxs_m_32_random_r ( struct pcg_state_64 * rng )
```

**Native result:** `uint32_t`.

**Форма вызова [`pcg_oneseq_64_rxs_m_32_random_r`](../random.lm2#L894):**

```lm2
random\pcg_c\pcg_oneseq_64_rxs_m_32_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1812](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1812)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_976f47f7cd46e142"></a>
## `pcg_oneseq_64_rxs_m_xs_64_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_64_2d75b18fde` | — |
| `bound` | `c.uint64_t` | — |

```c
inline uint64_t pcg_oneseq_64_rxs_m_xs_64_boundedrand_r ( struct pcg_state_64 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_oneseq_64_rxs_m_xs_64_boundedrand_r`](../random.lm2#L1962):**

```lm2
random\pcg_c\pcg_oneseq_64_rxs_m_xs_64_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1560](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1560)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ea996d9a1817be5d"></a>
## `pcg_oneseq_64_rxs_m_xs_64_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_64_2d75b18fde` | — |

```c
inline uint64_t pcg_oneseq_64_rxs_m_xs_64_random_r ( struct pcg_state_64 * rng )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_oneseq_64_rxs_m_xs_64_random_r`](../random.lm2#L939):**

```lm2
random\pcg_c\pcg_oneseq_64_rxs_m_xs_64_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1552](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1552)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e769c4bdb43fd285"></a>
## `pcg_oneseq_64_srandom_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_64_2d75b18fde` | — |
| `initstate` | `c.uint64_t` | — |

```c
inline void pcg_oneseq_64_srandom_r ( struct pcg_state_64 * rng , uint64_t initstate )
```

**Native result:** `void`.

**Форма вызова [`pcg_oneseq_64_srandom_r`](../random.lm2#L2018):**

```lm2
random\pcg_c\pcg_oneseq_64_srandom_r(input_rng input_initstate)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:767](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L767)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9aab5cfec310b5c3"></a>
## `pcg_oneseq_64_step_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_64_2d75b18fde` | — |

```c
inline void pcg_oneseq_64_step_r ( struct pcg_state_64 * rng )
```

**Native result:** `void`.

**Форма вызова [`pcg_oneseq_64_step_r`](../random.lm2#L968):**

```lm2
random\pcg_c\pcg_oneseq_64_step_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:552](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L552)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a02c6db75b7a7d7d"></a>
## `pcg_oneseq_64_xsh_rr_32_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_64_2d75b18fde` | — |
| `bound` | `c.uint32_t` | — |

```c
inline uint32_t pcg_oneseq_64_xsh_rr_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Форма вызова [`pcg_oneseq_64_xsh_rr_32_boundedrand_r`](../random.lm2#L1914):**

```lm2
random\pcg_c\pcg_oneseq_64_xsh_rr_32_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1226](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1226)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a77e639a6f13317a"></a>
## `pcg_oneseq_64_xsh_rr_32_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_64_2d75b18fde` | — |

```c
inline uint32_t pcg_oneseq_64_xsh_rr_32_random_r ( struct pcg_state_64 * rng )
```

**Native result:** `uint32_t`.

**Форма вызова [`pcg_oneseq_64_xsh_rr_32_random_r`](../random.lm2#L899):**

```lm2
random\pcg_c\pcg_oneseq_64_xsh_rr_32_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1219](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1219)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cdb85f61eb9afb9b"></a>
## `pcg_oneseq_64_xsh_rs_32_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_64_2d75b18fde` | — |
| `bound` | `c.uint32_t` | — |

```c
inline uint32_t pcg_oneseq_64_xsh_rs_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Форма вызова [`pcg_oneseq_64_xsh_rs_32_boundedrand_r`](../random.lm2#L1920):**

```lm2
random\pcg_c\pcg_oneseq_64_xsh_rs_32_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:915](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L915)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0da45422c6fc092c"></a>
## `pcg_oneseq_64_xsh_rs_32_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_64_2d75b18fde` | — |

```c
inline uint32_t pcg_oneseq_64_xsh_rs_32_random_r ( struct pcg_state_64 * rng )
```

**Native result:** `uint32_t`.

**Форма вызова [`pcg_oneseq_64_xsh_rs_32_random_r`](../random.lm2#L904):**

```lm2
random\pcg_c\pcg_oneseq_64_xsh_rs_32_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:908](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L908)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8f02453f3820eabd"></a>
## `pcg_oneseq_64_xsl_rr_32_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_64_2d75b18fde` | — |
| `bound` | `c.uint32_t` | — |

```c
inline uint32_t pcg_oneseq_64_xsl_rr_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Форма вызова [`pcg_oneseq_64_xsl_rr_32_boundedrand_r`](../random.lm2#L1926):**

```lm2
random\pcg_c\pcg_oneseq_64_xsl_rr_32_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:2090](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2090)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0f87796dc209ed7c"></a>
## `pcg_oneseq_64_xsl_rr_32_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_64_2d75b18fde` | — |

```c
inline uint32_t pcg_oneseq_64_xsl_rr_32_random_r ( struct pcg_state_64 * rng )
```

function генерации для XSL RR ( определены только для type "large")

**Native result:** `uint32_t`.

**Форма вызова [`pcg_oneseq_64_xsl_rr_32_random_r`](../random.lm2#L910):**

```lm2
random\pcg_c\pcg_oneseq_64_xsl_rr_32_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:2081](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2081) · [pcg_variants.h:2083](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2083)


<a id="method-capi_90e6cf3d9c7d4335"></a>
## `pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_64_2d75b18fde` | — |
| `bound` | `c.uint64_t` | — |

```c
inline uint64_t pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r ( struct pcg_state_64 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r`](../random.lm2#L1968):**

```lm2
random\pcg_c\pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:2255](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2255)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_77a2737c374e2d80"></a>
## `pcg_oneseq_64_xsl_rr_rr_64_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_64_2d75b18fde` | — |

```c
inline uint64_t pcg_oneseq_64_xsl_rr_rr_64_random_r ( struct pcg_state_64 * rng )
```

function генерации для XSL RR RR ( определены только для type "large")

**Native result:** `uint64_t`.

**Форма вызова [`pcg_oneseq_64_xsl_rr_rr_64_random_r`](../random.lm2#L945):**

```lm2
random\pcg_c\pcg_oneseq_64_xsl_rr_rr_64_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:2245](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2245) · [pcg_variants.h:2247](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2247)


<a id="method-capi_12f80f2164a8f7ef"></a>
## `pcg_oneseq_8_advance_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_8_ab2afbf123` | — |
| `delta` | `c.uint8_t` | — |

```c
inline void pcg_oneseq_8_advance_r ( struct pcg_state_8 * rng , uint8_t delta )
```

**Native result:** `void`.

**Форма вызова [`pcg_oneseq_8_advance_r`](../random.lm2#L2052):**

```lm2
random\pcg_c\pcg_oneseq_8_advance_r(input_rng input_delta)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:415](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L415)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b9573cac2996157a"></a>
## `pcg_oneseq_8_rxs_m_xs_8_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_8_ab2afbf123` | — |
| `bound` | `c.uint8_t` | — |

```c
inline uint8_t pcg_oneseq_8_rxs_m_xs_8_boundedrand_r ( struct pcg_state_8 * rng , uint8_t bound )
```

**Native result:** `uint8_t`.

**Форма вызова [`pcg_oneseq_8_rxs_m_xs_8_boundedrand_r`](../random.lm2#L2036):**

```lm2
random\pcg_c\pcg_oneseq_8_rxs_m_xs_8_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1503](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1503)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b2c1e9fde94e9d79"></a>
## `pcg_oneseq_8_rxs_m_xs_8_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_8_ab2afbf123` | — |

```c
inline uint8_t pcg_oneseq_8_rxs_m_xs_8_random_r ( struct pcg_state_8 * rng )
```

function генерации для RXS M XS (нет версий MCG, поскольку они не имеют смысла, если вы хотите использовать все состояние)

**Native result:** `uint8_t`.

**Форма вызова [`pcg_oneseq_8_rxs_m_xs_8_random_r`](../random.lm2#L985):**

```lm2
random\pcg_c\pcg_oneseq_8_rxs_m_xs_8_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1492](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1492) · [pcg_variants.h:1496](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1496)


<a id="method-capi_93920cefc66320a8"></a>
## `pcg_oneseq_8_srandom_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_8_ab2afbf123` | — |
| `initstate` | `c.uint8_t` | — |

```c
inline void pcg_oneseq_8_srandom_r ( struct pcg_state_8 * rng , uint8_t initstate )
```

function для заполнения состояния RNG, по одной версии для каждого размера и каждого стиля. В отличие от пошаговых function, эти function могут и должны вызывать обычные пользователи.

**Native result:** `void`.

**Форма вызова [`pcg_oneseq_8_srandom_r`](../random.lm2#L2076):**

```lm2
random\pcg_c\pcg_oneseq_8_srandom_r(input_rng input_initstate)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:665](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L665) · [pcg_variants.h:670](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L670)


<a id="method-capi_6f62801bec8a7cc0"></a>
## `pcg_oneseq_8_step_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_8_ab2afbf123` | — |

```c
inline void pcg_oneseq_8_step_r ( struct pcg_state_8 * rng )
```

function для развития базового LCG, по одной версии для каждого размера и каждого стиля. Эти function считаются получастными. Редко есть веская причина позвонить им напрямую.

**Native result:** `void`.

**Форма вызова [`pcg_oneseq_8_step_r`](../random.lm2#L1000):**

```lm2
random\pcg_c\pcg_oneseq_8_step_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:404](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L404) · [pcg_variants.h:409](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L409)


<a id="method-capi_18c52caf12dae04a"></a>
## `pcg_output_rxs_m_128_64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `c.pcg128_t` | — |

```c
inline uint64_t pcg_output_rxs_m_128_64 ( pcg128_t state )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_output_rxs_m_128_64`](../random.lm2#L1248):**

```lm2
random\pcg_c\pcg_output_rxs_m_128_64(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:225](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L225)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_91cf6ca547688e22"></a>
## `pcg_output_rxs_m_16_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `c.uint16_t` | — |

```c
inline uint8_t pcg_output_rxs_m_16_8 ( uint16_t state )
```

RXS М

**Native result:** `uint8_t`.

**Форма вызова [`pcg_output_rxs_m_16_8`](../random.lm2#L1299):**

```lm2
random\pcg_c\pcg_output_rxs_m_16_8(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:206](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L206) · [pcg_variants.h:208](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L208)


<a id="method-capi_7100709028e7f878"></a>
## `pcg_output_rxs_m_32_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `c.uint32_t` | — |

```c
inline uint16_t pcg_output_rxs_m_32_16 ( uint32_t state )
```

**Native result:** `uint16_t`.

**Форма вызова [`pcg_output_rxs_m_32_16`](../random.lm2#L1355):**

```lm2
random\pcg_c\pcg_output_rxs_m_32_16(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:213](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L213)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c37a96102b2e7d45"></a>
## `pcg_output_rxs_m_64_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `c.uint64_t` | — |

```c
inline uint32_t pcg_output_rxs_m_64_32 ( uint64_t state )
```

**Native result:** `uint32_t`.

**Форма вызова [`pcg_output_rxs_m_64_32`](../random.lm2#L1433):**

```lm2
random\pcg_c\pcg_output_rxs_m_64_32(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:218](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L218)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_76431fc0c0fa7b9e"></a>
## `pcg_output_rxs_m_xs_128_128`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `c.pcg128_t` | — |

```c
inline pcg128_t pcg_output_rxs_m_xs_128_128 ( pcg128_t state )
```

**Native result:** `pcg128_t`.

**Форма вызова [`pcg_output_rxs_m_xs_128_128`](../random.lm2#L1219):**

```lm2
random\pcg_c\pcg_output_rxs_m_xs_128_128(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:196](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L196)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9ededd30c47967fe"></a>
## `pcg_output_rxs_m_xs_16_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `c.uint16_t` | — |

```c
inline uint16_t pcg_output_rxs_m_xs_16_16 ( uint16_t state )
```

**Native result:** `uint16_t`.

**Форма вызова [`pcg_output_rxs_m_xs_16_16`](../random.lm2#L1273):**

```lm2
random\pcg_c\pcg_output_rxs_m_xs_16_16(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:176](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L176)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_29228789d5154372"></a>
## `pcg_output_rxs_m_xs_32_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `c.uint32_t` | — |

```c
inline uint32_t pcg_output_rxs_m_xs_32_32 ( uint32_t state )
```

**Native result:** `uint32_t`.

**Форма вызова [`pcg_output_rxs_m_xs_32_32`](../random.lm2#L1330):**

```lm2
random\pcg_c\pcg_output_rxs_m_xs_32_32(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:182](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L182)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f3bd9cf6d602ee7f"></a>
## `pcg_output_rxs_m_xs_64_64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `c.uint64_t` | — |

```c
inline uint64_t pcg_output_rxs_m_xs_64_64 ( uint64_t state )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_output_rxs_m_xs_64_64`](../random.lm2#L1402):**

```lm2
random\pcg_c\pcg_output_rxs_m_xs_64_64(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:188](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L188)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cbf4b3b1f4a1a21c"></a>
## `pcg_output_rxs_m_xs_8_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `c.uint8_t` | — |

```c
inline uint8_t pcg_output_rxs_m_xs_8_8 ( uint8_t state )
```

RXS М XS

**Native result:** `uint8_t`.

**Форма вызова [`pcg_output_rxs_m_xs_8_8`](../random.lm2#L1460):**

```lm2
random\pcg_c\pcg_output_rxs_m_xs_8_8(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:168](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L168) · [pcg_variants.h:170](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L170)


<a id="method-capi_626247e930ffe1e3"></a>
## `pcg_output_xsh_rr_128_64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `c.pcg128_t` | — |

```c
inline uint64_t pcg_output_xsh_rr_128_64 ( pcg128_t state )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_output_xsh_rr_128_64`](../random.lm2#L1253):**

```lm2
random\pcg_c\pcg_output_xsh_rr_128_64(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:162](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L162)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8b03f2d50c489aff"></a>
## `pcg_output_xsh_rr_16_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `c.uint16_t` | — |

```c
inline uint8_t pcg_output_xsh_rr_16_8 ( uint16_t state )
```

XSH RR

**Native result:** `uint8_t`.

**Форма вызова [`pcg_output_xsh_rr_16_8`](../random.lm2#L1305):**

```lm2
random\pcg_c\pcg_output_xsh_rr_16_8(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:144](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L144) · [pcg_variants.h:146](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L146)


<a id="method-capi_3db0da1708211245"></a>
## `pcg_output_xsh_rr_32_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `c.uint32_t` | — |

```c
inline uint16_t pcg_output_xsh_rr_32_16 ( uint32_t state )
```

**Native result:** `uint16_t`.

**Форма вызова [`pcg_output_xsh_rr_32_16`](../random.lm2#L1360):**

```lm2
random\pcg_c\pcg_output_xsh_rr_32_16(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:151](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L151)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_08b3bd63c21be8b8"></a>
## `pcg_output_xsh_rr_64_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `c.uint64_t` | — |

```c
inline uint32_t pcg_output_xsh_rr_64_32 ( uint64_t state )
```

**Native result:** `uint32_t`.

**Форма вызова [`pcg_output_xsh_rr_64_32`](../random.lm2#L1438):**

```lm2
random\pcg_c\pcg_output_xsh_rr_64_32(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:156](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L156)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_939e7300341cad1b"></a>
## `pcg_output_xsh_rs_128_64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `c.pcg128_t` | — |

```c
inline uint64_t pcg_output_xsh_rs_128_64 ( pcg128_t state )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_output_xsh_rs_128_64`](../random.lm2#L1258):**

```lm2
random\pcg_c\pcg_output_xsh_rs_128_64(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:138](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L138)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_da6e315c62fef63b"></a>
## `pcg_output_xsh_rs_16_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `c.uint16_t` | — |

```c
inline uint8_t pcg_output_xsh_rs_16_8 ( uint16_t state )
```

XSH RS

**Native result:** `uint8_t`.

**Форма вызова [`pcg_output_xsh_rs_16_8`](../random.lm2#L1311):**

```lm2
random\pcg_c\pcg_output_xsh_rs_16_8(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:119](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L119) · [pcg_variants.h:121](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L121)


<a id="method-capi_defddfcd18dc2c4f"></a>
## `pcg_output_xsh_rs_32_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `c.uint32_t` | — |

```c
inline uint16_t pcg_output_xsh_rs_32_16 ( uint32_t state )
```

**Native result:** `uint16_t`.

**Форма вызова [`pcg_output_xsh_rs_32_16`](../random.lm2#L1365):**

```lm2
random\pcg_c\pcg_output_xsh_rs_32_16(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:126](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L126)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_db76e632941d62d6"></a>
## `pcg_output_xsh_rs_64_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `c.uint64_t` | — |

```c
inline uint32_t pcg_output_xsh_rs_64_32 ( uint64_t state )
```

**Native result:** `uint32_t`.

**Форма вызова [`pcg_output_xsh_rs_64_32`](../random.lm2#L1443):**

```lm2
random\pcg_c\pcg_output_xsh_rs_64_32(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:131](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L131)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e2eb4f9fe839ea5a"></a>
## `pcg_output_xsl_rr_128_64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `c.pcg128_t` | — |

```c
inline uint64_t pcg_output_xsl_rr_128_64 ( pcg128_t state )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_output_xsl_rr_128_64`](../random.lm2#L1263):**

```lm2
random\pcg_c\pcg_output_xsl_rr_128_64(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:243](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L243)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_465cc051c3a7faf9"></a>
## `pcg_output_xsl_rr_64_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `c.uint64_t` | — |

```c
inline uint32_t pcg_output_xsl_rr_64_32 ( uint64_t state )
```

XSL RR (определен только для >= bit 64)

**Native result:** `uint32_t`.

**Форма вызова [`pcg_output_xsl_rr_64_32`](../random.lm2#L1449):**

```lm2
random\pcg_c\pcg_output_xsl_rr_64_32(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:234](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L234) · [pcg_variants.h:236](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L236)


<a id="method-capi_df650bdff5ac8312"></a>
## `pcg_output_xsl_rr_rr_128_128`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `c.pcg128_t` | — |

```c
inline pcg128_t pcg_output_xsl_rr_rr_128_128 ( pcg128_t state )
```

**Native result:** `pcg128_t`.

**Форма вызова [`pcg_output_xsl_rr_rr_128_128`](../random.lm2#L1224):**

```lm2
random\pcg_c\pcg_output_xsl_rr_rr_128_128(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:264](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L264)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_26d668aa85cf7482"></a>
## `pcg_output_xsl_rr_rr_64_64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `c.uint64_t` | — |

```c
inline uint64_t pcg_output_xsl_rr_rr_64_64 ( uint64_t state )
```

XSL RR RR (определен только для >= bit 64)

**Native result:** `uint64_t`.

**Форма вызова [`pcg_output_xsl_rr_rr_64_64`](../random.lm2#L1408):**

```lm2
random\pcg_c\pcg_output_xsl_rr_rr_64_64(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:250](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L250) · [pcg_variants.h:252](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L252)


<a id="method-capi_9c57dc7331564dea"></a>
## `pcg_rotr_128`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `c.pcg128_t` | — |
| `rot` | `unsigned` | — |

```c
inline pcg128_t pcg_rotr_128 ( pcg128_t value , unsigned int rot )
```

**Native result:** `pcg128_t`.

**Форма вызова [`pcg_rotr_128`](../random.lm2#L2389):**

```lm2
random\pcg_c\pcg_rotr_128(input_value input_rot)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:109](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L109)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_62d6371796764174"></a>
## `pcg_rotr_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `c.uint16_t` | — |
| `rot` | `unsigned` | — |

```c
inline uint16_t pcg_rotr_16 ( uint16_t value , unsigned int rot )
```

**Native result:** `uint16_t`.

**Форма вызова [`pcg_rotr_16`](../random.lm2#L2401):**

```lm2
random\pcg_c\pcg_rotr_16(input_value input_rot)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:76](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L76)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4f29a9cd2f2ca546"></a>
## `pcg_rotr_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `c.uint32_t` | — |
| `rot` | `unsigned` | — |

```c
inline uint32_t pcg_rotr_32 ( uint32_t value , unsigned int rot )
```

**Native result:** `uint32_t`.

**Форма вызова [`pcg_rotr_32`](../random.lm2#L2413):**

```lm2
random\pcg_c\pcg_rotr_32(input_value input_rot)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:86](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L86)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7249e14e362ba561"></a>
## `pcg_rotr_64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `c.uint64_t` | — |
| `rot` | `unsigned` | — |

```c
inline uint64_t pcg_rotr_64 ( uint64_t value , unsigned int rot )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_rotr_64`](../random.lm2#L2425):**

```lm2
random\pcg_c\pcg_rotr_64(input_value input_rot)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:96](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L96)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4f1b77aa4f1093d9"></a>
## `pcg_rotr_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `c.uint8_t` | — |
| `rot` | `unsigned` | — |

```c
inline uint8_t pcg_rotr_8 ( uint8_t value , unsigned int rot )
```

Поворот вспомогательных function.

**Native result:** `uint8_t`.

**Форма вызова [`pcg_rotr_8`](../random.lm2#L2438):**

```lm2
random\pcg_c\pcg_rotr_8(input_value input_rot)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:58](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L58) · [pcg_variants.h:62](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L62)


<a id="method-capi_fb6f0fc357e43c28"></a>
## `pcg_setseq_128_advance_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_128_792efa7b7c` | — |
| `delta` | `c.pcg128_t` | — |

```c
inline void pcg_setseq_128_advance_r ( struct pcg_state_setseq_128 * rng , pcg128_t delta )
```

**Native result:** `void`.

**Форма вызова [`pcg_setseq_128_advance_r`](../random.lm2#L2110):**

```lm2
random\pcg_c\pcg_setseq_128_advance_r(input_rng input_delta)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:657](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L657)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1074f7f1a48f2ea6"></a>
## `pcg_setseq_128_rxs_m_64_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_128_792efa7b7c` | — |
| `bound` | `c.uint64_t` | — |

```c
inline uint64_t pcg_setseq_128_rxs_m_64_boundedrand_r ( struct pcg_state_setseq_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_setseq_128_rxs_m_64_boundedrand_r`](../random.lm2#L2122):**

```lm2
random\pcg_c\pcg_setseq_128_rxs_m_64_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1994](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1994)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1e3ad047327b06f9"></a>
## `pcg_setseq_128_rxs_m_64_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_128_792efa7b7c` | — |

```c
inline uint64_t pcg_setseq_128_rxs_m_64_random_r ( struct pcg_state_setseq_128 * rng )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_setseq_128_rxs_m_64_random_r`](../random.lm2#L1029):**

```lm2
random\pcg_c\pcg_setseq_128_rxs_m_64_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1985](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1985)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_36fe166bf0766b61"></a>
## `pcg_setseq_128_rxs_m_xs_128_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_128_792efa7b7c` | — |
| `bound` | `c.pcg128_t` | — |

```c
inline pcg128_t pcg_setseq_128_rxs_m_xs_128_boundedrand_r ( struct pcg_state_setseq_128 * rng , pcg128_t bound )
```

**Native result:** `pcg128_t`.

**Форма вызова [`pcg_setseq_128_rxs_m_xs_128_boundedrand_r`](../random.lm2#L2094):**

```lm2
random\pcg_c\pcg_setseq_128_rxs_m_xs_128_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1762](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1762)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d6593826ea017c60"></a>
## `pcg_setseq_128_rxs_m_xs_128_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_128_792efa7b7c` | — |

```c
inline pcg128_t pcg_setseq_128_rxs_m_xs_128_random_r ( struct pcg_state_setseq_128 * rng )
```

**Native result:** `pcg128_t`.

**Форма вызова [`pcg_setseq_128_rxs_m_xs_128_random_r`](../random.lm2#L1015):**

```lm2
random\pcg_c\pcg_setseq_128_rxs_m_xs_128_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1753](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1753)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4345d1718715cb60"></a>
## `pcg_setseq_128_srandom_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_128_792efa7b7c` | — |
| `initstate` | `c.pcg128_t` | — |
| `initseq` | `c.pcg128_t` | — |

```c
inline void pcg_setseq_128_srandom_r ( struct pcg_state_setseq_128 * rng , pcg128_t initstate , pcg128_t initseq )
```

**Native result:** `void`.

**Форма вызова [`pcg_setseq_128_srandom_r`](../random.lm2#L2153):**

```lm2
random\pcg_c\pcg_setseq_128_srandom_r(input_rng input_initstate input_initseq)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:830](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L830)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_386edb8b2808683a"></a>
## `pcg_setseq_128_step_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_128_792efa7b7c` | — |

```c
inline void pcg_setseq_128_step_r ( struct pcg_state_setseq_128 * rng )
```

**Native result:** `void`.

**Форма вызова [`pcg_setseq_128_step_r`](../random.lm2#L1052):**

```lm2
random\pcg_c\pcg_setseq_128_step_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:650](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L650)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_44af70dac4e90a67"></a>
## `pcg_setseq_128_xsh_rr_64_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_128_792efa7b7c` | — |
| `bound` | `c.uint64_t` | — |

```c
inline uint64_t pcg_setseq_128_xsh_rr_64_boundedrand_r ( struct pcg_state_setseq_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_setseq_128_xsh_rr_64_boundedrand_r`](../random.lm2#L2128):**

```lm2
random\pcg_c\pcg_setseq_128_xsh_rr_64_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1405](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1405)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d9da785e03a8d3d0"></a>
## `pcg_setseq_128_xsh_rr_64_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_128_792efa7b7c` | — |

```c
inline uint64_t pcg_setseq_128_xsh_rr_64_random_r ( struct pcg_state_setseq_128 * rng )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_setseq_128_xsh_rr_64_random_r`](../random.lm2#L1034):**

```lm2
random\pcg_c\pcg_setseq_128_xsh_rr_64_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1396](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1396)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7310bb1a8058bac8"></a>
## `pcg_setseq_128_xsh_rs_64_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_128_792efa7b7c` | — |
| `bound` | `c.uint64_t` | — |

```c
inline uint64_t pcg_setseq_128_xsh_rs_64_boundedrand_r ( struct pcg_state_setseq_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_setseq_128_xsh_rs_64_boundedrand_r`](../random.lm2#L2134):**

```lm2
random\pcg_c\pcg_setseq_128_xsh_rs_64_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1094](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1094)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7bb626169480575f"></a>
## `pcg_setseq_128_xsh_rs_64_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_128_792efa7b7c` | — |

```c
inline uint64_t pcg_setseq_128_xsh_rs_64_random_r ( struct pcg_state_setseq_128 * rng )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_setseq_128_xsh_rs_64_random_r`](../random.lm2#L1039):**

```lm2
random\pcg_c\pcg_setseq_128_xsh_rs_64_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1085](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1085)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c58a2a71bd63f583"></a>
## `pcg_setseq_128_xsl_rr_64_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_128_792efa7b7c` | — |
| `bound` | `c.uint64_t` | — |

```c
inline uint64_t pcg_setseq_128_xsl_rr_64_boundedrand_r ( struct pcg_state_setseq_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_setseq_128_xsl_rr_64_boundedrand_r`](../random.lm2#L2140):**

```lm2
random\pcg_c\pcg_setseq_128_xsl_rr_64_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:2194](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2194)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c7a03c1ec5b081a6"></a>
## `pcg_setseq_128_xsl_rr_64_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_128_792efa7b7c` | — |

```c
inline uint64_t pcg_setseq_128_xsl_rr_64_random_r ( struct pcg_state_setseq_128 * rng )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_setseq_128_xsl_rr_64_random_r`](../random.lm2#L1044):**

```lm2
random\pcg_c\pcg_setseq_128_xsl_rr_64_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:2185](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2185)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a7f1ebc8b6bea40a"></a>
## `pcg_setseq_128_xsl_rr_rr_128_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_128_792efa7b7c` | — |
| `bound` | `c.pcg128_t` | — |

```c
inline pcg128_t pcg_setseq_128_xsl_rr_rr_128_boundedrand_r ( struct pcg_state_setseq_128 * rng , pcg128_t bound )
```

**Native result:** `pcg128_t`.

**Форма вызова [`pcg_setseq_128_xsl_rr_rr_128_boundedrand_r`](../random.lm2#L2100):**

```lm2
random\pcg_c\pcg_setseq_128_xsl_rr_rr_128_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:2360](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2360)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1ce9daa6b8d090b5"></a>
## `pcg_setseq_128_xsl_rr_rr_128_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_128_792efa7b7c` | — |

```c
inline pcg128_t pcg_setseq_128_xsl_rr_rr_128_random_r ( struct pcg_state_setseq_128 * rng )
```

**Native result:** `pcg128_t`.

**Форма вызова [`pcg_setseq_128_xsl_rr_rr_128_random_r`](../random.lm2#L1020):**

```lm2
random\pcg_c\pcg_setseq_128_xsl_rr_rr_128_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:2351](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2351)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f3b806ff95a1aed8"></a>
## `pcg_setseq_16_advance_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_16_1cd2c8ea5a` | — |
| `delta` | `c.uint16_t` | — |

```c
inline void pcg_setseq_16_advance_r ( struct pcg_state_setseq_16 * rng , uint16_t delta )
```

**Native result:** `void`.

**Форма вызова [`pcg_setseq_16_advance_r`](../random.lm2#L2188):**

```lm2
random\pcg_c\pcg_setseq_16_advance_r(input_rng input_delta)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:497](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L497)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0f74905c382ddc8b"></a>
## `pcg_setseq_16_rxs_m_8_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_16_1cd2c8ea5a` | — |
| `bound` | `c.uint8_t` | — |

```c
inline uint8_t pcg_setseq_16_rxs_m_8_boundedrand_r ( struct pcg_state_setseq_16 * rng , uint8_t bound )
```

**Native result:** `uint8_t`.

**Форма вызова [`pcg_setseq_16_rxs_m_8_boundedrand_r`](../random.lm2#L2200):**

```lm2
random\pcg_c\pcg_setseq_16_rxs_m_8_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1934](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1934)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_db8d67e833c630e5"></a>
## `pcg_setseq_16_rxs_m_8_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_16_1cd2c8ea5a` | — |

```c
inline uint8_t pcg_setseq_16_rxs_m_8_random_r ( struct pcg_state_setseq_16 * rng )
```

**Native result:** `uint8_t`.

**Форма вызова [`pcg_setseq_16_rxs_m_8_random_r`](../random.lm2#L1071):**

```lm2
random\pcg_c\pcg_setseq_16_rxs_m_8_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1926](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1926)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3cc90009c1248fae"></a>
## `pcg_setseq_16_rxs_m_xs_16_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_16_1cd2c8ea5a` | — |
| `bound` | `c.uint16_t` | — |

```c
inline uint16_t pcg_setseq_16_rxs_m_xs_16_boundedrand_r ( struct pcg_state_setseq_16 * rng , uint16_t bound )
```

**Native result:** `uint16_t`.

**Форма вызова [`pcg_setseq_16_rxs_m_xs_16_boundedrand_r`](../random.lm2#L2178):**

```lm2
random\pcg_c\pcg_setseq_16_rxs_m_xs_16_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1700](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1700)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9917aa21848abd92"></a>
## `pcg_setseq_16_rxs_m_xs_16_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_16_1cd2c8ea5a` | — |

```c
inline uint16_t pcg_setseq_16_rxs_m_xs_16_random_r ( struct pcg_state_setseq_16 * rng )
```

**Native result:** `uint16_t`.

**Форма вызова [`pcg_setseq_16_rxs_m_xs_16_random_r`](../random.lm2#L1062):**

```lm2
random\pcg_c\pcg_setseq_16_rxs_m_xs_16_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1692](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1692)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9666adc5c84cba8f"></a>
## `pcg_setseq_16_srandom_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_16_1cd2c8ea5a` | — |
| `initstate` | `c.uint16_t` | — |
| `initseq` | `c.uint16_t` | — |

```c
inline void pcg_setseq_16_srandom_r ( struct pcg_state_setseq_16 * rng , uint16_t initstate , uint16_t initseq )
```

**Native result:** `void`.

**Форма вызова [`pcg_setseq_16_srandom_r`](../random.lm2#L2166):**

```lm2
random\pcg_c\pcg_setseq_16_srandom_r(input_rng input_initstate input_initseq)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:724](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L724)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2dbdcb9375b0cf96"></a>
## `pcg_setseq_16_step_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_16_1cd2c8ea5a` | — |

```c
inline void pcg_setseq_16_step_r ( struct pcg_state_setseq_16 * rng )
```

**Native result:** `void`.

**Форма вызова [`pcg_setseq_16_step_r`](../random.lm2#L1089):**

```lm2
random\pcg_c\pcg_setseq_16_step_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:492](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L492)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d8c302c078c50d78"></a>
## `pcg_setseq_16_xsh_rr_8_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_16_1cd2c8ea5a` | — |
| `bound` | `c.uint8_t` | — |

```c
inline uint8_t pcg_setseq_16_xsh_rr_8_boundedrand_r ( struct pcg_state_setseq_16 * rng , uint8_t bound )
```

**Native result:** `uint8_t`.

**Форма вызова [`pcg_setseq_16_xsh_rr_8_boundedrand_r`](../random.lm2#L2206):**

```lm2
random\pcg_c\pcg_setseq_16_xsh_rr_8_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1343](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1343)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_36c6e3955e48cd84"></a>
## `pcg_setseq_16_xsh_rr_8_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_16_1cd2c8ea5a` | — |

```c
inline uint8_t pcg_setseq_16_xsh_rr_8_random_r ( struct pcg_state_setseq_16 * rng )
```

**Native result:** `uint8_t`.

**Форма вызова [`pcg_setseq_16_xsh_rr_8_random_r`](../random.lm2#L1076):**

```lm2
random\pcg_c\pcg_setseq_16_xsh_rr_8_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1335](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1335)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1115b67dc4f4daf6"></a>
## `pcg_setseq_16_xsh_rs_8_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_16_1cd2c8ea5a` | — |
| `bound` | `c.uint8_t` | — |

```c
inline uint8_t pcg_setseq_16_xsh_rs_8_boundedrand_r ( struct pcg_state_setseq_16 * rng , uint8_t bound )
```

**Native result:** `uint8_t`.

**Форма вызова [`pcg_setseq_16_xsh_rs_8_boundedrand_r`](../random.lm2#L2212):**

```lm2
random\pcg_c\pcg_setseq_16_xsh_rs_8_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1032](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1032)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_828aa695ecd56059"></a>
## `pcg_setseq_16_xsh_rs_8_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_16_1cd2c8ea5a` | — |

```c
inline uint8_t pcg_setseq_16_xsh_rs_8_random_r ( struct pcg_state_setseq_16 * rng )
```

**Native result:** `uint8_t`.

**Форма вызова [`pcg_setseq_16_xsh_rs_8_random_r`](../random.lm2#L1081):**

```lm2
random\pcg_c\pcg_setseq_16_xsh_rs_8_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1024](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1024)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f6815fc60ccf204c"></a>
## `pcg_setseq_32_advance_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_32_ab0b1f6cd3` | — |
| `delta` | `c.uint32_t` | — |

```c
inline void pcg_setseq_32_advance_r ( struct pcg_state_setseq_32 * rng , uint32_t delta )
```

**Native result:** `void`.

**Форма вызова [`pcg_setseq_32_advance_r`](../random.lm2#L2258):**

```lm2
random\pcg_c\pcg_setseq_32_advance_r(input_rng input_delta)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:545](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L545)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0977ea334dbdc8bf"></a>
## `pcg_setseq_32_rxs_m_16_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_32_ab0b1f6cd3` | — |
| `bound` | `c.uint16_t` | — |

```c
inline uint16_t pcg_setseq_32_rxs_m_16_boundedrand_r ( struct pcg_state_setseq_32 * rng , uint16_t bound )
```

**Native result:** `uint16_t`.

**Форма вызова [`pcg_setseq_32_rxs_m_16_boundedrand_r`](../random.lm2#L2224):**

```lm2
random\pcg_c\pcg_setseq_32_rxs_m_16_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1953](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1953)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1aae5abebec41f39"></a>
## `pcg_setseq_32_rxs_m_16_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_32_ab0b1f6cd3` | — |

```c
inline uint16_t pcg_setseq_32_rxs_m_16_random_r ( struct pcg_state_setseq_32 * rng )
```

**Native result:** `uint16_t`.

**Форма вызова [`pcg_setseq_32_rxs_m_16_random_r`](../random.lm2#L1099):**

```lm2
random\pcg_c\pcg_setseq_32_rxs_m_16_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1945](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1945)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e60e5e0bff393dff"></a>
## `pcg_setseq_32_rxs_m_xs_32_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_32_ab0b1f6cd3` | — |
| `bound` | `c.uint32_t` | — |

```c
inline uint32_t pcg_setseq_32_rxs_m_xs_32_boundedrand_r ( struct pcg_state_setseq_32 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Форма вызова [`pcg_setseq_32_rxs_m_xs_32_boundedrand_r`](../random.lm2#L2248):**

```lm2
random\pcg_c\pcg_setseq_32_rxs_m_xs_32_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1720](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1720)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f8b5b23420d6496a"></a>
## `pcg_setseq_32_rxs_m_xs_32_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_32_ab0b1f6cd3` | — |

```c
inline uint32_t pcg_setseq_32_rxs_m_xs_32_random_r ( struct pcg_state_setseq_32 * rng )
```

**Native result:** `uint32_t`.

**Форма вызова [`pcg_setseq_32_rxs_m_xs_32_random_r`](../random.lm2#L1118):**

```lm2
random\pcg_c\pcg_setseq_32_rxs_m_xs_32_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1712](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1712)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f18e28abf138b9db"></a>
## `pcg_setseq_32_srandom_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_32_ab0b1f6cd3` | — |
| `initstate` | `c.uint32_t` | — |
| `initseq` | `c.uint32_t` | — |

```c
inline void pcg_setseq_32_srandom_r ( struct pcg_state_setseq_32 * rng , uint32_t initstate , uint32_t initseq )
```

**Native result:** `void`.

**Форма вызова [`pcg_setseq_32_srandom_r`](../random.lm2#L2271):**

```lm2
random\pcg_c\pcg_setseq_32_srandom_r(input_rng input_initstate input_initseq)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:757](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L757)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3c8105777190659a"></a>
## `pcg_setseq_32_step_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_32_ab0b1f6cd3` | — |

```c
inline void pcg_setseq_32_step_r ( struct pcg_state_setseq_32 * rng )
```

**Native result:** `void`.

**Форма вызова [`pcg_setseq_32_step_r`](../random.lm2#L1126):**

```lm2
random\pcg_c\pcg_setseq_32_step_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:540](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L540)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c5525100d130cb68"></a>
## `pcg_setseq_32_xsh_rr_16_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_32_ab0b1f6cd3` | — |
| `bound` | `c.uint16_t` | — |

```c
inline uint16_t pcg_setseq_32_xsh_rr_16_boundedrand_r ( struct pcg_state_setseq_32 * rng , uint16_t bound )
```

**Native result:** `uint16_t`.

**Форма вызова [`pcg_setseq_32_xsh_rr_16_boundedrand_r`](../random.lm2#L2230):**

```lm2
random\pcg_c\pcg_setseq_32_xsh_rr_16_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1363](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1363)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_be263e99412a18e7"></a>
## `pcg_setseq_32_xsh_rr_16_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_32_ab0b1f6cd3` | — |

```c
inline uint16_t pcg_setseq_32_xsh_rr_16_random_r ( struct pcg_state_setseq_32 * rng )
```

**Native result:** `uint16_t`.

**Форма вызова [`pcg_setseq_32_xsh_rr_16_random_r`](../random.lm2#L1104):**

```lm2
random\pcg_c\pcg_setseq_32_xsh_rr_16_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1355](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1355)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c515d2fbd2c59c89"></a>
## `pcg_setseq_32_xsh_rs_16_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_32_ab0b1f6cd3` | — |
| `bound` | `c.uint16_t` | — |

```c
inline uint16_t pcg_setseq_32_xsh_rs_16_boundedrand_r ( struct pcg_state_setseq_32 * rng , uint16_t bound )
```

**Native result:** `uint16_t`.

**Форма вызова [`pcg_setseq_32_xsh_rs_16_boundedrand_r`](../random.lm2#L2236):**

```lm2
random\pcg_c\pcg_setseq_32_xsh_rs_16_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1052](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1052)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9758ef78d9119c61"></a>
## `pcg_setseq_32_xsh_rs_16_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_32_ab0b1f6cd3` | — |

```c
inline uint16_t pcg_setseq_32_xsh_rs_16_random_r ( struct pcg_state_setseq_32 * rng )
```

**Native result:** `uint16_t`.

**Форма вызова [`pcg_setseq_32_xsh_rs_16_random_r`](../random.lm2#L1109):**

```lm2
random\pcg_c\pcg_setseq_32_xsh_rs_16_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1044](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1044)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_567e0a12ff144f9b"></a>
## `pcg_setseq_64_advance_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_64_e6c1b0aaf3` | — |
| `delta` | `c.uint64_t` | — |

```c
inline void pcg_setseq_64_advance_r ( struct pcg_state_setseq_64 * rng , uint64_t delta )
```

**Native result:** `void`.

**Форма вызова [`pcg_setseq_64_advance_r`](../random.lm2#L2329):**

```lm2
random\pcg_c\pcg_setseq_64_advance_r(input_rng input_delta)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:593](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L593)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_de7fbee6a5ef8cb0"></a>
## `pcg_setseq_64_rxs_m_32_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_64_e6c1b0aaf3` | — |
| `bound` | `c.uint32_t` | — |

```c
inline uint32_t pcg_setseq_64_rxs_m_32_boundedrand_r ( struct pcg_state_setseq_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Форма вызова [`pcg_setseq_64_rxs_m_32_boundedrand_r`](../random.lm2#L2283):**

```lm2
random\pcg_c\pcg_setseq_64_rxs_m_32_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1972](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1972)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1e892625cefd4c06"></a>
## `pcg_setseq_64_rxs_m_32_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_64_e6c1b0aaf3` | — |

```c
inline uint32_t pcg_setseq_64_rxs_m_32_random_r ( struct pcg_state_setseq_64 * rng )
```

**Native result:** `uint32_t`.

**Форма вызова [`pcg_setseq_64_rxs_m_32_random_r`](../random.lm2#L1136):**

```lm2
random\pcg_c\pcg_setseq_64_rxs_m_32_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1964](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1964)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7f160badbf351733"></a>
## `pcg_setseq_64_rxs_m_xs_64_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_64_e6c1b0aaf3` | — |
| `bound` | `c.uint64_t` | — |

```c
inline uint64_t pcg_setseq_64_rxs_m_xs_64_boundedrand_r ( struct pcg_state_setseq_64 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_setseq_64_rxs_m_xs_64_boundedrand_r`](../random.lm2#L2313):**

```lm2
random\pcg_c\pcg_setseq_64_rxs_m_xs_64_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1740](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1740)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0f124a7d240347c6"></a>
## `pcg_setseq_64_rxs_m_xs_64_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_64_e6c1b0aaf3` | — |

```c
inline uint64_t pcg_setseq_64_rxs_m_xs_64_random_r ( struct pcg_state_setseq_64 * rng )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_setseq_64_rxs_m_xs_64_random_r`](../random.lm2#L1160):**

```lm2
random\pcg_c\pcg_setseq_64_rxs_m_xs_64_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1732](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1732)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_46c6b8f65765acb1"></a>
## `pcg_setseq_64_srandom_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_64_e6c1b0aaf3` | — |
| `initstate` | `c.uint64_t` | — |
| `initseq` | `c.uint64_t` | — |

```c
inline void pcg_setseq_64_srandom_r ( struct pcg_state_setseq_64 * rng , uint64_t initstate , uint64_t initseq )
```

**Native result:** `void`.

**Форма вызова [`pcg_setseq_64_srandom_r`](../random.lm2#L2342):**

```lm2
random\pcg_c\pcg_setseq_64_srandom_r(input_rng input_initstate input_initseq)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:790](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L790)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e232ab3a1ce16dd6"></a>
## `pcg_setseq_64_step_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_64_e6c1b0aaf3` | — |

```c
inline void pcg_setseq_64_step_r ( struct pcg_state_setseq_64 * rng )
```

**Native result:** `void`.

**Форма вызова [`pcg_setseq_64_step_r`](../random.lm2#L1173):**

```lm2
random\pcg_c\pcg_setseq_64_step_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:588](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L588)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f0d444d7d4a762b2"></a>
## `pcg_setseq_64_xsh_rr_32_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_64_e6c1b0aaf3` | — |
| `bound` | `c.uint32_t` | — |

```c
inline uint32_t pcg_setseq_64_xsh_rr_32_boundedrand_r ( struct pcg_state_setseq_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Форма вызова [`pcg_setseq_64_xsh_rr_32_boundedrand_r`](../random.lm2#L2289):**

```lm2
random\pcg_c\pcg_setseq_64_xsh_rr_32_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1383](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1383)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7f3ece29f5af3379"></a>
## `pcg_setseq_64_xsh_rr_32_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_64_e6c1b0aaf3` | — |

```c
inline uint32_t pcg_setseq_64_xsh_rr_32_random_r ( struct pcg_state_setseq_64 * rng )
```

**Native result:** `uint32_t`.

**Форма вызова [`pcg_setseq_64_xsh_rr_32_random_r`](../random.lm2#L1141):**

```lm2
random\pcg_c\pcg_setseq_64_xsh_rr_32_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1375](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1375)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9ecd49ff11f185a4"></a>
## `pcg_setseq_64_xsh_rs_32_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_64_e6c1b0aaf3` | — |
| `bound` | `c.uint32_t` | — |

```c
inline uint32_t pcg_setseq_64_xsh_rs_32_boundedrand_r ( struct pcg_state_setseq_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Форма вызова [`pcg_setseq_64_xsh_rs_32_boundedrand_r`](../random.lm2#L2295):**

```lm2
random\pcg_c\pcg_setseq_64_xsh_rs_32_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1072](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1072)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_42ab6e6f1c355ff0"></a>
## `pcg_setseq_64_xsh_rs_32_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_64_e6c1b0aaf3` | — |

```c
inline uint32_t pcg_setseq_64_xsh_rs_32_random_r ( struct pcg_state_setseq_64 * rng )
```

**Native result:** `uint32_t`.

**Форма вызова [`pcg_setseq_64_xsh_rs_32_random_r`](../random.lm2#L1146):**

```lm2
random\pcg_c\pcg_setseq_64_xsh_rs_32_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1064](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1064)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1187d13081d675ec"></a>
## `pcg_setseq_64_xsl_rr_32_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_64_e6c1b0aaf3` | — |
| `bound` | `c.uint32_t` | — |

```c
inline uint32_t pcg_setseq_64_xsl_rr_32_boundedrand_r ( struct pcg_state_setseq_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Форма вызова [`pcg_setseq_64_xsl_rr_32_boundedrand_r`](../random.lm2#L2301):**

```lm2
random\pcg_c\pcg_setseq_64_xsl_rr_32_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:2172](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2172)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_29ca632a6853e939"></a>
## `pcg_setseq_64_xsl_rr_32_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_64_e6c1b0aaf3` | — |

```c
inline uint32_t pcg_setseq_64_xsl_rr_32_random_r ( struct pcg_state_setseq_64 * rng )
```

**Native result:** `uint32_t`.

**Форма вызова [`pcg_setseq_64_xsl_rr_32_random_r`](../random.lm2#L1151):**

```lm2
random\pcg_c\pcg_setseq_64_xsl_rr_32_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:2164](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2164)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6522081f0390abed"></a>
## `pcg_setseq_64_xsl_rr_rr_64_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_64_e6c1b0aaf3` | — |
| `bound` | `c.uint64_t` | — |

```c
inline uint64_t pcg_setseq_64_xsl_rr_rr_64_boundedrand_r ( struct pcg_state_setseq_64 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_setseq_64_xsl_rr_rr_64_boundedrand_r`](../random.lm2#L2319):**

```lm2
random\pcg_c\pcg_setseq_64_xsl_rr_rr_64_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:2338](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2338)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_598626ceda32126a"></a>
## `pcg_setseq_64_xsl_rr_rr_64_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_64_e6c1b0aaf3` | — |

```c
inline uint64_t pcg_setseq_64_xsl_rr_rr_64_random_r ( struct pcg_state_setseq_64 * rng )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_setseq_64_xsl_rr_rr_64_random_r`](../random.lm2#L1165):**

```lm2
random\pcg_c\pcg_setseq_64_xsl_rr_rr_64_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:2330](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2330)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ba3a420e673fe4d9"></a>
## `pcg_setseq_8_advance_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_8_c06601654e` | — |
| `delta` | `c.uint8_t` | — |

```c
inline void pcg_setseq_8_advance_r ( struct pcg_state_setseq_8 * rng , uint8_t delta )
```

**Native result:** `void`.

**Форма вызова [`pcg_setseq_8_advance_r`](../random.lm2#L2364):**

```lm2
random\pcg_c\pcg_setseq_8_advance_r(input_rng input_delta)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:449](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L449)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5afe2d7bd8862f41"></a>
## `pcg_setseq_8_rxs_m_xs_8_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_8_c06601654e` | — |
| `bound` | `c.uint8_t` | — |

```c
inline uint8_t pcg_setseq_8_rxs_m_xs_8_boundedrand_r ( struct pcg_state_setseq_8 * rng , uint8_t bound )
```

**Native result:** `uint8_t`.

**Форма вызова [`pcg_setseq_8_rxs_m_xs_8_boundedrand_r`](../random.lm2#L2354):**

```lm2
random\pcg_c\pcg_setseq_8_rxs_m_xs_8_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1680](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1680)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8e1987c97a9fcb15"></a>
## `pcg_setseq_8_rxs_m_xs_8_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_8_c06601654e` | — |

```c
inline uint8_t pcg_setseq_8_rxs_m_xs_8_random_r ( struct pcg_state_setseq_8 * rng )
```

**Native result:** `uint8_t`.

**Форма вызова [`pcg_setseq_8_rxs_m_xs_8_random_r`](../random.lm2#L1183):**

```lm2
random\pcg_c\pcg_setseq_8_rxs_m_xs_8_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1672](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1672)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d93c106b0cf1558c"></a>
## `pcg_setseq_8_srandom_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_8_c06601654e` | — |
| `initstate` | `c.uint8_t` | — |
| `initseq` | `c.uint8_t` | — |

```c
inline void pcg_setseq_8_srandom_r ( struct pcg_state_setseq_8 * rng , uint8_t initstate , uint8_t initseq )
```

**Native result:** `void`.

**Форма вызова [`pcg_setseq_8_srandom_r`](../random.lm2#L2377):**

```lm2
random\pcg_c\pcg_setseq_8_srandom_r(input_rng input_initstate input_initseq)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:691](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L691)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ef957a575cb0001c"></a>
## `pcg_setseq_8_step_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_setseq_8_c06601654e` | — |

```c
inline void pcg_setseq_8_step_r ( struct pcg_state_setseq_8 * rng )
```

**Native result:** `void`.

**Форма вызова [`pcg_setseq_8_step_r`](../random.lm2#L1191):**

```lm2
random\pcg_c\pcg_setseq_8_step_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:444](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L444)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_69deb3aedcc47a74"></a>
## `pcg_unique_128_advance_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_128_74d4358782` | — |
| `delta` | `c.pcg128_t` | — |

```c
inline void pcg_unique_128_advance_r ( struct pcg_state_128 * rng , pcg128_t delta )
```

**Native result:** `void`.

**Форма вызова [`pcg_unique_128_advance_r`](../random.lm2#L1528):**

```lm2
random\pcg_c\pcg_unique_128_advance_r(input_rng input_delta)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:641](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L641)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b3926941df6583a1"></a>
## `pcg_unique_128_rxs_m_64_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_128_74d4358782` | — |
| `bound` | `c.uint64_t` | — |

```c
inline uint64_t pcg_unique_128_rxs_m_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_unique_128_rxs_m_64_boundedrand_r`](../random.lm2#L1610):**

```lm2
random\pcg_c\pcg_unique_128_rxs_m_64_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1914](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1914)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ace26f722be6be78"></a>
## `pcg_unique_128_rxs_m_64_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_128_74d4358782` | — |

```c
inline uint64_t pcg_unique_128_rxs_m_64_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_unique_128_rxs_m_64_random_r`](../random.lm2#L664):**

```lm2
random\pcg_c\pcg_unique_128_rxs_m_64_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1906](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1906)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b1749c95b267bf05"></a>
## `pcg_unique_128_rxs_m_xs_128_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_128_74d4358782` | — |
| `bound` | `c.pcg128_t` | — |

```c
inline pcg128_t pcg_unique_128_rxs_m_xs_128_boundedrand_r ( struct pcg_state_128 * rng , pcg128_t bound )
```

**Native result:** `pcg128_t`.

**Форма вызова [`pcg_unique_128_rxs_m_xs_128_boundedrand_r`](../random.lm2#L1500):**

```lm2
random\pcg_c\pcg_unique_128_rxs_m_xs_128_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1660](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1660)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_687725c376c067dd"></a>
## `pcg_unique_128_rxs_m_xs_128_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_128_74d4358782` | — |

```c
inline pcg128_t pcg_unique_128_rxs_m_xs_128_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `pcg128_t`.

**Форма вызова [`pcg_unique_128_rxs_m_xs_128_random_r`](../random.lm2#L610):**

```lm2
random\pcg_c\pcg_unique_128_rxs_m_xs_128_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1651](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1651)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7f19bad2b739a529"></a>
## `pcg_unique_128_srandom_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_128_74d4358782` | — |
| `initstate` | `c.pcg128_t` | — |

```c
inline void pcg_unique_128_srandom_r ( struct pcg_state_128 * rng , pcg128_t initstate )
```

**Native result:** `void`.

**Форма вызова [`pcg_unique_128_srandom_r`](../random.lm2#L1550):**

```lm2
random\pcg_c\pcg_unique_128_srandom_r(input_rng input_initstate)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:819](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L819)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c2fffa71ec2e9b86"></a>
## `pcg_unique_128_step_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_128_74d4358782` | — |

```c
inline void pcg_unique_128_step_r ( struct pcg_state_128 * rng )
```

**Native result:** `void`.

**Форма вызова [`pcg_unique_128_step_r`](../random.lm2#L697):**

```lm2
random\pcg_c\pcg_unique_128_step_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:633](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L633)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_48953b1ad160dd24"></a>
## `pcg_unique_128_xsh_rr_64_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_128_74d4358782` | — |
| `bound` | `c.uint64_t` | — |

```c
inline uint64_t pcg_unique_128_xsh_rr_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_unique_128_xsh_rr_64_boundedrand_r`](../random.lm2#L1616):**

```lm2
random\pcg_c\pcg_unique_128_xsh_rr_64_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1323](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1323)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a2a3164ab737df18"></a>
## `pcg_unique_128_xsh_rr_64_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_128_74d4358782` | — |

```c
inline uint64_t pcg_unique_128_xsh_rr_64_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_unique_128_xsh_rr_64_random_r`](../random.lm2#L669):**

```lm2
random\pcg_c\pcg_unique_128_xsh_rr_64_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1314](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1314)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_07f0d0750f8328ef"></a>
## `pcg_unique_128_xsh_rs_64_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_128_74d4358782` | — |
| `bound` | `c.uint64_t` | — |

```c
inline uint64_t pcg_unique_128_xsh_rs_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_unique_128_xsh_rs_64_boundedrand_r`](../random.lm2#L1622):**

```lm2
random\pcg_c\pcg_unique_128_xsh_rs_64_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1012](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1012)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_343d22021f071ed6"></a>
## `pcg_unique_128_xsh_rs_64_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_128_74d4358782` | — |

```c
inline uint64_t pcg_unique_128_xsh_rs_64_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_unique_128_xsh_rs_64_random_r`](../random.lm2#L674):**

```lm2
random\pcg_c\pcg_unique_128_xsh_rs_64_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1003](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1003)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e125e4e3b8c89c8c"></a>
## `pcg_unique_128_xsl_rr_64_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_128_74d4358782` | — |
| `bound` | `c.uint64_t` | — |

```c
inline uint64_t pcg_unique_128_xsl_rr_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_unique_128_xsl_rr_64_boundedrand_r`](../random.lm2#L1628):**

```lm2
random\pcg_c\pcg_unique_128_xsl_rr_64_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:2151](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2151)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_21f5ebf28e82bc49"></a>
## `pcg_unique_128_xsl_rr_64_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_128_74d4358782` | — |

```c
inline uint64_t pcg_unique_128_xsl_rr_64_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_unique_128_xsl_rr_64_random_r`](../random.lm2#L679):**

```lm2
random\pcg_c\pcg_unique_128_xsl_rr_64_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:2142](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2142)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4a766cefb7bebd84"></a>
## `pcg_unique_128_xsl_rr_rr_128_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_128_74d4358782` | — |
| `bound` | `c.pcg128_t` | — |

```c
inline pcg128_t pcg_unique_128_xsl_rr_rr_128_boundedrand_r ( struct pcg_state_128 * rng , pcg128_t bound )
```

**Native result:** `pcg128_t`.

**Форма вызова [`pcg_unique_128_xsl_rr_rr_128_boundedrand_r`](../random.lm2#L1506):**

```lm2
random\pcg_c\pcg_unique_128_xsl_rr_rr_128_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:2317](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2317)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_41b45c27e0f3708b"></a>
## `pcg_unique_128_xsl_rr_rr_128_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_128_74d4358782` | — |

```c
inline pcg128_t pcg_unique_128_xsl_rr_rr_128_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `pcg128_t`.

**Форма вызова [`pcg_unique_128_xsl_rr_rr_128_random_r`](../random.lm2#L615):**

```lm2
random\pcg_c\pcg_unique_128_xsl_rr_rr_128_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:2308](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2308)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c1e9a8ea276336ee"></a>
## `pcg_unique_16_advance_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_16_7cbff6e0d7` | — |
| `delta` | `c.uint16_t` | — |

```c
inline void pcg_unique_16_advance_r ( struct pcg_state_16 * rng , uint16_t delta )
```

**Native result:** `void`.

**Форма вызова [`pcg_unique_16_advance_r`](../random.lm2#L1668):**

```lm2
random\pcg_c\pcg_unique_16_advance_r(input_rng input_delta)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:485](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L485)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1e5d955c16e22d2a"></a>
## `pcg_unique_16_rxs_m_8_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_16_7cbff6e0d7` | — |
| `bound` | `c.uint8_t` | — |

```c
inline uint8_t pcg_unique_16_rxs_m_8_boundedrand_r ( struct pcg_state_16 * rng , uint8_t bound )
```

**Native result:** `uint8_t`.

**Форма вызова [`pcg_unique_16_rxs_m_8_boundedrand_r`](../random.lm2#L1738):**

```lm2
random\pcg_c\pcg_unique_16_rxs_m_8_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1858](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1858)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0fb0e028e13e6874"></a>
## `pcg_unique_16_rxs_m_8_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_16_7cbff6e0d7` | — |

```c
inline uint8_t pcg_unique_16_rxs_m_8_random_r ( struct pcg_state_16 * rng )
```

**Native result:** `uint8_t`.

**Форма вызова [`pcg_unique_16_rxs_m_8_random_r`](../random.lm2#L754):**

```lm2
random\pcg_c\pcg_unique_16_rxs_m_8_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1851](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1851)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5aa23bf7b163f1ea"></a>
## `pcg_unique_16_rxs_m_xs_16_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_16_7cbff6e0d7` | — |
| `bound` | `c.uint16_t` | — |

```c
inline uint16_t pcg_unique_16_rxs_m_xs_16_boundedrand_r ( struct pcg_state_16 * rng , uint16_t bound )
```

**Native result:** `uint16_t`.

**Форма вызова [`pcg_unique_16_rxs_m_xs_16_boundedrand_r`](../random.lm2#L1646):**

```lm2
random\pcg_c\pcg_unique_16_rxs_m_xs_16_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1601](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1601)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7fd1b4c759f962f3"></a>
## `pcg_unique_16_rxs_m_xs_16_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_16_7cbff6e0d7` | — |

```c
inline uint16_t pcg_unique_16_rxs_m_xs_16_random_r ( struct pcg_state_16 * rng )
```

**Native result:** `uint16_t`.

**Форма вызова [`pcg_unique_16_rxs_m_xs_16_random_r`](../random.lm2#L712):**

```lm2
random\pcg_c\pcg_unique_16_rxs_m_xs_16_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1593](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1593)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_73398861602c3366"></a>
## `pcg_unique_16_srandom_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_16_7cbff6e0d7` | — |
| `initstate` | `c.uint16_t` | — |

```c
inline void pcg_unique_16_srandom_r ( struct pcg_state_16 * rng , uint16_t initstate )
```

**Native result:** `void`.

**Форма вызова [`pcg_unique_16_srandom_r`](../random.lm2#L1690):**

```lm2
random\pcg_c\pcg_unique_16_srandom_r(input_rng input_initstate)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:715](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L715)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6a256a82f3f2c9d2"></a>
## `pcg_unique_16_step_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_16_7cbff6e0d7` | — |

```c
inline void pcg_unique_16_step_r ( struct pcg_state_16 * rng )
```

**Native result:** `void`.

**Форма вызова [`pcg_unique_16_step_r`](../random.lm2#L782):**

```lm2
random\pcg_c\pcg_unique_16_step_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:479](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L479)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_606957d4d1bf22b4"></a>
## `pcg_unique_16_xsh_rr_8_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_16_7cbff6e0d7` | — |
| `bound` | `c.uint8_t` | — |

```c
inline uint8_t pcg_unique_16_xsh_rr_8_boundedrand_r ( struct pcg_state_16 * rng , uint8_t bound )
```

**Native result:** `uint8_t`.

**Форма вызова [`pcg_unique_16_xsh_rr_8_boundedrand_r`](../random.lm2#L1744):**

```lm2
random\pcg_c\pcg_unique_16_xsh_rr_8_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1266](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1266)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_41925012425037b2"></a>
## `pcg_unique_16_xsh_rr_8_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_16_7cbff6e0d7` | — |

```c
inline uint8_t pcg_unique_16_xsh_rr_8_random_r ( struct pcg_state_16 * rng )
```

**Native result:** `uint8_t`.

**Форма вызова [`pcg_unique_16_xsh_rr_8_random_r`](../random.lm2#L759):**

```lm2
random\pcg_c\pcg_unique_16_xsh_rr_8_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1259](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1259)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4231db207c6da996"></a>
## `pcg_unique_16_xsh_rs_8_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_16_7cbff6e0d7` | — |
| `bound` | `c.uint8_t` | — |

```c
inline uint8_t pcg_unique_16_xsh_rs_8_boundedrand_r ( struct pcg_state_16 * rng , uint8_t bound )
```

**Native result:** `uint8_t`.

**Форма вызова [`pcg_unique_16_xsh_rs_8_boundedrand_r`](../random.lm2#L1750):**

```lm2
random\pcg_c\pcg_unique_16_xsh_rs_8_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:955](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L955)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b253331a369dae01"></a>
## `pcg_unique_16_xsh_rs_8_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_16_7cbff6e0d7` | — |

```c
inline uint8_t pcg_unique_16_xsh_rs_8_random_r ( struct pcg_state_16 * rng )
```

**Native result:** `uint8_t`.

**Форма вызова [`pcg_unique_16_xsh_rs_8_random_r`](../random.lm2#L764):**

```lm2
random\pcg_c\pcg_unique_16_xsh_rs_8_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:948](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L948)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f540f6cf940007db"></a>
## `pcg_unique_32_advance_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_32_3f3bca7386` | — |
| `delta` | `c.uint32_t` | — |

```c
inline void pcg_unique_32_advance_r ( struct pcg_state_32 * rng , uint32_t delta )
```

**Native result:** `void`.

**Форма вызова [`pcg_unique_32_advance_r`](../random.lm2#L1850):**

```lm2
random\pcg_c\pcg_unique_32_advance_r(input_rng input_delta)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:533](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L533)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d305b0cbd0455956"></a>
## `pcg_unique_32_rxs_m_16_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_32_3f3bca7386` | — |
| `bound` | `c.uint16_t` | — |

```c
inline uint16_t pcg_unique_32_rxs_m_16_boundedrand_r ( struct pcg_state_32 * rng , uint16_t bound )
```

**Native result:** `uint16_t`.

**Форма вызова [`pcg_unique_32_rxs_m_16_boundedrand_r`](../random.lm2#L1798):**

```lm2
random\pcg_c\pcg_unique_32_rxs_m_16_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1876](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1876)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5ffe36aabe0f37a9"></a>
## `pcg_unique_32_rxs_m_16_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_32_3f3bca7386` | — |

```c
inline uint16_t pcg_unique_32_rxs_m_16_random_r ( struct pcg_state_32 * rng )
```

**Native result:** `uint16_t`.

**Форма вызова [`pcg_unique_32_rxs_m_16_random_r`](../random.lm2#L822):**

```lm2
random\pcg_c\pcg_unique_32_rxs_m_16_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1869](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1869)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_668eda75048321f9"></a>
## `pcg_unique_32_rxs_m_xs_32_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_32_3f3bca7386` | — |
| `bound` | `c.uint32_t` | — |

```c
inline uint32_t pcg_unique_32_rxs_m_xs_32_boundedrand_r ( struct pcg_state_32 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Форма вызова [`pcg_unique_32_rxs_m_xs_32_boundedrand_r`](../random.lm2#L1828):**

```lm2
random\pcg_c\pcg_unique_32_rxs_m_xs_32_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1620](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1620)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_200e15fa28cc0978"></a>
## `pcg_unique_32_rxs_m_xs_32_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_32_3f3bca7386` | — |

```c
inline uint32_t pcg_unique_32_rxs_m_xs_32_random_r ( struct pcg_state_32 * rng )
```

**Native result:** `uint32_t`.

**Форма вызова [`pcg_unique_32_rxs_m_xs_32_random_r`](../random.lm2#L846):**

```lm2
random\pcg_c\pcg_unique_32_rxs_m_xs_32_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1612](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1612)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2f9e73c4eb0ba821"></a>
## `pcg_unique_32_srandom_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_32_3f3bca7386` | — |
| `initstate` | `c.uint32_t` | — |

```c
inline void pcg_unique_32_srandom_r ( struct pcg_state_32 * rng , uint32_t initstate )
```

**Native result:** `void`.

**Форма вызова [`pcg_unique_32_srandom_r`](../random.lm2#L1872):**

```lm2
random\pcg_c\pcg_unique_32_srandom_r(input_rng input_initstate)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:748](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L748)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f3043c8df4332114"></a>
## `pcg_unique_32_step_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_32_3f3bca7386` | — |

```c
inline void pcg_unique_32_step_r ( struct pcg_state_32 * rng )
```

**Native result:** `void`.

**Форма вызова [`pcg_unique_32_step_r`](../random.lm2#L864):**

```lm2
random\pcg_c\pcg_unique_32_step_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:527](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L527)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d41b02514baf51e7"></a>
## `pcg_unique_32_xsh_rr_16_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_32_3f3bca7386` | — |
| `bound` | `c.uint16_t` | — |

```c
inline uint16_t pcg_unique_32_xsh_rr_16_boundedrand_r ( struct pcg_state_32 * rng , uint16_t bound )
```

**Native result:** `uint16_t`.

**Форма вызова [`pcg_unique_32_xsh_rr_16_boundedrand_r`](../random.lm2#L1804):**

```lm2
random\pcg_c\pcg_unique_32_xsh_rr_16_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1284](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1284)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c754f0c1421617b6"></a>
## `pcg_unique_32_xsh_rr_16_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_32_3f3bca7386` | — |

```c
inline uint16_t pcg_unique_32_xsh_rr_16_random_r ( struct pcg_state_32 * rng )
```

**Native result:** `uint16_t`.

**Форма вызова [`pcg_unique_32_xsh_rr_16_random_r`](../random.lm2#L827):**

```lm2
random\pcg_c\pcg_unique_32_xsh_rr_16_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1277](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1277)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_81d93aa7abd3d269"></a>
## `pcg_unique_32_xsh_rs_16_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_32_3f3bca7386` | — |
| `bound` | `c.uint16_t` | — |

```c
inline uint16_t pcg_unique_32_xsh_rs_16_boundedrand_r ( struct pcg_state_32 * rng , uint16_t bound )
```

**Native result:** `uint16_t`.

**Форма вызова [`pcg_unique_32_xsh_rs_16_boundedrand_r`](../random.lm2#L1810):**

```lm2
random\pcg_c\pcg_unique_32_xsh_rs_16_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:973](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L973)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0003c362653ff32c"></a>
## `pcg_unique_32_xsh_rs_16_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_32_3f3bca7386` | — |

```c
inline uint16_t pcg_unique_32_xsh_rs_16_random_r ( struct pcg_state_32 * rng )
```

**Native result:** `uint16_t`.

**Форма вызова [`pcg_unique_32_xsh_rs_16_random_r`](../random.lm2#L832):**

```lm2
random\pcg_c\pcg_unique_32_xsh_rs_16_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:966](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L966)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_39209439ad62d786"></a>
## `pcg_unique_64_advance_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_64_2d75b18fde` | — |
| `delta` | `c.uint64_t` | — |

```c
inline void pcg_unique_64_advance_r ( struct pcg_state_64 * rng , uint64_t delta )
```

**Native result:** `void`.

**Форма вызова [`pcg_unique_64_advance_r`](../random.lm2#L2002):**

```lm2
random\pcg_c\pcg_unique_64_advance_r(input_rng input_delta)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:581](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L581)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_181149d1bb34a207"></a>
## `pcg_unique_64_rxs_m_32_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_64_2d75b18fde` | — |
| `bound` | `c.uint32_t` | — |

```c
inline uint32_t pcg_unique_64_rxs_m_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Форма вызова [`pcg_unique_64_rxs_m_32_boundedrand_r`](../random.lm2#L1932):**

```lm2
random\pcg_c\pcg_unique_64_rxs_m_32_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1894](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1894)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a0e836d96266bb17"></a>
## `pcg_unique_64_rxs_m_32_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_64_2d75b18fde` | — |

```c
inline uint32_t pcg_unique_64_rxs_m_32_random_r ( struct pcg_state_64 * rng )
```

**Native result:** `uint32_t`.

**Форма вызова [`pcg_unique_64_rxs_m_32_random_r`](../random.lm2#L915):**

```lm2
random\pcg_c\pcg_unique_64_rxs_m_32_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1887](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1887)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bccbdb40d991011f"></a>
## `pcg_unique_64_rxs_m_xs_64_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_64_2d75b18fde` | — |
| `bound` | `c.uint64_t` | — |

```c
inline uint64_t pcg_unique_64_rxs_m_xs_64_boundedrand_r ( struct pcg_state_64 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_unique_64_rxs_m_xs_64_boundedrand_r`](../random.lm2#L1974):**

```lm2
random\pcg_c\pcg_unique_64_rxs_m_xs_64_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1639](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1639)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2ed62443c2af5792"></a>
## `pcg_unique_64_rxs_m_xs_64_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_64_2d75b18fde` | — |

```c
inline uint64_t pcg_unique_64_rxs_m_xs_64_random_r ( struct pcg_state_64 * rng )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_unique_64_rxs_m_xs_64_random_r`](../random.lm2#L950):**

```lm2
random\pcg_c\pcg_unique_64_rxs_m_xs_64_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1631](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1631)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2701047ef2719977"></a>
## `pcg_unique_64_srandom_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_64_2d75b18fde` | — |
| `initstate` | `c.uint64_t` | — |

```c
inline void pcg_unique_64_srandom_r ( struct pcg_state_64 * rng , uint64_t initstate )
```

**Native result:** `void`.

**Форма вызова [`pcg_unique_64_srandom_r`](../random.lm2#L2024):**

```lm2
random\pcg_c\pcg_unique_64_srandom_r(input_rng input_initstate)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:781](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L781)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_231b7725c74f1aaf"></a>
## `pcg_unique_64_step_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_64_2d75b18fde` | — |

```c
inline void pcg_unique_64_step_r ( struct pcg_state_64 * rng )
```

**Native result:** `void`.

**Форма вызова [`pcg_unique_64_step_r`](../random.lm2#L973):**

```lm2
random\pcg_c\pcg_unique_64_step_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:575](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L575)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_20bf3fc909614362"></a>
## `pcg_unique_64_xsh_rr_32_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_64_2d75b18fde` | — |
| `bound` | `c.uint32_t` | — |

```c
inline uint32_t pcg_unique_64_xsh_rr_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Форма вызова [`pcg_unique_64_xsh_rr_32_boundedrand_r`](../random.lm2#L1938):**

```lm2
random\pcg_c\pcg_unique_64_xsh_rr_32_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1302](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1302)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f6085746025dfd64"></a>
## `pcg_unique_64_xsh_rr_32_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_64_2d75b18fde` | — |

```c
inline uint32_t pcg_unique_64_xsh_rr_32_random_r ( struct pcg_state_64 * rng )
```

**Native result:** `uint32_t`.

**Форма вызова [`pcg_unique_64_xsh_rr_32_random_r`](../random.lm2#L920):**

```lm2
random\pcg_c\pcg_unique_64_xsh_rr_32_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:1295](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1295)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_eab368e6577f7a93"></a>
## `pcg_unique_64_xsh_rs_32_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_64_2d75b18fde` | — |
| `bound` | `c.uint32_t` | — |

```c
inline uint32_t pcg_unique_64_xsh_rs_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Форма вызова [`pcg_unique_64_xsh_rs_32_boundedrand_r`](../random.lm2#L1944):**

```lm2
random\pcg_c\pcg_unique_64_xsh_rs_32_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:991](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L991)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dfb0c29775d6ec81"></a>
## `pcg_unique_64_xsh_rs_32_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_64_2d75b18fde` | — |

```c
inline uint32_t pcg_unique_64_xsh_rs_32_random_r ( struct pcg_state_64 * rng )
```

**Native result:** `uint32_t`.

**Форма вызова [`pcg_unique_64_xsh_rs_32_random_r`](../random.lm2#L925):**

```lm2
random\pcg_c\pcg_unique_64_xsh_rs_32_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:984](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L984)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_daea004da0a17b21"></a>
## `pcg_unique_64_xsl_rr_32_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_64_2d75b18fde` | — |
| `bound` | `c.uint32_t` | — |

```c
inline uint32_t pcg_unique_64_xsl_rr_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Форма вызова [`pcg_unique_64_xsl_rr_32_boundedrand_r`](../random.lm2#L1950):**

```lm2
random\pcg_c\pcg_unique_64_xsl_rr_32_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:2130](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2130)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_492c61ae407faf76"></a>
## `pcg_unique_64_xsl_rr_32_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_64_2d75b18fde` | — |

```c
inline uint32_t pcg_unique_64_xsl_rr_32_random_r ( struct pcg_state_64 * rng )
```

**Native result:** `uint32_t`.

**Форма вызова [`pcg_unique_64_xsl_rr_32_random_r`](../random.lm2#L930):**

```lm2
random\pcg_c\pcg_unique_64_xsl_rr_32_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:2123](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2123)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_21511586ac55e9c2"></a>
## `pcg_unique_64_xsl_rr_rr_64_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_64_2d75b18fde` | — |
| `bound` | `c.uint64_t` | — |

```c
inline uint64_t pcg_unique_64_xsl_rr_rr_64_boundedrand_r ( struct pcg_state_64 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_unique_64_xsl_rr_rr_64_boundedrand_r`](../random.lm2#L1980):**

```lm2
random\pcg_c\pcg_unique_64_xsl_rr_rr_64_boundedrand_r(input_rng input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:2296](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2296)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3e9c4cccb29354b5"></a>
## `pcg_unique_64_xsl_rr_rr_64_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_64_2d75b18fde` | — |

```c
inline uint64_t pcg_unique_64_xsl_rr_rr_64_random_r ( struct pcg_state_64 * rng )
```

**Native result:** `uint64_t`.

**Форма вызова [`pcg_unique_64_xsl_rr_rr_64_random_r`](../random.lm2#L955):**

```lm2
random\pcg_c\pcg_unique_64_xsl_rr_rr_64_random_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:2288](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2288)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e2a529dfc44bc698"></a>
## `pcg_unique_8_advance_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_8_ab2afbf123` | — |
| `delta` | `c.uint8_t` | — |

```c
inline void pcg_unique_8_advance_r ( struct pcg_state_8 * rng , uint8_t delta )
```

**Native result:** `void`.

**Форма вызова [`pcg_unique_8_advance_r`](../random.lm2#L2058):**

```lm2
random\pcg_c\pcg_unique_8_advance_r(input_rng input_delta)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:438](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L438)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_64d9de1ae5a3d874"></a>
## `pcg_unique_8_srandom_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_8_ab2afbf123` | — |
| `initstate` | `c.uint8_t` | — |

```c
inline void pcg_unique_8_srandom_r ( struct pcg_state_8 * rng , uint8_t initstate )
```

**Native result:** `void`.

**Форма вызова [`pcg_unique_8_srandom_r`](../random.lm2#L2082):**

```lm2
random\pcg_c\pcg_unique_8_srandom_r(input_rng input_initstate)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:683](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L683)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_582a1125e29160ce"></a>
## `pcg_unique_8_step_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `c.lmx_numeric_extra_pcg_c_struct_pcg_state_8_ab2afbf123` | — |

```c
inline void pcg_unique_8_step_r ( struct pcg_state_8 * rng )
```

**Native result:** `void`.

**Форма вызова [`pcg_unique_8_step_r`](../random.lm2#L1005):**

```lm2
random\pcg_c\pcg_unique_8_step_r(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcg_variants.h:432](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L432)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
