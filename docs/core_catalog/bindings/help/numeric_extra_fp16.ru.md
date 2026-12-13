# numeric_extra:fp16 — справка по методам

Закреплённая версия исходников: `snapshot 782eea126dc5`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `lmx_fp16_ieee_to_float`

В файле число записано в 16-битном формате IEEE binary16. Прочитаем битовую комбинацию `0x3E00` и преобразуем в `float`.

```lm2
DecodeHalf:
    return: float
    run:
        uint16_t: bits := 0x3E00
        return: number\float\fp16\lmx_fp16_ieee_to_float(bits)
```

Получим 1,5. Вход хранит двоичную запись числа, поэтому обычное преобразование целого в вещественное дало бы другой результат.

[`lmx_fp16_ieee_to_float`](#method-capi_e39a35e284e54833)

## Практические примеры

- [Хранение отсчёта в половинной точности](#scenario-more_science_half_precision_storage)

## Примеры вызовов

[`fp16_ieee_to_fp32_value`](#worked-capi_489e42148ed8b5b6)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_787b339a01eaeb12"></a>
## `fp16_alt_from_fp32_value`

Преобразуйте битовое число с плавающей запятой 32 в format single precision IEEE в битовое число с плавающей запятой 16 в альтернативном format половинной точности ARM в битовом представлении.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `float` | 32-битное число с плавающей точкой для кодирования в альтернативном полупрецизионном формате ARM. † |

**Тип результата LMX:** `uint16_t`.

```c
static inline uint16_t fp16_alt_from_fp32_value ( float f )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`fp16_alt_from_fp32_value`](../number.lm2#L13039):**

```lm2
number\float\fp16\fp16_alt_from_fp32_value(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. Реализация основана на операциях с плавающей запятой, подобных IEEE (без предположений о режиме округления и без операций с денормализованными числами), и битовых преобразованиях между integer переменными и переменными с плавающей запятой.

</details>

**Реализация в заголовке:** [fp16.h:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-494) · [Адаптер LMX: number.lm2:13032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13032)

Источник: [fp16.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-487) · [Адаптер LMX: number.lm2:13032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13032) · [fp16.h:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-494) · [Адаптер LMX: number.lm2:13032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13032)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число половинной точности](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D0%BF%D0%BE%D0%BB%D0%BE%D0%B2%D0%B8%D0%BD%D0%BD%D0%BE%D0%B9_%D1%82%D0%BE%D1%87%D0%BD%D0%BE%D1%81%D1%82%D0%B8) · [Исходник C: fp16.h:494 (fp16: fp16_alt_from_fp32_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-494) · [Адаптер LMX: number.lm2:13032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13032)


<a id="method-capi_e9c66d559c0d3541"></a>
## `fp16_alt_to_fp32_bits`

Преобразование битового числа с плавающей запятой 16 в альтернативном format половинной точности ARM в битовом представлении в битное число с плавающей запятой 32 в format single precision IEEE в битовом представлении.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `uint16_t` | 16-битное представление в альтернативном полупрецизионном формате ARM для декодирования в binary32. † |

**Тип результата LMX:** `uint32_t`.

```c
static inline uint32_t fp16_alt_to_fp32_bits ( uint16_t h )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`fp16_alt_to_fp32_bits`](../number.lm2#L13105):**

```lm2
number\float\fp16\fp16_alt_to_fp32_bits(input_h)
```

<details>
<summary>Подробности из документации библиотеки</summary>

примечание: реализация не использует никаких операций с плавающей запятой.

</details>

**Реализация в заголовке:** [fp16.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-319) · [Адаптер LMX: number.lm2:13098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13098)

Источник: [fp16.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-313) · [Адаптер LMX: number.lm2:13098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13098) · [fp16.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-319) · [Адаптер LMX: number.lm2:13098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13098)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число половинной точности](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D0%BF%D0%BE%D0%BB%D0%BE%D0%B2%D0%B8%D0%BD%D0%BD%D0%BE%D0%B9_%D1%82%D0%BE%D1%87%D0%BD%D0%BE%D1%81%D1%82%D0%B8) · [Исходник C: fp16.h:319 (fp16: fp16_alt_to_fp32_bits)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-319) · [Адаптер LMX: number.lm2:13098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13098)


<a id="method-capi_d4fe9dfd00889900"></a>
## `fp16_alt_to_fp32_value`

Преобразуйте битовое число с плавающей запятой 16 в альтернативном format половинной точности ARM в битовом представлении в битовое число с плавающей запятой 32 в format single precision IEEE.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `uint16_t` | 16-битное представление в альтернативном полупрецизионном формате ARM для декодирования в binary32. † |

**Тип результата LMX:** `float`.

```c
static inline float fp16_alt_to_fp32_value ( uint16_t h )
```

**Нативный результат:** `float`.

**Форма вызова [`fp16_alt_to_fp32_value`](../number.lm2#L13087):**

```lm2
number\float\fp16\fp16_alt_to_fp32_value(input_h)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. Реализация основана на операциях с плавающей запятой, подобных IEEE (без предположений о режиме округления и без операций с денормализованными числами), и битовых преобразованиях между integer переменными и переменными с плавающей запятой.

</details>

**Реализация в заголовке:** [fp16.h:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-392) · [Адаптер LMX: number.lm2:13080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13080)

Источник: [fp16.h:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-385) · [Адаптер LMX: number.lm2:13080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13080) · [fp16.h:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-392) · [Адаптер LMX: number.lm2:13080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13080)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число половинной точности](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D0%BF%D0%BE%D0%BB%D0%BE%D0%B2%D0%B8%D0%BD%D0%BD%D0%BE%D0%B9_%D1%82%D0%BE%D1%87%D0%BD%D0%BE%D1%81%D1%82%D0%B8) · [Исходник C: fp16.h:392 (fp16: fp16_alt_to_fp32_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-392) · [Адаптер LMX: number.lm2:13080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13080)


<a id="method-capi_e913ebfed223b8ee"></a>
## `fp16_ieee_from_fp32_value`

Преобразование битового числа с плавающей запятой 32 в format single precision IEEE в битовое число с плавающей запятой 16 в format половинной точности IEEE в битовом представлении.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `float` | 32-битное число с плавающей точкой для кодирования в IEEE binary16. † |

**Тип результата LMX:** `uint16_t`.

```c
static inline uint16_t fp16_ieee_from_fp32_value ( float f )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`fp16_ieee_from_fp32_value`](../number.lm2#L13046):**

```lm2
number\float\fp16\fp16_ieee_from_fp32_value(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. Реализация основана на операциях с плавающей запятой, подобных IEEE (без предположений о режиме округления и без операций с денормализованными числами), и битовых преобразованиях между integer переменными и переменными с плавающей запятой.

</details>

**Реализация в заголовке:** [fp16.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-256) · [Адаптер LMX: number.lm2:13032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13032)

Источник: [fp16.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-249) · [Адаптер LMX: number.lm2:13032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13032) · [fp16.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-256) · [Адаптер LMX: number.lm2:13032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13032)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число половинной точности](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D0%BF%D0%BE%D0%BB%D0%BE%D0%B2%D0%B8%D0%BD%D0%BD%D0%BE%D0%B9_%D1%82%D0%BE%D1%87%D0%BD%D0%BE%D1%81%D1%82%D0%B8) · [Исходник C: fp16.h:256 (fp16: fp16_ieee_from_fp32_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-256) · [Адаптер LMX: number.lm2:13032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13032)

<a id="scenario-more_science_half_precision_storage"></a>
**Хранение отсчёта в половинной точности**

Упакуем отсчёт 1.5 в 16-битный формат IEEE 754 binary16 и восстановим его в float. Это значение представимо точно в обоих форматах.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/number.lm2"

HalfPrecisionStorage:
    return: int
    run:
        uint16_t: stored := number\float\fp16_ieee_from_fp32_value(1.5)
        float: restored := number\float\fp16_ieee_to_fp32_value(stored)
        Standard\assert(stored = 0x3E00)
        Standard\assert(restored = 1.5)
        Standard\puts("binary16 = 0x3E00; restored = 1.5")
        return: 0
```

Код binary16 равен 0x3E00, восстановленный отсчёт — 1.5. Проверки показывают и представление в памяти, и отсутствие потери для выбранного входа.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_half_precision_storage.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_half_precision_storage.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_28c5f578890d1dbf"></a>
## `fp16_ieee_to_fp32_bits`

Преобразуйте битовое число с плавающей запятой 16 в format половинной точности IEEE в битовом представлении в битовое число с плавающей запятой 32 в format single precision IEEE в битовом представлении.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `uint16_t` | 16-битное представление в IEEE binary16 для декодирования в binary32. † |

**Тип результата LMX:** `uint32_t`.

```c
static inline uint32_t fp16_ieee_to_fp32_bits ( uint16_t h )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`fp16_ieee_to_fp32_bits`](../number.lm2#L13112):**

```lm2
number\float\fp16\fp16_ieee_to_fp32_bits(input_h)
```

<details>
<summary>Подробности из документации библиотеки</summary>

примечание: реализация не использует никаких операций с плавающей запятой.

</details>

**Реализация в заголовке:** [fp16.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-33) · [Адаптер LMX: number.lm2:13098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13098)

Источник: [fp16.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-27) · [Адаптер LMX: number.lm2:13098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13098) · [fp16.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-33) · [Адаптер LMX: number.lm2:13098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13098)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число половинной точности](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D0%BF%D0%BE%D0%BB%D0%BE%D0%B2%D0%B8%D0%BD%D0%BD%D0%BE%D0%B9_%D1%82%D0%BE%D1%87%D0%BD%D0%BE%D1%81%D1%82%D0%B8) · [Исходник C: fp16.h:33 (fp16: fp16_ieee_to_fp32_bits)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-33) · [Адаптер LMX: number.lm2:13098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13098)


<a id="method-capi_489e42148ed8b5b6"></a>
## `fp16_ieee_to_fp32_value`

Преобразуйте битовое число с плавающей запятой 16 в format половинной точности IEEE в битовом представлении в число с плавающей запятой 32 в format single precision IEEE.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `uint16_t` | 16-битное представление в IEEE binary16 для декодирования в binary32. † |

**Тип результата LMX:** `float`.

```c
static inline float fp16_ieee_to_fp32_value ( uint16_t h )
```

**Нативный результат:** `float`.

**Форма вызова [`fp16_ieee_to_fp32_value`](../number.lm2#L13094):**

```lm2
number\float\fp16\fp16_ieee_to_fp32_value(input_h)
```

<a id="worked-capi_489e42148ed8b5b6"></a>
**Пример на LMX · `fp16_ieee_to_fp32_value`**

Значение пикселя хранится в 16-битном формате IEEE 754. Прочитаем его как обычное число float.

```lm2
uint16_t: bits := 0x3800
float: intensity := number\float\fp16\fp16_ieee_to_fp32_value(bits)
```

Код 0x3800 обозначает 0,5. Это половина единичной интенсивности.

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. Реализация основана на операциях с плавающей запятой, подобных IEEE (без предположений о режиме округления и без операций с денормализованными числами), и битовых преобразованиях между integer переменными и переменными с плавающей запятой.

</details>

**Реализация в заголовке:** [fp16.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-115) · [Адаптер LMX: number.lm2:13080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13080)

Источник: [fp16.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-108) · [Адаптер LMX: number.lm2:13080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13080) · [fp16.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-115) · [Адаптер LMX: number.lm2:13080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13080)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число половинной точности](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D0%BF%D0%BE%D0%BB%D0%BE%D0%B2%D0%B8%D0%BD%D0%BD%D0%BE%D0%B9_%D1%82%D0%BE%D1%87%D0%BD%D0%BE%D1%81%D1%82%D0%B8) · [Исходник C: fp16.h:115 (fp16: fp16_ieee_to_fp32_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-115) · [Адаптер LMX: number.lm2:13080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13080)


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

**Форма вызова [`lmx_fp16_alt_from_float`](../number.lm2#L13055):**

```lm2
number\float\fp16\lmx_fp16_alt_from_float(input_value)
```

**Реализация C:** [lmx_fp16.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Fsrc%2Flmx_fp16.c&lang=ru#line-6)

Источник: [lmx_fp16.h:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Finclude%2Flmx_fp16.h&lang=ru#line-8) · [Адаптер LMX: number.lm2:13050](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13050)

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

**Форма вызова [`lmx_fp16_alt_to_float`](../number.lm2#L13070):**

```lm2
number\float\fp16\lmx_fp16_alt_to_float(input_encoded)
```

**Реализация C:** [lmx_fp16.c:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Fsrc%2Flmx_fp16.c&lang=ru#line-5)

Источник: [lmx_fp16.h:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Finclude%2Flmx_fp16.h&lang=ru#line-7) · [Адаптер LMX: number.lm2:13065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13065)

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

**Форма вызова [`lmx_fp16_ieee_from_float`](../number.lm2#L13060):**

```lm2
number\float\fp16\lmx_fp16_ieee_from_float(input_value)
```

**Реализация C:** [lmx_fp16.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Fsrc%2Flmx_fp16.c&lang=ru#line-4)

Источник: [lmx_fp16.h:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Finclude%2Flmx_fp16.h&lang=ru#line-6) · [Адаптер LMX: number.lm2:13050](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13050)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число половинной точности](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D0%BF%D0%BE%D0%BB%D0%BE%D0%B2%D0%B8%D0%BD%D0%BD%D0%BE%D0%B9_%D1%82%D0%BE%D1%87%D0%BD%D0%BE%D1%81%D1%82%D0%B8) · [Репозиторий: fp16](https://github.com/Maratyszcza/FP16)


<a id="method-capi_e39a35e284e54833"></a>
## `lmx_fp16_ieee_to_float`

Явные скалярные записи C только для заголовка FP16; родная половина ABI не нужна.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoded` | `uint16_t` | 16-битное представление в IEEE binary16 для декодирования в binary32. † |

**Тип результата LMX:** `float`.

```c
float lmx_fp16_ieee_to_float ( uint16_t encoded )
```

**Нативный результат:** `float`.

**Форма вызова [`lmx_fp16_ieee_to_float`](../number.lm2#L13076):**

```lm2
number\float\fp16\lmx_fp16_ieee_to_float(input_encoded)
```

**Реализация C:** [lmx_fp16.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Fsrc%2Flmx_fp16.c&lang=ru#line-3)

Источник: [lmx_fp16.h:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Finclude%2Flmx_fp16.h&lang=ru#line-4) · [Адаптер LMX: number.lm2:13065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13065) · [lmx_fp16.h:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Finclude%2Flmx_fp16.h&lang=ru#line-5) · [Адаптер LMX: number.lm2:13065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13065)

**По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Число половинной точности](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D0%BF%D0%BE%D0%BB%D0%BE%D0%B2%D0%B8%D0%BD%D0%BD%D0%BE%D0%B9_%D1%82%D0%BE%D1%87%D0%BD%D0%BE%D1%81%D1%82%D0%B8) · [Репозиторий: fp16](https://github.com/Maratyszcza/FP16)
