# numeric_extra:fp16 — справка по методам

Закреплённая версия исходников: `snapshot 782eea126dc5`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_787b339a01eaeb12"></a>
## `fp16_alt_from_fp32_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `float` | 32-битное число с плавающей точкой для кодирования в альтернативном полупрецизионном формате ARM. † |

**Тип результата LMX:** `uint16_t`.

```c
static inline uint16_t fp16_alt_from_fp32_value ( float f )
```

Преобразуйте битовое число с плавающей запятой 32 в format single precision IEEE в битовое число с плавающей запятой 16 в альтернативном format половинной точности ARM в битовом представлении.

**Нативный результат:** `uint16_t`.

Примечание. Реализация основана на операциях с плавающей запятой, подобных IEEE (без предположений о режиме округления и без операций с денормализованными числами), и битовых преобразованиях между integer переменными и переменными с плавающей запятой.

**Форма вызова [`fp16_alt_from_fp32_value`](../number.lm2#L12780):**

```lm2
number\float\fp16\fp16_alt_from_fp32_value(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [fp16.h:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-494)

Источник: [fp16.h:487](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L487) · [fp16.h:494](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L494)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число половинной точности](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D0%BF%D0%BE%D0%BB%D0%BE%D0%B2%D0%B8%D0%BD%D0%BD%D0%BE%D0%B9_%D1%82%D0%BE%D1%87%D0%BD%D0%BE%D1%81%D1%82%D0%B8) · [Репозиторий: fp16: fp16_alt_from_fp32_value](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L494)


<a id="method-capi_e9c66d559c0d3541"></a>
## `fp16_alt_to_fp32_bits`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `uint16_t` | 16-битное представление в альтернативном полупрецизионном формате ARM для декодирования в binary32. † |

**Тип результата LMX:** `uint32_t`.

```c
static inline uint32_t fp16_alt_to_fp32_bits ( uint16_t h )
```

Преобразование битового числа с плавающей запятой 16 в альтернативном format половинной точности ARM в битовом представлении в битное число с плавающей запятой 32 в format single precision IEEE в битовом представлении.

**Нативный результат:** `uint32_t`.

примечание: реализация не использует никаких операций с плавающей запятой.

**Форма вызова [`fp16_alt_to_fp32_bits`](../number.lm2#L12846):**

```lm2
number\float\fp16\fp16_alt_to_fp32_bits(input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [fp16.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-319)

Источник: [fp16.h:313](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L313) · [fp16.h:319](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L319)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число половинной точности](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D0%BF%D0%BE%D0%BB%D0%BE%D0%B2%D0%B8%D0%BD%D0%BD%D0%BE%D0%B9_%D1%82%D0%BE%D1%87%D0%BD%D0%BE%D1%81%D1%82%D0%B8) · [Репозиторий: fp16: fp16_alt_to_fp32_bits](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L319)


<a id="method-capi_d4fe9dfd00889900"></a>
## `fp16_alt_to_fp32_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `uint16_t` | 16-битное представление в альтернативном полупрецизионном формате ARM для декодирования в binary32. † |

**Тип результата LMX:** `float`.

```c
static inline float fp16_alt_to_fp32_value ( uint16_t h )
```

Преобразуйте битовое число с плавающей запятой 16 в альтернативном format половинной точности ARM в битовом представлении в битовое число с плавающей запятой 32 в format single precision IEEE.

**Нативный результат:** `float`.

Примечание. Реализация основана на операциях с плавающей запятой, подобных IEEE (без предположений о режиме округления и без операций с денормализованными числами), и битовых преобразованиях между integer переменными и переменными с плавающей запятой.

**Форма вызова [`fp16_alt_to_fp32_value`](../number.lm2#L12828):**

```lm2
number\float\fp16\fp16_alt_to_fp32_value(input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [fp16.h:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-392)

Источник: [fp16.h:385](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L385) · [fp16.h:392](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L392)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число половинной точности](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D0%BF%D0%BE%D0%BB%D0%BE%D0%B2%D0%B8%D0%BD%D0%BD%D0%BE%D0%B9_%D1%82%D0%BE%D1%87%D0%BD%D0%BE%D1%81%D1%82%D0%B8) · [Репозиторий: fp16: fp16_alt_to_fp32_value](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L392)


<a id="method-capi_e913ebfed223b8ee"></a>
## `fp16_ieee_from_fp32_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `float` | 32-битное число с плавающей точкой для кодирования в IEEE binary16. † |

**Тип результата LMX:** `uint16_t`.

```c
static inline uint16_t fp16_ieee_from_fp32_value ( float f )
```

Преобразование битового числа с плавающей запятой 32 в format single precision IEEE в битовое число с плавающей запятой 16 в format половинной точности IEEE в битовом представлении.

**Нативный результат:** `uint16_t`.

Примечание. Реализация основана на операциях с плавающей запятой, подобных IEEE (без предположений о режиме округления и без операций с денормализованными числами), и битовых преобразованиях между integer переменными и переменными с плавающей запятой.

**Форма вызова [`fp16_ieee_from_fp32_value`](../number.lm2#L12787):**

```lm2
number\float\fp16\fp16_ieee_from_fp32_value(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [fp16.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-256)

Источник: [fp16.h:249](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L249) · [fp16.h:256](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L256)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число половинной точности](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D0%BF%D0%BE%D0%BB%D0%BE%D0%B2%D0%B8%D0%BD%D0%BD%D0%BE%D0%B9_%D1%82%D0%BE%D1%87%D0%BD%D0%BE%D1%81%D1%82%D0%B8) · [Репозиторий: fp16: fp16_ieee_from_fp32_value](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L256)


<a id="method-capi_28c5f578890d1dbf"></a>
## `fp16_ieee_to_fp32_bits`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `uint16_t` | 16-битное представление в IEEE binary16 для декодирования в binary32. † |

**Тип результата LMX:** `uint32_t`.

```c
static inline uint32_t fp16_ieee_to_fp32_bits ( uint16_t h )
```

Преобразуйте битовое число с плавающей запятой 16 в format половинной точности IEEE в битовом представлении в битовое число с плавающей запятой 32 в format single precision IEEE в битовом представлении.

**Нативный результат:** `uint32_t`.

примечание: реализация не использует никаких операций с плавающей запятой.

**Форма вызова [`fp16_ieee_to_fp32_bits`](../number.lm2#L12853):**

```lm2
number\float\fp16\fp16_ieee_to_fp32_bits(input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [fp16.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-33)

Источник: [fp16.h:27](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L27) · [fp16.h:33](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L33)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число половинной точности](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D0%BF%D0%BE%D0%BB%D0%BE%D0%B2%D0%B8%D0%BD%D0%BD%D0%BE%D0%B9_%D1%82%D0%BE%D1%87%D0%BD%D0%BE%D1%81%D1%82%D0%B8) · [Репозиторий: fp16: fp16_ieee_to_fp32_bits](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L33)


<a id="method-capi_489e42148ed8b5b6"></a>
## `fp16_ieee_to_fp32_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `uint16_t` | 16-битное представление в IEEE binary16 для декодирования в binary32. † |

**Тип результата LMX:** `float`.

```c
static inline float fp16_ieee_to_fp32_value ( uint16_t h )
```

Преобразуйте битовое число с плавающей запятой 16 в format половинной точности IEEE в битовом представлении в число с плавающей запятой 32 в format single precision IEEE.

**Нативный результат:** `float`.

Примечание. Реализация основана на операциях с плавающей запятой, подобных IEEE (без предположений о режиме округления и без операций с денормализованными числами), и битовых преобразованиях между integer переменными и переменными с плавающей запятой.

**Форма вызова [`fp16_ieee_to_fp32_value`](../number.lm2#L12835):**

```lm2
number\float\fp16\fp16_ieee_to_fp32_value(input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [fp16.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-115)

Источник: [fp16.h:108](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L108) · [fp16.h:115](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L115)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число половинной точности](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D0%BF%D0%BE%D0%BB%D0%BE%D0%B2%D0%B8%D0%BD%D0%BD%D0%BE%D0%B9_%D1%82%D0%BE%D1%87%D0%BD%D0%BE%D1%81%D1%82%D0%B8) · [Репозиторий: fp16: fp16_ieee_to_fp32_value](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L115)


<a id="method-capi_116ba00baa7b24a7"></a>
## `lmx_fp16_alt_from_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `float` | 32-битное число с плавающей точкой для кодирования в альтернативном полупрецизионном формате ARM. † |

**Тип результата LMX:** `uint16_t`.

```c
uint16_t lmx_fp16_alt_from_float ( float value )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`lmx_fp16_alt_from_float`](../number.lm2#L12796):**

```lm2
number\float\fp16\lmx_fp16_alt_from_float(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lmx_fp16.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Fsrc%2Flmx_fp16.c&lang=ru#line-6)

Источник: [lmx_fp16.h:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/numeric_extra/include/lmx_fp16.h#L8)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число половинной точности](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D0%BF%D0%BE%D0%BB%D0%BE%D0%B2%D0%B8%D0%BD%D0%BD%D0%BE%D0%B9_%D1%82%D0%BE%D1%87%D0%BD%D0%BE%D1%81%D1%82%D0%B8) · [Репозиторий: fp16](https://github.com/Maratyszcza/FP16)


<a id="method-capi_21e753e6992e30af"></a>
## `lmx_fp16_alt_to_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoded` | `uint16_t` | 16-битное представление в альтернативном полупрецизионном формате ARM для декодирования в binary32. † |

**Тип результата LMX:** `float`.

```c
float lmx_fp16_alt_to_float ( uint16_t encoded )
```

**Нативный результат:** `float`.

**Форма вызова [`lmx_fp16_alt_to_float`](../number.lm2#L12811):**

```lm2
number\float\fp16\lmx_fp16_alt_to_float(input_encoded)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lmx_fp16.c:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Fsrc%2Flmx_fp16.c&lang=ru#line-5)

Источник: [lmx_fp16.h:7](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/numeric_extra/include/lmx_fp16.h#L7)

**По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Число половинной точности](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D0%BF%D0%BE%D0%BB%D0%BE%D0%B2%D0%B8%D0%BD%D0%BD%D0%BE%D0%B9_%D1%82%D0%BE%D1%87%D0%BD%D0%BE%D1%81%D1%82%D0%B8) · [Репозиторий: fp16](https://github.com/Maratyszcza/FP16)


<a id="method-capi_13a34a69631f0371"></a>
## `lmx_fp16_ieee_from_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `float` | 32-битное число с плавающей точкой для кодирования в IEEE binary16. † |

**Тип результата LMX:** `uint16_t`.

```c
uint16_t lmx_fp16_ieee_from_float ( float value )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`lmx_fp16_ieee_from_float`](../number.lm2#L12801):**

```lm2
number\float\fp16\lmx_fp16_ieee_from_float(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lmx_fp16.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Fsrc%2Flmx_fp16.c&lang=ru#line-4)

Источник: [lmx_fp16.h:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/numeric_extra/include/lmx_fp16.h#L6)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число половинной точности](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D0%BF%D0%BE%D0%BB%D0%BE%D0%B2%D0%B8%D0%BD%D0%BD%D0%BE%D0%B9_%D1%82%D0%BE%D1%87%D0%BD%D0%BE%D1%81%D1%82%D0%B8) · [Репозиторий: fp16](https://github.com/Maratyszcza/FP16)


<a id="method-capi_e39a35e284e54833"></a>
## `lmx_fp16_ieee_to_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoded` | `uint16_t` | 16-битное представление в IEEE binary16 для декодирования в binary32. † |

**Тип результата LMX:** `float`.

```c
float lmx_fp16_ieee_to_float ( uint16_t encoded )
```

Явные скалярные записи C только для заголовка FP16; родная половина ABI не нужна.

**Нативный результат:** `float`.

**Форма вызова [`lmx_fp16_ieee_to_float`](../number.lm2#L12817):**

```lm2
number\float\fp16\lmx_fp16_ieee_to_float(input_encoded)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lmx_fp16.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Fsrc%2Flmx_fp16.c&lang=ru#line-3)

Источник: [lmx_fp16.h:4](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/numeric_extra/include/lmx_fp16.h#L4) · [lmx_fp16.h:5](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/numeric_extra/include/lmx_fp16.h#L5)

**По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Число половинной точности](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D0%BF%D0%BE%D0%BB%D0%BE%D0%B2%D0%B8%D0%BD%D0%BD%D0%BE%D0%B9_%D1%82%D0%BE%D1%87%D0%BD%D0%BE%D1%81%D1%82%D0%B8) · [Репозиторий: fp16](https://github.com/Maratyszcza/FP16)
