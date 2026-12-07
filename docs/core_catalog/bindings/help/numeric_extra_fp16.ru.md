# numeric_extra:fp16 — справка по методам

Закреплённая версия исходников: `snapshot 782eea126dc5`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_787b339a01eaeb12"></a>
## `fp16_alt_from_fp32_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `float` | Параметр исходного C-объявления. |

```c
static inline uint16_t fp16_alt_from_fp32_value ( float f )
```

Преобразуйте битовое число с плавающей запятой 32 в format single precision IEEE в битовое число с плавающей запятой 16 в альтернативном format половинной точности ARM в битовом представлении.

**Native result:** `uint16_t`.

Примечание. Реализация основана на операциях с плавающей запятой, подобных IEEE (без предположений о режиме округления и без операций с денормализованными числами), и битовых преобразованиях между integer переменными и переменными с плавающей запятой.

**Форма вызова:**

```lm2
number\float\fp16\fp16_alt_from_fp32_value(f := input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fp16.h:487](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L487) · [fp16.h:494](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L494)


<a id="method-capi_e9c66d559c0d3541"></a>
## `fp16_alt_to_fp32_bits`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h` | `uint16_t` | Параметр исходного C-объявления. |

```c
static inline uint32_t fp16_alt_to_fp32_bits ( uint16_t h )
```

Преобразование битового числа с плавающей запятой 16 в альтернативном format половинной точности ARM в битовом представлении в битное число с плавающей запятой 32 в format single precision IEEE в битовом представлении.

**Native result:** `uint32_t`.

примечание: реализация не использует никаких операций с плавающей запятой.

**Форма вызова:**

```lm2
number\float\fp16\fp16_alt_to_fp32_bits(h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fp16.h:313](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L313) · [fp16.h:319](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L319)


<a id="method-capi_d4fe9dfd00889900"></a>
## `fp16_alt_to_fp32_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h` | `uint16_t` | Параметр исходного C-объявления. |

```c
static inline float fp16_alt_to_fp32_value ( uint16_t h )
```

Преобразуйте битовое число с плавающей запятой 16 в альтернативном format половинной точности ARM в битовом представлении в битовое число с плавающей запятой 32 в format single precision IEEE.

**Native result:** `float`.

Примечание. Реализация основана на операциях с плавающей запятой, подобных IEEE (без предположений о режиме округления и без операций с денормализованными числами), и битовых преобразованиях между integer переменными и переменными с плавающей запятой.

**Форма вызова:**

```lm2
number\float\fp16\fp16_alt_to_fp32_value(h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fp16.h:385](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L385) · [fp16.h:392](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L392)


<a id="method-capi_e913ebfed223b8ee"></a>
## `fp16_ieee_from_fp32_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `float` | Параметр исходного C-объявления. |

```c
static inline uint16_t fp16_ieee_from_fp32_value ( float f )
```

Преобразование битового числа с плавающей запятой 32 в format single precision IEEE в битовое число с плавающей запятой 16 в format половинной точности IEEE в битовом представлении.

**Native result:** `uint16_t`.

Примечание. Реализация основана на операциях с плавающей запятой, подобных IEEE (без предположений о режиме округления и без операций с денормализованными числами), и битовых преобразованиях между integer переменными и переменными с плавающей запятой.

**Форма вызова:**

```lm2
number\float\fp16\fp16_ieee_from_fp32_value(f := input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fp16.h:249](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L249) · [fp16.h:256](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L256)


<a id="method-capi_28c5f578890d1dbf"></a>
## `fp16_ieee_to_fp32_bits`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h` | `uint16_t` | Параметр исходного C-объявления. |

```c
static inline uint32_t fp16_ieee_to_fp32_bits ( uint16_t h )
```

Преобразуйте битовое число с плавающей запятой 16 в format половинной точности IEEE в битовом представлении в битовое число с плавающей запятой 32 в format single precision IEEE в битовом представлении.

**Native result:** `uint32_t`.

примечание: реализация не использует никаких операций с плавающей запятой.

**Форма вызова:**

```lm2
number\float\fp16\fp16_ieee_to_fp32_bits(h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fp16.h:27](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L27) · [fp16.h:33](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L33)


<a id="method-capi_489e42148ed8b5b6"></a>
## `fp16_ieee_to_fp32_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h` | `uint16_t` | Параметр исходного C-объявления. |

```c
static inline float fp16_ieee_to_fp32_value ( uint16_t h )
```

Преобразуйте битовое число с плавающей запятой 16 в format половинной точности IEEE в битовом представлении в число с плавающей запятой 32 в format single precision IEEE.

**Native result:** `float`.

Примечание. Реализация основана на операциях с плавающей запятой, подобных IEEE (без предположений о режиме округления и без операций с денормализованными числами), и битовых преобразованиях между integer переменными и переменными с плавающей запятой.

**Форма вызова:**

```lm2
number\float\fp16\fp16_ieee_to_fp32_value(h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fp16.h:108](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L108) · [fp16.h:115](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L115)


<a id="method-capi_116ba00baa7b24a7"></a>
## `lmx_fp16_alt_from_float`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `value` | `float` | Параметр исходного C-объявления. |

```c
uint16_t lmx_fp16_alt_from_float ( float value )
```

**Native result:** `uint16_t`.

**Форма вызова:**

```lm2
number\float\fp16\lmx_fp16_alt_from_float(value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_fp16.h:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/numeric_extra/include/lmx_fp16.h#L8)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_21e753e6992e30af"></a>
## `lmx_fp16_alt_to_float`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `encoded` | `uint16_t` | Параметр исходного C-объявления. |

```c
float lmx_fp16_alt_to_float ( uint16_t encoded )
```

**Native result:** `float`.

**Форма вызова:**

```lm2
number\float\fp16\lmx_fp16_alt_to_float(encoded := input_encoded)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_fp16.h:7](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/numeric_extra/include/lmx_fp16.h#L7)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_13a34a69631f0371"></a>
## `lmx_fp16_ieee_from_float`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `value` | `float` | Параметр исходного C-объявления. |

```c
uint16_t lmx_fp16_ieee_from_float ( float value )
```

**Native result:** `uint16_t`.

**Форма вызова:**

```lm2
number\float\fp16\lmx_fp16_ieee_from_float(value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_fp16.h:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/numeric_extra/include/lmx_fp16.h#L6)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e39a35e284e54833"></a>
## `lmx_fp16_ieee_to_float`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `encoded` | `uint16_t` | Параметр исходного C-объявления. |

```c
float lmx_fp16_ieee_to_float ( uint16_t encoded )
```

Явные скалярные записи C только для заголовка FP16; родная половина ABI не нужна.

**Native result:** `float`.

**Форма вызова:**

```lm2
number\float\fp16\lmx_fp16_ieee_to_float(encoded := input_encoded)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_fp16.h:4](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/numeric_extra/include/lmx_fp16.h#L4) · [lmx_fp16.h:5](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/numeric_extra/include/lmx_fp16.h#L5)
