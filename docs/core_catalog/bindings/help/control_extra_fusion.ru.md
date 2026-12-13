# control_extra:fusion — справка по методам

Закреплённая версия исходников: `snapshot a8d7224f36a0`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `FusionDegreesToRadians`

Полный оборот равен 360 градусам. Переведём половину оборота в радианы и разделим пополам ещё раз.

```lm2
QuarterTurn:
    return: float
    run:
        const: float: degrees := 180.0
        float: halfTurn := sensor\fusion\FusionDegreesToRadians(degrees)
        return: halfTurn / 2.0
```

Из 180 градусов получается π радиан. Четверть оборота равна примерно 1,571 радиана.

[`FusionDegreesToRadians`](#method-capi_dfee8ba25a523c7d)

## Практические примеры

- [Курс из кватерниона ориентации](#scenario-more_science_quaternion_heading)

## Примеры вызовов

[`FusionAhrsGetFlags`](#worked-capi_8e43735e0344f0a3) · [`FusionConventionToString`](#worked-capi_05764c99e17b0f39) · [`FusionVectorIsZero`](#worked-capi_dae2363464d74ddf)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_42ea576fdd179681"></a>
## `FusionAhrsGetEarthAcceleration`

Возвращает ускорение земли.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `const: @FusionAhrs` | structure AHRS. |

**Тип результата LMX:** `FusionVector`.

```c
FusionVector FusionAhrsGetEarthAcceleration ( const FusionAhrs * const ahrs )
```

**Результат:** Ускорение Земли в g.

**Форма вызова [`FusionAhrsGetEarthAcceleration`](../sensor.lm2#L201):**

```lm2
sensor\fusion\FusionAhrsGetEarthAcceleration(input_ahrs)
```

**Реализация C:** [FusionAhrs.c:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-511)

Источник: [FusionAhrs.c:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-506) · [FusionAhrs.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-127) · [Адаптер LMX: sensor.lm2:194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-194)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionAhrs.h:127 (fusion: FusionAhrsGetEarthAcceleration)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-127) · [Адаптер LMX: sensor.lm2:194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-194)


<a id="method-capi_8e43735e0344f0a3"></a>
## `FusionAhrsGetFlags`

Возвращает flag.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `const: @FusionAhrs` | structure AHRS. |

**Тип результата LMX:** `FusionAhrsFlags`.

```c
FusionAhrsFlags FusionAhrsGetFlags ( const FusionAhrs * const ahrs )
```

**Результат:** flag.

**Форма вызова [`FusionAhrsGetFlags`](../sensor.lm2#L168):**

```lm2
sensor\fusion\FusionAhrsGetFlags(input_ahrs)
```

<a id="worked-capi_8e43735e0344f0a3"></a>
**Пример на LMX · `FusionAhrsGetFlags`**

Соберём входные данные для `FusionAhrsGetFlags` в одном описании метода.

```lm2
ReadFusionAhrsGetFlags:
    const: @sensor\fusion\FusionAhrs: ahrs
    return: sensor\fusion\FusionAhrsFlags
    run:
        return: sensor\fusion\FusionAhrsGetFlags(ahrs)
```

При вызове `run` получим значение типа `FusionAhrsFlags`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [FusionAhrs.c:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-558)

Источник: [FusionAhrs.c:553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-553) · [FusionAhrs.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-131) · [Адаптер LMX: sensor.lm2:161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-161)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionAhrs.h:131 (fusion: FusionAhrsGetFlags)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-131) · [Адаптер LMX: sensor.lm2:161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-161)


<a id="method-capi_be1318cb7cc1a833"></a>
## `FusionAhrsGetGravity`

Возвращает направление силы тяжести.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `const: @FusionAhrs` | structure AHRS. |

**Тип результата LMX:** `FusionVector`.

```c
FusionVector FusionAhrsGetGravity ( const FusionAhrs * const ahrs )
```

**Результат:** Направление силы тяжести как единичный вектор.

**Форма вызова [`FusionAhrsGetGravity`](../sensor.lm2#L208):**

```lm2
sensor\fusion\FusionAhrsGetGravity(input_ahrs)
```

**Реализация C:** [FusionAhrs.c:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-493)

Источник: [FusionAhrs.c:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-488) · [FusionAhrs.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-123) · [Адаптер LMX: sensor.lm2:194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-194)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionAhrs.h:123 (fusion: FusionAhrsGetGravity)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-123) · [Адаптер LMX: sensor.lm2:194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-194)


<a id="method-capi_31623832b395a578"></a>
## `FusionAhrsGetInternalStates`

Возвращает внутренние состояния.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `const: @FusionAhrs` | structure AHRS. |

**Тип результата LMX:** `FusionAhrsInternalStates`.

```c
FusionAhrsInternalStates FusionAhrsGetInternalStates ( const FusionAhrs * const ahrs )
```

**Результат:** Внутренние состояния.

**Форма вызова [`FusionAhrsGetInternalStates`](../sensor.lm2#L179):**

```lm2
sensor\fusion\FusionAhrsGetInternalStates(input_ahrs)
```

**Реализация C:** [FusionAhrs.c:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-541)

Источник: [FusionAhrs.c:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-536) · [FusionAhrs.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-129) · [Адаптер LMX: sensor.lm2:172](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-172)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionAhrs.h:129 (fusion: FusionAhrsGetInternalStates)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-129) · [Адаптер LMX: sensor.lm2:172](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-172)


<a id="method-capi_3271a64aea65db7a"></a>
## `FusionAhrsGetLinearAcceleration`

Возвращает линейное ускорение.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `const: @FusionAhrs` | structure AHRS. |

**Тип результата LMX:** `FusionVector`.

```c
FusionVector FusionAhrsGetLinearAcceleration ( const FusionAhrs * const ahrs )
```

**Результат:** Линейное ускорение в g.

**Форма вызова [`FusionAhrsGetLinearAcceleration`](../sensor.lm2#L215):**

```lm2
sensor\fusion\FusionAhrsGetLinearAcceleration(input_ahrs)
```

**Реализация C:** [FusionAhrs.c:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-502)

Источник: [FusionAhrs.c:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-497) · [FusionAhrs.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-125) · [Адаптер LMX: sensor.lm2:194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-194)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionAhrs.h:125 (fusion: FusionAhrsGetLinearAcceleration)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-125) · [Адаптер LMX: sensor.lm2:194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-194)


<a id="method-capi_5e37f6e3b0ff843b"></a>
## `FusionAhrsGetQuaternion`

Возвращает кватернион.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `const: @FusionAhrs` | structure AHRS. |

**Тип результата LMX:** `FusionQuaternion`.

```c
FusionQuaternion FusionAhrsGetQuaternion ( const FusionAhrs * const ahrs )
```

**Результат:** Кватернион.

**Форма вызова [`FusionAhrsGetQuaternion`](../sensor.lm2#L190):**

```lm2
sensor\fusion\FusionAhrsGetQuaternion(input_ahrs)
```

**Реализация C:** [FusionAhrs.c:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-475)

Источник: [FusionAhrs.c:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-470) · [FusionAhrs.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-119) · [Адаптер LMX: sensor.lm2:183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-183)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionAhrs.h:119 (fusion: FusionAhrsGetQuaternion)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-119) · [Адаптер LMX: sensor.lm2:183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-183)


<a id="method-capi_c67c71481b79fcca"></a>
## `FusionAhrsInitialise`

Инициализирует structure AHRS.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `const: @FusionAhrs` | structure AHRS. |

```c
void FusionAhrsInitialise ( FusionAhrs * const ahrs )
```

**Нативный результат:** `void`.

**Форма вызова [`FusionAhrsInitialise`](../sensor.lm2#L53):**

```lm2
sensor\fusion\FusionAhrsInitialise(input_ahrs)
```

**Реализация C:** [FusionAhrs.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-69)

Источник: [FusionAhrs.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-65) · [FusionAhrs.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-103) · [Адаптер LMX: sensor.lm2:48](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-48)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionAhrs.h:103 (fusion: FusionAhrsInitialise)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-103) · [Адаптер LMX: sensor.lm2:48](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-48)


<a id="method-capi_7ff3f79cec07aebb"></a>
## `FusionAhrsRestart`

Перезапускает алгоритм AHRS.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `const: @FusionAhrs` | structure AHRS. |

```c
void FusionAhrsRestart ( FusionAhrs * const ahrs )
```

**Нативный результат:** `void`.

**Форма вызова [`FusionAhrsRestart`](../sensor.lm2#L59):**

```lm2
sensor\fusion\FusionAhrsRestart(input_ahrs)
```

**Реализация C:** [FusionAhrs.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-117)

Источник: [FusionAhrs.c:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-113) · [FusionAhrs.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-109) · [Адаптер LMX: sensor.lm2:48](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-48)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionAhrs.h:109 (fusion: FusionAhrsRestart)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-109) · [Адаптер LMX: sensor.lm2:48](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-48)


<a id="method-capi_f5c7bea81bbc53e6"></a>
## `FusionAhrsSetHeading`

Устанавливает заголовок.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `const: @FusionAhrs` | structure AHRS. |
| `heading` | `const: float` | Направление в градусах. |

```c
void FusionAhrsSetHeading ( FusionAhrs * const ahrs , const float heading )
```

**Нативный результат:** `void`.

**Форма вызова [`FusionAhrsSetHeading`](../sensor.lm2#L578):**

```lm2
sensor\fusion\FusionAhrsSetHeading(input_ahrs input_heading)
```

**Реализация C:** [FusionAhrs.c:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-573)

Источник: [FusionAhrs.c:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-568) · [FusionAhrs.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-133) · [Адаптер LMX: sensor.lm2:571](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-571)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionAhrs.h:133 (fusion: FusionAhrsSetHeading)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-133) · [Адаптер LMX: sensor.lm2:571](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-571)


<a id="method-capi_9fa27daae68e38bf"></a>
## `FusionAhrsSetQuaternion`

Устанавливает кватернион.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `const: @FusionAhrs` | structure AHRS. |
| `quaternion` | `const: FusionQuaternion` | Кватернион. |

```c
void FusionAhrsSetQuaternion ( FusionAhrs * const ahrs , const FusionQuaternion quaternion )
```

**Нативный результат:** `void`.

**Форма вызова [`FusionAhrsSetQuaternion`](../sensor.lm2#L520):**

```lm2
sensor\fusion\FusionAhrsSetQuaternion(input_ahrs input_quaternion)
```

**Реализация C:** [FusionAhrs.c:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-484)

Источник: [FusionAhrs.c:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-479) · [FusionAhrs.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-121) · [Адаптер LMX: sensor.lm2:513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-513)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionAhrs.h:121 (fusion: FusionAhrsSetQuaternion)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-121) · [Адаптер LMX: sensor.lm2:513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-513)


<a id="method-capi_e44944b8c962200d"></a>
## `FusionAhrsSetSamplePeriod`

Устанавливает период выборки. Период выборки должен быть примерно равен текущим настройкам. Эта function предназначена для вызова перед каждым обновлением алгоритма для компенсации ошибок тактовой частоты выборки гироскопа.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `const: @FusionAhrs` | structure AHRS. |
| `samplePeriod` | `const: float` | Период выборки в секундах. |

```c
void FusionAhrsSetSamplePeriod ( FusionAhrs * const ahrs , const float samplePeriod )
```

**Нативный результат:** `void`.

**Форма вызова [`FusionAhrsSetSamplePeriod`](../sensor.lm2#L590):**

```lm2
sensor\fusion\FusionAhrsSetSamplePeriod(input_ahrs input_samplePeriod)
```

**Реализация C:** [FusionAhrs.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-109)

Источник: [FusionAhrs.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-102) · [FusionAhrs.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-107) · [Адаптер LMX: sensor.lm2:582](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-582)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionAhrs.h:107 (fusion: FusionAhrsSetSamplePeriod)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-107) · [Адаптер LMX: sensor.lm2:582](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-582)


<a id="method-capi_59fca9fc6c8a3e2f"></a>
## `FusionAhrsSetSettings`

Устанавливает настройки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `const: @FusionAhrs` | structure AHRS. |
| `settings` | `const: @FusionAhrsSettings` | Настройки. |

```c
void FusionAhrsSetSettings ( FusionAhrs * const ahrs , const FusionAhrsSettings * const settings )
```

**Нативный результат:** `void`.

**Форма вызова [`FusionAhrsSetSettings`](../sensor.lm2#L508):**

```lm2
sensor\fusion\FusionAhrsSetSettings(input_ahrs input_settings)
```

**Реализация C:** [FusionAhrs.c:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-79)

Источник: [FusionAhrs.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-74) · [FusionAhrs.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-105) · [Адаптер LMX: sensor.lm2:501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-501)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionAhrs.h:105 (fusion: FusionAhrsSetSettings)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-105) · [Адаптер LMX: sensor.lm2:501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-501)


<a id="method-capi_78a42c12935d4572"></a>
## `FusionAhrsSkipStartup`

Пропускает запуск. Эта function предназначена для вызова перед первым обновлением алгоритма, когда начальная ориентация уже известна.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `const: @FusionAhrs` | structure AHRS. |

```c
void FusionAhrsSkipStartup ( FusionAhrs * const ahrs )
```

**Нативный результат:** `void`.

**Форма вызова [`FusionAhrsSkipStartup`](../sensor.lm2#L66):**

```lm2
sensor\fusion\FusionAhrsSkipStartup(input_ahrs)
```

**Реализация C:** [FusionAhrs.c:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-142)

Источник: [FusionAhrs.c:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-137) · [FusionAhrs.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-111) · [Адаптер LMX: sensor.lm2:48](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-48)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionAhrs.h:111 (fusion: FusionAhrsSkipStartup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-111) · [Адаптер LMX: sensor.lm2:48](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-48)


<a id="method-capi_1cd9124b3ec908f2"></a>
## `FusionAhrsUpdate`

Обновляет алгоритм AHRS с использованием гироскопа, акселерометра и магнитометра.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `const: @FusionAhrs` | structure AHRS. |
| `gyroscope` | `const: FusionVector` | Гироскоп в градусах в секунду. |
| `accelerometer` | `const: FusionVector` | Акселерометр в г. |
| `magnetometer` | `const: FusionVector` | Магнитометр в любых калиброванных единицах измерения. |

```c
void FusionAhrsUpdate ( FusionAhrs * const ahrs , const FusionVector gyroscope , const FusionVector accelerometer , const FusionVector magnetometer )
```

**Нативный результат:** `void`.

**Форма вызова [`FusionAhrsUpdate`](../sensor.lm2#L550):**

```lm2
sensor\fusion\FusionAhrsUpdate(input_ahrs input_gyroscope input_accelerometer input_magnetometer)
```

**Реализация C:** [FusionAhrs.c:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-155)

Источник: [FusionAhrs.c:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-147) · [FusionAhrs.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-113) · [Адаптер LMX: sensor.lm2:539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-539)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionAhrs.h:113 (fusion: FusionAhrsUpdate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-113) · [Адаптер LMX: sensor.lm2:539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-539)


<a id="method-capi_8c2330c4add6a873"></a>
## `FusionAhrsUpdateExternalHeading`

Обновляет алгоритм AHRS с использованием гироскопа, акселерометра и внешнего измерения курса.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `const: @FusionAhrs` | structure AHRS. |
| `gyroscope` | `const: FusionVector` | Гироскоп в градусах в секунду. |
| `accelerometer` | `const: FusionVector` | Акселерометр в г. |
| `heading` | `const: float` | Направление в градусах. |

```c
void FusionAhrsUpdateExternalHeading ( FusionAhrs * const ahrs , const FusionVector gyroscope , const FusionVector accelerometer , const float heading )
```

**Нативный результат:** `void`.

**Форма вызова [`FusionAhrsUpdateExternalHeading`](../sensor.lm2#L566):**

```lm2
sensor\fusion\FusionAhrsUpdateExternalHeading(input_ahrs input_gyroscope input_accelerometer input_heading)
```

**Реализация C:** [FusionAhrs.c:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-450)

Источник: [FusionAhrs.c:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-442) · [FusionAhrs.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-117) · [Адаптер LMX: sensor.lm2:555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-555)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionAhrs.h:117 (fusion: FusionAhrsUpdateExternalHeading)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-117) · [Адаптер LMX: sensor.lm2:555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-555)


<a id="method-capi_54055d5cdb39db85"></a>
## `FusionAhrsUpdateNoMagnetometer`

Обновляет алгоритм AHRS с использованием гироскопа и акселерометра.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `const: @FusionAhrs` | structure AHRS. |
| `gyroscope` | `const: FusionVector` | Гироскоп в градусах в секунду. |
| `accelerometer` | `const: FusionVector` | Акселерометр в г. |

```c
void FusionAhrsUpdateNoMagnetometer ( FusionAhrs * const ahrs , const FusionVector gyroscope , const FusionVector accelerometer )
```

**Нативный результат:** `void`.

**Форма вызова [`FusionAhrsUpdateNoMagnetometer`](../sensor.lm2#L534):**

```lm2
sensor\fusion\FusionAhrsUpdateNoMagnetometer(input_ahrs input_gyroscope input_accelerometer)
```

**Реализация C:** [FusionAhrs.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-433)

Источник: [FusionAhrs.c:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-427) · [FusionAhrs.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-115) · [Адаптер LMX: sensor.lm2:525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-525)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionAhrs.h:115 (fusion: FusionAhrsUpdateNoMagnetometer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-115) · [Адаптер LMX: sensor.lm2:525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-525)


<a id="method-capi_b18000eeb1985988"></a>
## `FusionArcSin`

Возвращает арксинус значения. Значения, выходящие за пределы диапазона, фиксируются, чтобы избежать результата NaN.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: float` | Ценность. |

**Тип результата LMX:** `float`.

```c
static FUSION_INLINE float FusionArcSin ( const float value )
```

**Результат:** Арксинус значения.

**Форма вызова [`FusionArcSin`](../sensor.lm2#L484):**

```lm2
sensor\fusion\FusionArcSin(input_value)
```

**Реализация в заголовке:** [FusionMath.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-145) · [Адаптер LMX: sensor.lm2:477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-477)

Источник: [FusionMath.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-139) · [Адаптер LMX: sensor.lm2:477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-477) · [FusionMath.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-145) · [Адаптер LMX: sensor.lm2:477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-477)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:145 (fusion: FusionArcSin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-145) · [Адаптер LMX: sensor.lm2:477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-477)


<a id="method-capi_be0112f7c0cc6633"></a>
## `FusionBiasGetOffset`

Возвращает offset гироскопа.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bias` | `const: @FusionBias` | structure смещения. |

**Тип результата LMX:** `FusionVector`.

```c
FusionVector FusionBiasGetOffset ( const FusionBias * const bias )
```

**Результат:** offset гироскопа в градусах в секунду.

**Форма вызова [`FusionBiasGetOffset`](../sensor.lm2#L227):**

```lm2
sensor\fusion\FusionBiasGetOffset(input_bias)
```

**Реализация C:** [FusionBias.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=ru#line-90)

Источник: [FusionBias.c:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=ru#line-85) · [FusionBias.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.h&lang=ru#line-53) · [Адаптер LMX: sensor.lm2:220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-220)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionBias.h:53 (fusion: FusionBiasGetOffset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.h&lang=ru#line-53) · [Адаптер LMX: sensor.lm2:220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-220)


<a id="method-capi_34fbc5f6932b6c23"></a>
## `FusionBiasInitialise`

Инициализирует structure смещения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bias` | `const: @FusionBias` | structure смещения. |

```c
void FusionBiasInitialise ( FusionBias * const bias )
```

**Нативный результат:** `void`.

**Форма вызова [`FusionBiasInitialise`](../sensor.lm2#L96):**

```lm2
sensor\fusion\FusionBiasInitialise(input_bias)
```

**Реализация C:** [FusionBias.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=ru#line-37)

Источник: [FusionBias.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=ru#line-33) · [FusionBias.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.h&lang=ru#line-47) · [Адаптер LMX: sensor.lm2:91](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-91)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionBias.h:47 (fusion: FusionBiasInitialise)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.h&lang=ru#line-47) · [Адаптер LMX: sensor.lm2:91](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-91)


<a id="method-capi_9162f777b693ce80"></a>
## `FusionBiasSetOffset`

Устанавливает offset гироскопа.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bias` | `const: @FusionBias` | structure смещения. |
| `offset` | `const: FusionVector` | offset гироскопа в градусах в секунду. |

```c
void FusionBiasSetOffset ( FusionBias * const bias , const FusionVector offset )
```

**Нативный результат:** `void`.

**Форма вызова [`FusionBiasSetOffset`](../sensor.lm2#L629):**

```lm2
sensor\fusion\FusionBiasSetOffset(input_bias input_offset)
```

**Реализация C:** [FusionBias.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=ru#line-99)

Источник: [FusionBias.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=ru#line-94) · [FusionBias.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.h&lang=ru#line-55) · [Адаптер LMX: sensor.lm2:622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-622)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionBias.h:55 (fusion: FusionBiasSetOffset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.h&lang=ru#line-55) · [Адаптер LMX: sensor.lm2:622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-622)


<a id="method-capi_dbfb7945985828c5"></a>
## `FusionBiasSetSettings`

Устанавливает настройки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bias` | `const: @FusionBias` | structure смещения. |
| `settings` | `const: @FusionBiasSettings` | Настройки. |

```c
void FusionBiasSetSettings ( FusionBias * const bias , const FusionBiasSettings * const settings )
```

**Нативный результат:** `void`.

**Форма вызова [`FusionBiasSetSettings`](../sensor.lm2#L617):**

```lm2
sensor\fusion\FusionBiasSetSettings(input_bias input_settings)
```

**Реализация C:** [FusionBias.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=ru#line-48)

Источник: [FusionBias.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=ru#line-43) · [FusionBias.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.h&lang=ru#line-49) · [Адаптер LMX: sensor.lm2:610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-610)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionBias.h:49 (fusion: FusionBiasSetSettings)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.h&lang=ru#line-49) · [Адаптер LMX: sensor.lm2:610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-610)


<a id="method-capi_59c9f5d3e31cdfd0"></a>
## `FusionBiasUpdate`

Обновляет алгоритм offset и возвращает гироскоп с коррекцией offset. Эту function необходимо вызывать для каждой выборки гироскопа с настроенной частотой выборки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bias` | `const: @FusionBias` | structure смещения. |
| `gyroscope` | `FusionVector` | Гироскоп в градусах в секунду. |

**Тип результата LMX:** `FusionVector`.

```c
FusionVector FusionBiasUpdate ( FusionBias * const bias , FusionVector gyroscope )
```

**Результат:** Гироскоп с поправкой на offset в градусах в секунду.

**Форма вызова [`FusionBiasUpdate`](../sensor.lm2#L605):**

```lm2
sensor\fusion\FusionBiasUpdate(input_bias input_gyroscope)
```

**Реализация C:** [FusionBias.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=ru#line-62)

Источник: [FusionBias.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=ru#line-54) · [FusionBias.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.h&lang=ru#line-51) · [Адаптер LMX: sensor.lm2:595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-595)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionBias.h:51 (fusion: FusionBiasUpdate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.h&lang=ru#line-51) · [Адаптер LMX: sensor.lm2:595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-595)


<a id="method-capi_6a728d8d6d52e9bc"></a>
## `FusionCompass`

Вычисляет магнитный курс.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `accelerometer` | `const: FusionVector` | Акселерометр в любых калиброванных единицах измерения. |
| `magnetometer` | `const: FusionVector` | Магнитометр в любых калиброванных единицах измерения. |
| `convention` | `const: FusionConvention` | Соглашение о земных осях. |

**Тип результата LMX:** `float`.

```c
float FusionCompass ( const FusionVector accelerometer , const FusionVector magnetometer , const FusionConvention convention )
```

**Результат:** Магнитный курс в градусах.

**Форма вызова [`FusionCompass`](../sensor.lm2#L749):**

```lm2
sensor\fusion\FusionCompass(input_accelerometer input_magnetometer input_convention)
```

**Реализация C:** [FusionCompass.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionCompass.c&lang=ru#line-23)

Источник: [FusionCompass.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionCompass.c&lang=ru#line-16) · [FusionCompass.h:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionCompass.h&lang=ru#line-19) · [Адаптер LMX: sensor.lm2:738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-738)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion](https://github.com/xioTechnologies/Fusion)


<a id="method-capi_05764c99e17b0f39"></a>
## `FusionConventionToString`

Возвращает строковое представление соглашения о земных осях.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `convention` | `const: FusionConvention` | Соглашение о земных осях. |

**Тип результата LMX:** `const: @char`.

```c
const char * FusionConventionToString ( const FusionConvention convention )
```

**Результат:** Строковое представление соглашения о земных осях.

**Форма вызова [`FusionConventionToString`](../sensor.lm2#L239):**

```lm2
sensor\fusion\FusionConventionToString(input_convention)
```

<a id="worked-capi_05764c99e17b0f39"></a>
**Пример на LMX · `FusionConventionToString`**

Сохраним адрес, возвращённый `FusionConventionToString`, и проверим его перед обращением к данным.

```lm2
const: @char: address := sensor\fusion\FusionConventionToString(convention)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [FusionConvention.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionConvention.c&lang=ru#line-20)

Источник: [FusionConvention.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionConvention.c&lang=ru#line-15) · [FusionConvention.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionConvention.h&lang=ru#line-26) · [Адаптер LMX: sensor.lm2:232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-232)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion](https://github.com/xioTechnologies/Fusion)


<a id="method-capi_dfee8ba25a523c7d"></a>
## `FusionDegreesToRadians`

Преобразует градусы в радианы.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `degrees` | `const: float` | Степени. |

**Тип результата LMX:** `float`.

```c
static FUSION_INLINE float FusionDegreesToRadians ( const float degrees )
```

**Результат:** Радиан.

**Пример LMX:**

```lm2
sensor\fusion\FusionDegreesToRadians(180.0)
```

Ожидаемый результат — `3.141592653589793`.

**Форма вызова [`FusionDegreesToRadians`](../sensor.lm2#L462):**

```lm2
sensor\fusion\FusionDegreesToRadians(input_degrees)
```

**Реализация в заголовке:** [FusionMath.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-123) · [Адаптер LMX: sensor.lm2:455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-455)

Источник: [FusionMath.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-118) · [Адаптер LMX: sensor.lm2:455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-455) · [FusionMath.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-123) · [Адаптер LMX: sensor.lm2:455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-455)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:123 (fusion: FusionDegreesToRadians)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-123) · [Адаптер LMX: sensor.lm2:455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-455)


<a id="method-capi_ec8de1bb8135359f"></a>
## `FusionFastInverseSqrt`

Вычисляет обратную величину квадратного корня. См. https://pizer.wordpress.com/2008/10/12/fast-inverse-square-root/.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `const: float` | Операнд. |

**Тип результата LMX:** `float`.

```c
static FUSION_INLINE float FusionFastInverseSqrt ( const float x )
```

**Результат:** Обратная величина квадратному корню из x.

**Форма вызова [`FusionFastInverseSqrt`](../sensor.lm2#L496):**

```lm2
sensor\fusion\FusionFastInverseSqrt(input_x)
```

**Реализация в заголовке:** [FusionMath.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-166) · [Адаптер LMX: sensor.lm2:488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-488)

Источник: [FusionMath.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-160) · [Адаптер LMX: sensor.lm2:488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-488) · [FusionMath.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-166) · [Адаптер LMX: sensor.lm2:488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-488)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:166 (fusion: FusionFastInverseSqrt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-166) · [Адаптер LMX: sensor.lm2:488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-488)


<a id="method-capi_759132bf635fd23f"></a>
## `FusionMatrixMultiply`

Возвращает произведение матрицы и вектора: M * v.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `const: FusionMatrix` | Матрица. |
| `v` | `const: FusionVector` | Вектор. |

**Тип результата LMX:** `FusionVector`.

```c
static FUSION_INLINE FusionVector FusionMatrixMultiply ( const FusionMatrix m , const FusionVector v )
```

**Результат:** Умножение матрицы и вектора.

**Форма вызова [`FusionMatrixMultiply`](../sensor.lm2#L643):**

```lm2
sensor\fusion\FusionMatrixMultiply(input_m input_v)
```

**Реализация в заголовке:** [FusionMath.h:512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-512) · [Адаптер LMX: sensor.lm2:634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-634)

Источник: [FusionMath.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-506) · [Адаптер LMX: sensor.lm2:634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-634) · [FusionMath.h:512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-512) · [Адаптер LMX: sensor.lm2:634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-634)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:512 (fusion: FusionMatrixMultiply)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-512) · [Адаптер LMX: sensor.lm2:634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-634)


<a id="method-capi_4d7830d7412f265f"></a>
## `FusionMatrixScale`

Возвращает масштабированную матрицу.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `const: FusionMatrix` | Матрица. |
| `s` | `const: float` | Скаляр. |

**Тип результата LMX:** `FusionMatrix`.

```c
static FUSION_INLINE FusionMatrix FusionMatrixScale ( const FusionMatrix m , const float s )
```

**Результат:** Масштабированная матрица.

**Форма вызова [`FusionMatrixScale`](../sensor.lm2#L657):**

```lm2
sensor\fusion\FusionMatrixScale(input_m input_s)
```

**Реализация в заголовке:** [FusionMath.h:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-489) · [Адаптер LMX: sensor.lm2:648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-648)

Источник: [FusionMath.h:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-483) · [Адаптер LMX: sensor.lm2:648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-648) · [FusionMath.h:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-489) · [Адаптер LMX: sensor.lm2:648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-648)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:489 (fusion: FusionMatrixScale)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-489) · [Адаптер LMX: sensor.lm2:648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-648)


<a id="method-capi_aa61c5d1e387690f"></a>
## `FusionModelInertial`

Модель датчика гироскопа и акселерометра.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uncalibrated` | `const: FusionVector` | Некалиброванный гироскоп или акселерометр. |
| `misalignment` | `const: FusionMatrix` | Матрица смещения. |
| `sensitivity` | `const: FusionVector` | Чувствительность. |
| `offset` | `const: FusionVector` | offset. |

**Тип результата LMX:** `FusionVector`.

```c
static FUSION_INLINE FusionVector FusionModelInertial ( const FusionVector uncalibrated , const FusionMatrix misalignment , const FusionVector sensitivity , const FusionVector offset )
```

**Результат:** Калиброванный гироскоп или акселерометр.

**Форма вызова [`FusionModelInertial`](../sensor.lm2#L719):**

```lm2
sensor\fusion\FusionModelInertial(input_uncalibrated input_misalignment input_sensitivity input_offset)
```

**Реализация в заголовке:** [FusionModel.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionModel.h&lang=ru#line-27) · [Адаптер LMX: sensor.lm2:706](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-706)

Источник: [FusionModel.h:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionModel.h&lang=ru#line-19) · [Адаптер LMX: sensor.lm2:706](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-706) · [FusionModel.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionModel.h&lang=ru#line-27) · [Адаптер LMX: sensor.lm2:706](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-706)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion](https://github.com/xioTechnologies/Fusion)


<a id="method-capi_4771c47c4edbc4f7"></a>
## `FusionModelMagnetic`

Модель датчика магнитометра.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uncalibrated` | `const: FusionVector` | Некалиброванный магнитометр. |
| `softIronMatrix` | `const: FusionMatrix` | Матрица из мягкого железа. |
| `hardIronOffset` | `const: FusionVector` | Твердый офсет. |

**Тип результата LMX:** `FusionVector`.

```c
static FUSION_INLINE FusionVector FusionModelMagnetic ( const FusionVector uncalibrated , const FusionMatrix softIronMatrix , const FusionVector hardIronOffset )
```

**Результат:** Калиброванный магнитометр.

**Форма вызова [`FusionModelMagnetic`](../sensor.lm2#L701):**

```lm2
sensor\fusion\FusionModelMagnetic(input_uncalibrated input_softIronMatrix input_hardIronOffset)
```

**Реализация в заголовке:** [FusionModel.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionModel.h&lang=ru#line-38) · [Адаптер LMX: sensor.lm2:690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-690)

Источник: [FusionModel.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionModel.h&lang=ru#line-31) · [Адаптер LMX: sensor.lm2:690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-690) · [FusionModel.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionModel.h&lang=ru#line-38) · [Адаптер LMX: sensor.lm2:690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-690)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion](https://github.com/xioTechnologies/Fusion)


<a id="method-capi_b4c472f1e46a1b36"></a>
## `FusionQuaternionAdd`

Возвращает сумму двух кватернионов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: FusionQuaternion` | Кватернион а. |
| `b` | `const: FusionQuaternion` | Кватернион б. |

**Тип результата LMX:** `FusionQuaternion`.

```c
static FUSION_INLINE FusionQuaternion FusionQuaternionAdd ( const FusionQuaternion a , const FusionQuaternion b )
```

**Результат:** Сумма двух кватернионов.

**Форма вызова [`FusionQuaternionAdd`](../sensor.lm2#L253):**

```lm2
sensor\fusion\FusionQuaternionAdd(input_a input_b)
```

**Реализация в заголовке:** [FusionMath.h:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-347) · [Адаптер LMX: sensor.lm2:244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-244)

Источник: [FusionMath.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-341) · [Адаптер LMX: sensor.lm2:244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-244) · [FusionMath.h:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-347) · [Адаптер LMX: sensor.lm2:244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-244)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:347 (fusion: FusionQuaternionAdd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-347) · [Адаптер LMX: sensor.lm2:244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-244)


<a id="method-capi_72c8501d62a919ac"></a>
## `FusionQuaternionHadamard`

Возвращает произведение Адамара (поэлементное).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: FusionQuaternion` | Кватернион а. |
| `b` | `const: FusionQuaternion` | Кватернион б. |

**Тип результата LMX:** `FusionQuaternion`.

```c
static FUSION_INLINE FusionQuaternion FusionQuaternionHadamard ( const FusionQuaternion a , const FusionQuaternion b )
```

**Результат:** Произведение Адамара (поэлементное).

**Форма вызова [`FusionQuaternionHadamard`](../sensor.lm2#L261):**

```lm2
sensor\fusion\FusionQuaternionHadamard(input_a input_b)
```

**Реализация в заголовке:** [FusionMath.h:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-392) · [Адаптер LMX: sensor.lm2:244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-244)

Источник: [FusionMath.h:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-386) · [Адаптер LMX: sensor.lm2:244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-244) · [FusionMath.h:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-392) · [Адаптер LMX: sensor.lm2:244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-244)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:392 (fusion: FusionQuaternionHadamard)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-392) · [Адаптер LMX: sensor.lm2:244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-244)


<a id="method-capi_201b67b38aa81548"></a>
## `FusionQuaternionNorm`

Возвращает норму кватерниона.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `const: FusionQuaternion` | Кватернион. |

**Тип результата LMX:** `float`.

```c
static FUSION_INLINE float FusionQuaternionNorm ( const FusionQuaternion q )
```

**Результат:** Кватернионная норма.

**Форма вызова [`FusionQuaternionNorm`](../sensor.lm2#L313):**

```lm2
sensor\fusion\FusionQuaternionNorm(input_q)
```

**Реализация в заголовке:** [FusionMath.h:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-463) · [Адаптер LMX: sensor.lm2:306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-306)

Источник: [FusionMath.h:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-458) · [Адаптер LMX: sensor.lm2:306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-306) · [FusionMath.h:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-463) · [Адаптер LMX: sensor.lm2:306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-306)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:463 (fusion: FusionQuaternionNorm)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-463) · [Адаптер LMX: sensor.lm2:306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-306)


<a id="method-capi_75befd6da64c69ed"></a>
## `FusionQuaternionNormSquared`

Возвращает квадрат нормы кватерниона.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `const: FusionQuaternion` | Кватернион. |

**Тип результата LMX:** `float`.

```c
static FUSION_INLINE float FusionQuaternionNormSquared ( const FusionQuaternion q )
```

**Результат:** Норма кватерниона в квадрате.

**Форма вызова [`FusionQuaternionNormSquared`](../sensor.lm2#L320):**

```lm2
sensor\fusion\FusionQuaternionNormSquared(input_q)
```

**Реализация в заголовке:** [FusionMath.h:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-454) · [Адаптер LMX: sensor.lm2:306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-306)

Источник: [FusionMath.h:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-449) · [Адаптер LMX: sensor.lm2:306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-306) · [FusionMath.h:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-454) · [Адаптер LMX: sensor.lm2:306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-306)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:454 (fusion: FusionQuaternionNormSquared)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-454) · [Адаптер LMX: sensor.lm2:306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-306)


<a id="method-capi_57cacfb8e74f78b1"></a>
## `FusionQuaternionNormalise`

Возвращает нормализованный кватернион.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `const: FusionQuaternion` | Кватернион. |

**Тип результата LMX:** `FusionQuaternion`.

```c
static FUSION_INLINE FusionQuaternion FusionQuaternionNormalise ( const FusionQuaternion q )
```

**Результат:** Нормализованный кватернион.

**Форма вызова [`FusionQuaternionNormalise`](../sensor.lm2#L302):**

```lm2
sensor\fusion\FusionQuaternionNormalise(input_q)
```

**Реализация в заголовке:** [FusionMath.h:472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-472) · [Адаптер LMX: sensor.lm2:295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-295)

Источник: [FusionMath.h:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-467) · [Адаптер LMX: sensor.lm2:295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-295) · [FusionMath.h:472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-472) · [Адаптер LMX: sensor.lm2:295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-295)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:472 (fusion: FusionQuaternionNormalise)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-472) · [Адаптер LMX: sensor.lm2:295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-295)


<a id="method-capi_6ae9c3e734513099"></a>
## `FusionQuaternionProduct`

Возвращает произведение кватернионов: a * b.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: FusionQuaternion` | Кватернион а. |
| `b` | `const: FusionQuaternion` | Кватернион б. |

**Тип результата LMX:** `FusionQuaternion`.

```c
static FUSION_INLINE FusionQuaternion FusionQuaternionProduct ( const FusionQuaternion a , const FusionQuaternion b )
```

**Результат:** Кватернионное произведение.

**Форма вызова [`FusionQuaternionProduct`](../sensor.lm2#L269):**

```lm2
sensor\fusion\FusionQuaternionProduct(input_a input_b)
```

**Реализация в заголовке:** [FusionMath.h:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-410) · [Адаптер LMX: sensor.lm2:244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-244)

Источник: [FusionMath.h:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-404) · [Адаптер LMX: sensor.lm2:244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-244) · [FusionMath.h:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-410) · [Адаптер LMX: sensor.lm2:244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-244)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:410 (fusion: FusionQuaternionProduct)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-410) · [Адаптер LMX: sensor.lm2:244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-244)


<a id="method-capi_9555842eeb11ffbf"></a>
## `FusionQuaternionScale`

Возвращает масштабированный кватернион.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `const: FusionQuaternion` | Кватернион. |
| `s` | `const: float` | Скаляр. |

**Тип результата LMX:** `FusionQuaternion`.

```c
static FUSION_INLINE FusionQuaternion FusionQuaternionScale ( const FusionQuaternion q , const float s )
```

**Результат:** Масштабированный кватернион.

**Форма вызова [`FusionQuaternionScale`](../sensor.lm2#L685):**

```lm2
sensor\fusion\FusionQuaternionScale(input_q input_s)
```

**Реализация в заголовке:** [FusionMath.h:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-365) · [Адаптер LMX: sensor.lm2:676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-676)

Источник: [FusionMath.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-359) · [Адаптер LMX: sensor.lm2:676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-676) · [FusionMath.h:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-365) · [Адаптер LMX: sensor.lm2:676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-676)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:365 (fusion: FusionQuaternionScale)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-365) · [Адаптер LMX: sensor.lm2:676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-676)


<a id="method-capi_2cf6f6c42310e9ac"></a>
## `FusionQuaternionSum`

Возвращает сумму элементов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `const: FusionQuaternion` | Кватернион. |

**Тип результата LMX:** `float`.

```c
static FUSION_INLINE float FusionQuaternionSum ( const FusionQuaternion q )
```

**Результат:** Сумма элементов.

**Форма вызова [`FusionQuaternionSum`](../sensor.lm2#L327):**

```lm2
sensor\fusion\FusionQuaternionSum(input_q)
```

**Реализация в заголовке:** [FusionMath.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-382) · [Адаптер LMX: sensor.lm2:306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-306)

Источник: [FusionMath.h:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-377) · [Адаптер LMX: sensor.lm2:306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-306) · [FusionMath.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-382) · [Адаптер LMX: sensor.lm2:306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-306)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:382 (fusion: FusionQuaternionSum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-382) · [Адаптер LMX: sensor.lm2:306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-306)


<a id="method-capi_03c4e193bdcaf6ff"></a>
## `FusionQuaternionToEuler`

Преобразует кватернион в углы Эйлера.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `const: FusionQuaternion` | Кватернион. |

**Тип результата LMX:** `FusionEuler`.

```c
static FUSION_INLINE FusionEuler FusionQuaternionToEuler ( const FusionQuaternion q )
```

**Результат:** Углы Эйлера.

**Форма вызова [`FusionQuaternionToEuler`](../sensor.lm2#L280):**

```lm2
sensor\fusion\FusionQuaternionToEuler(input_q)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Кватернионы и последовательности вращения Джека Б. Койперса, ISBN 0-691-10298-8,
, страница 168.

</details>

**Реализация в заголовке:** [FusionMath.h:571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-571) · [Адаптер LMX: sensor.lm2:273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-273)

Источник: [FusionMath.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-562) · [Адаптер LMX: sensor.lm2:273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-273) · [FusionMath.h:571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-571) · [Адаптер LMX: sensor.lm2:273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-273)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:571 (fusion: FusionQuaternionToEuler)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-571) · [Адаптер LMX: sensor.lm2:273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-273)

<a id="scenario-more_science_quaternion_heading"></a>
**Курс из кватерниона ориентации**

Кватернион (√½,0,0,√½) задаёт поворот на 90° вокруг вертикальной оси. Переведём его в углы Эйлера: крен, тангаж и курс.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/sensor.lm2"
include: "../bindings/math.lm2"

QuaternionHeading:
    return: int
    run:
        sensor\fusion\FusionQuaternion: q
        q\element\w := 0.7071067811865475
        q\element\x := 0
        q\element\y := 0
        q\element\z := 0.7071067811865475
        sensor\fusion\FusionEuler: angles := sensor\FusionQuaternionToEuler(q)
        Standard\assert(math\fabsf(angles\angle\roll) < 0.001)
        Standard\assert(math\fabsf(angles\angle\pitch) < 0.001)
        Standard\assert(math\fabsf(angles\angle\yaw - 90.0) < 0.001)
        Standard\puts("roll = 0 deg; pitch = 0 deg; yaw = 90 deg")
        return: 0
```

Крен и тангаж равны нулю, курс равен 90° с допуском 0,001°. Такой перевод позволяет показывать ориентацию датчика в привычных углах.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_quaternion_heading.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_quaternion_heading.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_e0e0ed3c0b0faf65"></a>
## `FusionQuaternionToMatrix`

Преобразует кватернион в матрицу вращения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `const: FusionQuaternion` | Кватернион. |

**Тип результата LMX:** `FusionMatrix`.

```c
static FUSION_INLINE FusionMatrix FusionQuaternionToMatrix ( const FusionQuaternion q )
```

**Результат:** Матрица вращения.

**Форма вызова [`FusionQuaternionToMatrix`](../sensor.lm2#L291):**

```lm2
sensor\fusion\FusionQuaternionToMatrix(input_q)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Кватернионы и последовательности вращения Джека Б. Койперса, ISBN 0-691-10298-8,
, страница 168. Матрица представляет собой транспонирование той, что показана в книге.

</details>

**Реализация в заголовке:** [FusionMath.h:539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-539) · [Адаптер LMX: sensor.lm2:284](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-284)

Источник: [FusionMath.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-530) · [Адаптер LMX: sensor.lm2:284](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-284) · [FusionMath.h:539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-539) · [Адаптер LMX: sensor.lm2:284](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-284)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:539 (fusion: FusionQuaternionToMatrix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-539) · [Адаптер LMX: sensor.lm2:284](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-284)


<a id="method-capi_be35048c3fefb59e"></a>
## `FusionQuaternionVectorProduct`

Возвращает произведение кватерниона на вектор: q * v. Вектор рассматривается как кватернион с w = 0.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `const: FusionQuaternion` | Кватернион. |
| `v` | `const: FusionVector` | Вектор. |

**Тип результата LMX:** `FusionQuaternion`.

```c
static FUSION_INLINE FusionQuaternion FusionQuaternionVectorProduct ( const FusionQuaternion q , const FusionVector v )
```

**Результат:** Кватернионно-векторное произведение.

**Форма вызова [`FusionQuaternionVectorProduct`](../sensor.lm2#L671):**

```lm2
sensor\fusion\FusionQuaternionVectorProduct(input_q input_v)
```

**Реализация в заголовке:** [FusionMath.h:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-433) · [Адаптер LMX: sensor.lm2:662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-662)

Источник: [FusionMath.h:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-426) · [Адаптер LMX: sensor.lm2:662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-662) · [FusionMath.h:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-433) · [Адаптер LMX: sensor.lm2:662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-662)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:433 (fusion: FusionQuaternionVectorProduct)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-433) · [Адаптер LMX: sensor.lm2:662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-662)


<a id="method-capi_35c7a1c25d1d4f6d"></a>
## `FusionRadiansToDegrees`

Преобразует радианы в градусы.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `radians` | `const: float` | Радиан. |

**Тип результата LMX:** `float`.

```c
static FUSION_INLINE float FusionRadiansToDegrees ( const float radians )
```

**Результат:** Степени.

**Форма вызова [`FusionRadiansToDegrees`](../sensor.lm2#L473):**

```lm2
sensor\fusion\FusionRadiansToDegrees(input_radians)
```

**Реализация в заголовке:** [FusionMath.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-132) · [Адаптер LMX: sensor.lm2:466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-466)

Источник: [FusionMath.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-127) · [Адаптер LMX: sensor.lm2:466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-466) · [FusionMath.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-132) · [Адаптер LMX: sensor.lm2:466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-466)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:132 (fusion: FusionRadiansToDegrees)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-132) · [Адаптер LMX: sensor.lm2:466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-466)


<a id="method-capi_2f13d24f58d1e3fa"></a>
## `FusionRemap`

Переназначает оси датчика на каркас тела.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sensor` | `const: FusionVector` | Датчик. |
| `alignment` | `const: FusionRemapAlignment` | alignment. |

**Тип результата LMX:** `FusionVector`.

```c
static FUSION_INLINE FusionVector FusionRemap ( const FusionVector sensor , const FusionRemapAlignment alignment )
```

**Результат:** Датчик переназначен на корпус кузова.

**Форма вызова [`FusionRemap`](../sensor.lm2#L733):**

```lm2
sensor\fusion\FusionRemap(input_sensor input_alignment)
```

**Реализация в заголовке:** [FusionRemap.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionRemap.h&lang=ru#line-66) · [Адаптер LMX: sensor.lm2:724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-724)

Источник: [FusionRemap.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionRemap.h&lang=ru#line-60) · [Адаптер LMX: sensor.lm2:724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-724) · [FusionRemap.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionRemap.h&lang=ru#line-66) · [Адаптер LMX: sensor.lm2:724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-724)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion](https://github.com/xioTechnologies/Fusion)


<a id="method-capi_6b842cf432c65c1e"></a>
## `FusionRemapAlignmentToString`

Возвращает строковое представление alignment.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `alignment` | `const: FusionRemapAlignment` | alignment. |

**Тип результата LMX:** `const: @char`.

```c
const char * FusionRemapAlignmentToString ( const FusionRemapAlignment alignment )
```

**Результат:** Строковое представление alignment.

**Форма вызова [`FusionRemapAlignmentToString`](../sensor.lm2#L339):**

```lm2
sensor\fusion\FusionRemapAlignmentToString(input_alignment)
```

**Реализация C:** [FusionRemap.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionRemap.c&lang=ru#line-20)

Источник: [FusionRemap.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionRemap.c&lang=ru#line-15) · [FusionRemap.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionRemap.h&lang=ru#line-55) · [Адаптер LMX: sensor.lm2:332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-332)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion](https://github.com/xioTechnologies/Fusion)


<a id="method-capi_c7ea014fad2437f9"></a>
## `FusionVectorAdd`

Возвращает сумму двух векторов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: FusionVector` | Вектор а. |
| `b` | `const: FusionVector` | Вектор б. |

**Тип результата LMX:** `FusionVector`.

```c
static FUSION_INLINE FusionVector FusionVectorAdd ( const FusionVector a , const FusionVector b )
```

**Результат:** Сумма двух векторов.

**Форма вызова [`FusionVectorAdd`](../sensor.lm2#L353):**

```lm2
sensor\fusion\FusionVectorAdd(input_a input_b)
```

**Реализация в заголовке:** [FusionMath.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-209) · [Адаптер LMX: sensor.lm2:344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-344)

Источник: [FusionMath.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-203) · [Адаптер LMX: sensor.lm2:344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-344) · [FusionMath.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-209) · [Адаптер LMX: sensor.lm2:344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-344)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:209 (fusion: FusionVectorAdd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-209) · [Адаптер LMX: sensor.lm2:344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-344)


<a id="method-capi_7889087a92396a4d"></a>
## `FusionVectorCross`

Возвращает векторное произведение: крест b.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: FusionVector` | Вектор а. |
| `b` | `const: FusionVector` | Вектор б. |

**Тип результата LMX:** `FusionVector`.

```c
static FUSION_INLINE FusionVector FusionVectorCross ( const FusionVector a , const FusionVector b )
```

**Результат:** Перекрестное произведение.

**Форма вызова [`FusionVectorCross`](../sensor.lm2#L361):**

```lm2
sensor\fusion\FusionVectorCross(input_a input_b)
```

**Реализация в заголовке:** [FusionMath.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-286) · [Адаптер LMX: sensor.lm2:344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-344)

Источник: [FusionMath.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-280) · [Адаптер LMX: sensor.lm2:344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-344) · [FusionMath.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-286) · [Адаптер LMX: sensor.lm2:344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-344)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:286 (fusion: FusionVectorCross)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-286) · [Адаптер LMX: sensor.lm2:344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-344)


<a id="method-capi_b6b28cbf2b9567e5"></a>
## `FusionVectorDot`

Возвращает скалярное произведение.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: FusionVector` | Вектор а. |
| `b` | `const: FusionVector` | Вектор б. |

**Тип результата LMX:** `float`.

```c
static FUSION_INLINE float FusionVectorDot ( const FusionVector a , const FusionVector b )
```

**Результат:** Точечное произведение.

**Форма вызова [`FusionVectorDot`](../sensor.lm2#L390):**

```lm2
sensor\fusion\FusionVectorDot(input_a input_b)
```

**Реализация в заголовке:** [FusionMath.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-303) · [Адаптер LMX: sensor.lm2:381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-381)

Источник: [FusionMath.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-297) · [Адаптер LMX: sensor.lm2:381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-381) · [FusionMath.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-303) · [Адаптер LMX: sensor.lm2:381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-381)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:303 (fusion: FusionVectorDot)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-303) · [Адаптер LMX: sensor.lm2:381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-381)


<a id="method-capi_44f740c921eef6bc"></a>
## `FusionVectorEqual`

Возвращает true, если векторы равны.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: FusionVector` | Вектор а. |
| `b` | `const: FusionVector` | Вектор б. |

**Тип результата LMX:** `native_bool`.

```c
static FUSION_INLINE bool FusionVectorEqual ( const FusionVector a , const FusionVector b )
```

**Результат:** Верно, если векторы равны.

**Форма вызова [`FusionVectorEqual`](../sensor.lm2#L403):**

```lm2
sensor\fusion\FusionVectorEqual(input_a input_b)
```

**Реализация в заголовке:** [FusionMath.h:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-197) · [Адаптер LMX: sensor.lm2:394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-394)

Источник: [FusionMath.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-191) · [Адаптер LMX: sensor.lm2:394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-394) · [FusionMath.h:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-197) · [Адаптер LMX: sensor.lm2:394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-394)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:197 (fusion: FusionVectorEqual)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-197) · [Адаптер LMX: sensor.lm2:394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-394)


<a id="method-capi_20d9d586701c5734"></a>
## `FusionVectorHadamard`

Возвращает произведение Адамара (поэлементное).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: FusionVector` | Вектор а. |
| `b` | `const: FusionVector` | Вектор б. |

**Тип результата LMX:** `FusionVector`.

```c
static FUSION_INLINE FusionVector FusionVectorHadamard ( const FusionVector a , const FusionVector b )
```

**Результат:** Произведение Адамара (поэлементное).

**Форма вызова [`FusionVectorHadamard`](../sensor.lm2#L369):**

```lm2
sensor\fusion\FusionVectorHadamard(input_a input_b)
```

**Реализация в заголовке:** [FusionMath.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-269) · [Адаптер LMX: sensor.lm2:344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-344)

Источник: [FusionMath.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-263) · [Адаптер LMX: sensor.lm2:344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-344) · [FusionMath.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-269) · [Адаптер LMX: sensor.lm2:344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-344)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:269 (fusion: FusionVectorHadamard)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-269) · [Адаптер LMX: sensor.lm2:344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-344)


<a id="method-capi_dae2363464d74ddf"></a>
## `FusionVectorIsZero`

Возвращает true, если вектор равен нулю.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `const: FusionVector` | Вектор. |

**Тип результата LMX:** `native_bool`.

```c
static FUSION_INLINE bool FusionVectorIsZero ( const FusionVector v )
```

**Результат:** Истинно, если вектор равен нулю.

**Форма вызова [`FusionVectorIsZero`](../sensor.lm2#L450):**

```lm2
sensor\fusion\FusionVectorIsZero(input_v)
```

<a id="worked-capi_dae2363464d74ddf"></a>
**Пример на LMX · `FusionVectorIsZero`**

Сохраним ответ `FusionVectorIsZero` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0
native_bool: flag := sensor\fusion\FusionVectorIsZero(v)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

**Реализация в заголовке:** [FusionMath.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-187) · [Адаптер LMX: sensor.lm2:443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-443)

Источник: [FusionMath.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-182) · [Адаптер LMX: sensor.lm2:443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-443) · [FusionMath.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-187) · [Адаптер LMX: sensor.lm2:443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-443)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:187 (fusion: FusionVectorIsZero)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-187) · [Адаптер LMX: sensor.lm2:443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-443)


<a id="method-capi_a9bea39014c06d51"></a>
## `FusionVectorNorm`

Возвращает величину вектора.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `const: FusionVector` | Вектор. |

**Тип результата LMX:** `float`.

```c
static FUSION_INLINE float FusionVectorNorm ( const FusionVector v )
```

**Результат:** Величина вектора.

**Форма вызова [`FusionVectorNorm`](../sensor.lm2#L425):**

```lm2
sensor\fusion\FusionVectorNorm(input_v)
```

**Реализация в заголовке:** [FusionMath.h:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-321) · [Адаптер LMX: sensor.lm2:418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-418)

Источник: [FusionMath.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-316) · [Адаптер LMX: sensor.lm2:418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-418) · [FusionMath.h:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-321) · [Адаптер LMX: sensor.lm2:418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-418)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:321 (fusion: FusionVectorNorm)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-321) · [Адаптер LMX: sensor.lm2:418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-418)


<a id="method-capi_a94df8d27e4f179c"></a>
## `FusionVectorNormSquared`

Возвращает квадрат величины вектора.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `const: FusionVector` | Вектор. |

**Тип результата LMX:** `float`.

```c
static FUSION_INLINE float FusionVectorNormSquared ( const FusionVector v )
```

**Результат:** Величина вектора в квадрате.

**Форма вызова [`FusionVectorNormSquared`](../sensor.lm2#L432):**

```lm2
sensor\fusion\FusionVectorNormSquared(input_v)
```

**Реализация в заголовке:** [FusionMath.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-312) · [Адаптер LMX: sensor.lm2:418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-418)

Источник: [FusionMath.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-307) · [Адаптер LMX: sensor.lm2:418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-418) · [FusionMath.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-312) · [Адаптер LMX: sensor.lm2:418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-418)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:312 (fusion: FusionVectorNormSquared)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-312) · [Адаптер LMX: sensor.lm2:418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-418)


<a id="method-capi_0b84d7006acb1d6e"></a>
## `FusionVectorNormalise`

Возвращает нормализованный вектор.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `const: FusionVector` | Вектор. |

**Тип результата LMX:** `FusionVector`.

```c
static FUSION_INLINE FusionVector FusionVectorNormalise ( const FusionVector v )
```

**Результат:** Нормализованный вектор.

**Форма вызова [`FusionVectorNormalise`](../sensor.lm2#L414):**

```lm2
sensor\fusion\FusionVectorNormalise(input_v)
```

**Реализация в заголовке:** [FusionMath.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-330) · [Адаптер LMX: sensor.lm2:407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-407)

Источник: [FusionMath.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-325) · [Адаптер LMX: sensor.lm2:407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-407) · [FusionMath.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-330) · [Адаптер LMX: sensor.lm2:407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-407)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:330 (fusion: FusionVectorNormalise)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-330) · [Адаптер LMX: sensor.lm2:407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-407)


<a id="method-capi_be8af8241c0f719e"></a>
## `FusionVectorScale`

Возвращает масштабированный вектор.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `const: FusionVector` | Вектор. |
| `s` | `const: float` | Скаляр. |

**Тип результата LMX:** `FusionVector`.

```c
static FUSION_INLINE FusionVector FusionVectorScale ( const FusionVector v , const float s )
```

**Результат:** Масштабированный вектор.

**Форма вызова [`FusionVectorScale`](../sensor.lm2#L763):**

```lm2
sensor\fusion\FusionVectorScale(input_v input_s)
```

**Реализация в заголовке:** [FusionMath.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-243) · [Адаптер LMX: sensor.lm2:754](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-754)

Источник: [FusionMath.h:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-237) · [Адаптер LMX: sensor.lm2:754](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-754) · [FusionMath.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-243) · [Адаптер LMX: sensor.lm2:754](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-754)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:243 (fusion: FusionVectorScale)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-243) · [Адаптер LMX: sensor.lm2:754](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-754)


<a id="method-capi_76a3850b6af6b646"></a>
## `FusionVectorSubtract`

Возвращает вычитание двух векторов: a - b.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: FusionVector` | Вектор а. |
| `b` | `const: FusionVector` | Вектор б. |

**Тип результата LMX:** `FusionVector`.

```c
static FUSION_INLINE FusionVector FusionVectorSubtract ( const FusionVector a , const FusionVector b )
```

**Результат:** Вычитание двух векторов.

**Форма вызова [`FusionVectorSubtract`](../sensor.lm2#L377):**

```lm2
sensor\fusion\FusionVectorSubtract(input_a input_b)
```

**Реализация в заголовке:** [FusionMath.h:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-226) · [Адаптер LMX: sensor.lm2:344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-344)

Источник: [FusionMath.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-220) · [Адаптер LMX: sensor.lm2:344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-344) · [FusionMath.h:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-226) · [Адаптер LMX: sensor.lm2:344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-344)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:226 (fusion: FusionVectorSubtract)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-226) · [Адаптер LMX: sensor.lm2:344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-344)


<a id="method-capi_c46b4c0d52f40eed"></a>
## `FusionVectorSum`

Возвращает сумму элементов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `const: FusionVector` | Вектор. |

**Тип результата LMX:** `float`.

```c
static FUSION_INLINE float FusionVectorSum ( const FusionVector v )
```

**Результат:** Сумма элементов.

**Форма вызова [`FusionVectorSum`](../sensor.lm2#L439):**

```lm2
sensor\fusion\FusionVectorSum(input_v)
```

**Реализация в заголовке:** [FusionMath.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-259) · [Адаптер LMX: sensor.lm2:418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-418)

Источник: [FusionMath.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-254) · [Адаптер LMX: sensor.lm2:418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-418) · [FusionMath.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-259) · [Адаптер LMX: sensor.lm2:418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-418)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:259 (fusion: FusionVectorSum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-259) · [Адаптер LMX: sensor.lm2:418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-418)
