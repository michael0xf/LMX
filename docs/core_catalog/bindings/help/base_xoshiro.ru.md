# base:xoshiro — справка по методам

Закреплённая версия исходников: `author source snapshot 2026-11-25`. Лицензия: LicenseRef-Public-Domain-and-Permissive.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_f2f92e1e72142ad3"></a>
## `c99_gsl_rng_uniform`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rng` | `lmx_rng *` | Параметр исходного C-объявления. |

```c
static inline double c99_gsl_rng_uniform ( lmx_rng * rng )
```

Включено по умолчанию в полной математической цели. При этом используются текущие разрешающие реализации, выбранные вместо GPL Cubature.

**Native result:** `double`.

**Форма вызова:**

```lm2
random\xoshiro\c99_gsl_rng_uniform(rng := input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [c99_gsl.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_gsl.h#L27) · [c99_gsl.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_gsl.h#L34)


<a id="method-capi_f2777f54811d33f3"></a>
## `lmx_rng_jump`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rng` | `lmx_rng *` | Параметр исходного C-объявления. |

```c
void lmx_rng_jump ( lmx_rng * rng )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
random\xoshiro\lmx_rng_jump(rng := input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_rng.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L12)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_00e5ef6fcc01711f"></a>
## `lmx_rng_jump_ce`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rng` | `lmx_rng *` | Параметр исходного C-объявления. |
| `c` | `uint64_t` | Параметр исходного C-объявления. |
| `e` | `uint32_t` | Параметр исходного C-объявления. |

```c
void lmx_rng_jump_ce ( lmx_rng * rng , uint64_t c , uint32_t e )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
random\xoshiro\lmx_rng_jump_ce(rng := input_rng; c := input_c; e := input_e)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_rng.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L14)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6c3cf423212f5210"></a>
## `lmx_rng_jump_n`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rng` | `lmx_rng *` | Параметр исходного C-объявления. |
| `jump` | `const uint64_t [ 4 ]` | Параметр исходного C-объявления. |

```c
void lmx_rng_jump_n ( lmx_rng * rng , const uint64_t jump [ 4 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
random\xoshiro\lmx_rng_jump_n(rng := input_rng; jump := input_jump)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_rng.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L15)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ad1bf3aec6be9f2e"></a>
## `lmx_rng_long_jump`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rng` | `lmx_rng *` | Параметр исходного C-объявления. |

```c
void lmx_rng_long_jump ( lmx_rng * rng )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
random\xoshiro\lmx_rng_long_jump(rng := input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_rng.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L13)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7976a554554eb93e"></a>
## `lmx_rng_next`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rng` | `lmx_rng *` | Параметр исходного C-объявления. |

```c
uint64_t lmx_rng_next ( lmx_rng * rng )
```

**Native result:** `uint64_t`.

**Форма вызова:**

```lm2
random\xoshiro\lmx_rng_next(rng := input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_rng.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L11)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_57e95fda36331ea3"></a>
## `lmx_rng_seed`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rng` | `lmx_rng *` | Параметр исходного C-объявления. |
| `seed` | `uint64_t` | Параметр исходного C-объявления. |

```c
void lmx_rng_seed ( lmx_rng * rng , uint64_t seed )
```

Семена перед первым использованием; SplitMix64 расширяет любое начальное значение 64 до допустимого состояния.

**Native result:** `void`.

**Форма вызова:**

```lm2
random\xoshiro\lmx_rng_seed(rng := input_rng; seed := input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_rng.h:9](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L9) · [lmx_rng.h:10](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L10)


<a id="method-capi_134ad63c085e06c4"></a>
## `lmx_rng_uniform`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rng` | `lmx_rng *` | Параметр исходного C-объявления. |

```c
double lmx_rng_uniform ( lmx_rng * rng )
```

Равномерный двоичный double в [0, 1),  с использованием старших bit 53.

**Native result:** `double`.

**Форма вызова:**

```lm2
random\xoshiro\lmx_rng_uniform(rng := input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_rng.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L16) · [lmx_rng.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L17)
