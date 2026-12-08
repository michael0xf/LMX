# control_extra:fusion — справка по методам

Закреплённая версия исходников: `snapshot a8d7224f36a0`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_42ea576fdd179681"></a>
## `FusionAhrsGetEarthAcceleration`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `const_FusionAhrs_ptr_const` | structure AHRS. |

**Тип результата LMX:** `FusionVector`.

```c
FusionVector FusionAhrsGetEarthAcceleration ( const FusionAhrs * const ahrs )
```

Возвращает ускорение земли.

**Результат:** Ускорение Земли в g.

**Форма вызова [`FusionAhrsGetEarthAcceleration`](../sensor.lm2#L181):**

```lm2
sensor\fusion\FusionAhrsGetEarthAcceleration(input_ahrs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [FusionAhrs.c:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-511)

Источник: [FusionAhrs.c:506](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L506) · [FusionAhrs.h:127](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionAhrsGetEarthAcceleration](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L127)


<a id="method-capi_8e43735e0344f0a3"></a>
## `FusionAhrsGetFlags`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `const_FusionAhrs_ptr_const` | structure AHRS. |

**Тип результата LMX:** `FusionAhrsFlags`.

```c
FusionAhrsFlags FusionAhrsGetFlags ( const FusionAhrs * const ahrs )
```

Возвращает flag.

**Результат:** flag.

**Форма вызова [`FusionAhrsGetFlags`](../sensor.lm2#L148):**

```lm2
sensor\fusion\FusionAhrsGetFlags(input_ahrs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [FusionAhrs.c:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-558)

Источник: [FusionAhrs.c:553](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L553) · [FusionAhrs.h:131](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L131)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionAhrsGetFlags](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L131)


<a id="method-capi_be1318cb7cc1a833"></a>
## `FusionAhrsGetGravity`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `const_FusionAhrs_ptr_const` | structure AHRS. |

**Тип результата LMX:** `FusionVector`.

```c
FusionVector FusionAhrsGetGravity ( const FusionAhrs * const ahrs )
```

Возвращает направление силы тяжести.

**Результат:** Направление силы тяжести как единичный вектор.

**Форма вызова [`FusionAhrsGetGravity`](../sensor.lm2#L188):**

```lm2
sensor\fusion\FusionAhrsGetGravity(input_ahrs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [FusionAhrs.c:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-493)

Источник: [FusionAhrs.c:488](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L488) · [FusionAhrs.h:123](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L123)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionAhrsGetGravity](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L123)


<a id="method-capi_31623832b395a578"></a>
## `FusionAhrsGetInternalStates`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `const_FusionAhrs_ptr_const` | structure AHRS. |

**Тип результата LMX:** `FusionAhrsInternalStates`.

```c
FusionAhrsInternalStates FusionAhrsGetInternalStates ( const FusionAhrs * const ahrs )
```

Возвращает внутренние состояния.

**Результат:** Внутренние состояния.

**Форма вызова [`FusionAhrsGetInternalStates`](../sensor.lm2#L159):**

```lm2
sensor\fusion\FusionAhrsGetInternalStates(input_ahrs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [FusionAhrs.c:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-541)

Источник: [FusionAhrs.c:536](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L536) · [FusionAhrs.h:129](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L129)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionAhrsGetInternalStates](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L129)


<a id="method-capi_3271a64aea65db7a"></a>
## `FusionAhrsGetLinearAcceleration`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `const_FusionAhrs_ptr_const` | structure AHRS. |

**Тип результата LMX:** `FusionVector`.

```c
FusionVector FusionAhrsGetLinearAcceleration ( const FusionAhrs * const ahrs )
```

Возвращает линейное ускорение.

**Результат:** Линейное ускорение в g.

**Форма вызова [`FusionAhrsGetLinearAcceleration`](../sensor.lm2#L195):**

```lm2
sensor\fusion\FusionAhrsGetLinearAcceleration(input_ahrs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [FusionAhrs.c:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-502)

Источник: [FusionAhrs.c:497](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L497) · [FusionAhrs.h:125](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L125)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionAhrsGetLinearAcceleration](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L125)


<a id="method-capi_5e37f6e3b0ff843b"></a>
## `FusionAhrsGetQuaternion`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `const_FusionAhrs_ptr_const` | structure AHRS. |

**Тип результата LMX:** `FusionQuaternion`.

```c
FusionQuaternion FusionAhrsGetQuaternion ( const FusionAhrs * const ahrs )
```

Возвращает кватернион.

**Результат:** Кватернион.

**Форма вызова [`FusionAhrsGetQuaternion`](../sensor.lm2#L170):**

```lm2
sensor\fusion\FusionAhrsGetQuaternion(input_ahrs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [FusionAhrs.c:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-475)

Источник: [FusionAhrs.c:470](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L470) · [FusionAhrs.h:119](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L119)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionAhrsGetQuaternion](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L119)


<a id="method-capi_c67c71481b79fcca"></a>
## `FusionAhrsInitialise`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `FusionAhrs_ptr_const` | structure AHRS. |

```c
void FusionAhrsInitialise ( FusionAhrs * const ahrs )
```

Инициализирует structure AHRS.

**Нативный результат:** `void`.

**Форма вызова [`FusionAhrsInitialise`](../sensor.lm2#L43):**

```lm2
sensor\fusion\FusionAhrsInitialise(input_ahrs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [FusionAhrs.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-69)

Источник: [FusionAhrs.c:65](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L65) · [FusionAhrs.h:103](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L103)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionAhrsInitialise](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L103)


<a id="method-capi_7ff3f79cec07aebb"></a>
## `FusionAhrsRestart`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `FusionAhrs_ptr_const` | structure AHRS. |

```c
void FusionAhrsRestart ( FusionAhrs * const ahrs )
```

Перезапускает алгоритм AHRS.

**Нативный результат:** `void`.

**Форма вызова [`FusionAhrsRestart`](../sensor.lm2#L49):**

```lm2
sensor\fusion\FusionAhrsRestart(input_ahrs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [FusionAhrs.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-117)

Источник: [FusionAhrs.c:113](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L113) · [FusionAhrs.h:109](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L109)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionAhrsRestart](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L109)


<a id="method-capi_f5c7bea81bbc53e6"></a>
## `FusionAhrsSetHeading`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `FusionAhrs_ptr_const` | structure AHRS. |
| `heading` | `const_float` | Направление в градусах. |

```c
void FusionAhrsSetHeading ( FusionAhrs * const ahrs , const float heading )
```

Устанавливает заголовок.

**Нативный результат:** `void`.

**Форма вызова [`FusionAhrsSetHeading`](../sensor.lm2#L628):**

```lm2
sensor\fusion\FusionAhrsSetHeading(input_ahrs input_heading)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [FusionAhrs.c:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-573)

Источник: [FusionAhrs.c:568](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L568) · [FusionAhrs.h:133](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L133)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionAhrsSetHeading](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L133)


<a id="method-capi_9fa27daae68e38bf"></a>
## `FusionAhrsSetQuaternion`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `FusionAhrs_ptr_const` | structure AHRS. |
| `quaternion` | `const_FusionQuaternion` | Кватернион. |

```c
void FusionAhrsSetQuaternion ( FusionAhrs * const ahrs , const FusionQuaternion quaternion )
```

Устанавливает кватернион.

**Нативный результат:** `void`.

**Форма вызова [`FusionAhrsSetQuaternion`](../sensor.lm2#L570):**

```lm2
sensor\fusion\FusionAhrsSetQuaternion(input_ahrs input_quaternion)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [FusionAhrs.c:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-484)

Источник: [FusionAhrs.c:479](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L479) · [FusionAhrs.h:121](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L121)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionAhrsSetQuaternion](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L121)


<a id="method-capi_e44944b8c962200d"></a>
## `FusionAhrsSetSamplePeriod`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `FusionAhrs_ptr_const` | structure AHRS. |
| `samplePeriod` | `const_float` | Период выборки в секундах. |

```c
void FusionAhrsSetSamplePeriod ( FusionAhrs * const ahrs , const float samplePeriod )
```

Устанавливает период выборки. Период выборки должен быть примерно равен текущим настройкам. Эта function предназначена для вызова перед каждым обновлением алгоритма для компенсации ошибок тактовой частоты выборки гироскопа.

**Нативный результат:** `void`.

**Форма вызова [`FusionAhrsSetSamplePeriod`](../sensor.lm2#L640):**

```lm2
sensor\fusion\FusionAhrsSetSamplePeriod(input_ahrs input_samplePeriod)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [FusionAhrs.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-109)

Источник: [FusionAhrs.c:102](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L102) · [FusionAhrs.h:107](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L107)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionAhrsSetSamplePeriod](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L107)


<a id="method-capi_59fca9fc6c8a3e2f"></a>
## `FusionAhrsSetSettings`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `FusionAhrs_ptr_const` | structure AHRS. |
| `settings` | `const_FusionAhrsSettings_ptr_const` | Настройки. |

```c
void FusionAhrsSetSettings ( FusionAhrs * const ahrs , const FusionAhrsSettings * const settings )
```

Устанавливает настройки.

**Нативный результат:** `void`.

**Форма вызова [`FusionAhrsSetSettings`](../sensor.lm2#L558):**

```lm2
sensor\fusion\FusionAhrsSetSettings(input_ahrs input_settings)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [FusionAhrs.c:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-79)

Источник: [FusionAhrs.c:74](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L74) · [FusionAhrs.h:105](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L105)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionAhrsSetSettings](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L105)


<a id="method-capi_78a42c12935d4572"></a>
## `FusionAhrsSkipStartup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `FusionAhrs_ptr_const` | structure AHRS. |

```c
void FusionAhrsSkipStartup ( FusionAhrs * const ahrs )
```

Пропускает запуск. Эта function предназначена для вызова перед первым обновлением алгоритма, когда начальная ориентация уже известна.

**Нативный результат:** `void`.

**Форма вызова [`FusionAhrsSkipStartup`](../sensor.lm2#L56):**

```lm2
sensor\fusion\FusionAhrsSkipStartup(input_ahrs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [FusionAhrs.c:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-142)

Источник: [FusionAhrs.c:137](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L137) · [FusionAhrs.h:111](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L111)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionAhrsSkipStartup](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L111)


<a id="method-capi_1cd9124b3ec908f2"></a>
## `FusionAhrsUpdate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `FusionAhrs_ptr_const` | structure AHRS. |
| `gyroscope` | `const_FusionVector` | Гироскоп в градусах в секунду. |
| `accelerometer` | `const_FusionVector` | Акселерометр в г. |
| `magnetometer` | `const_FusionVector` | Магнитометр в любых калиброванных единицах измерения. |

```c
void FusionAhrsUpdate ( FusionAhrs * const ahrs , const FusionVector gyroscope , const FusionVector accelerometer , const FusionVector magnetometer )
```

Обновляет алгоритм AHRS с использованием гироскопа, акселерометра и магнитометра.

**Нативный результат:** `void`.

**Форма вызова [`FusionAhrsUpdate`](../sensor.lm2#L600):**

```lm2
sensor\fusion\FusionAhrsUpdate(input_ahrs input_gyroscope input_accelerometer input_magnetometer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [FusionAhrs.c:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-155)

Источник: [FusionAhrs.c:147](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L147) · [FusionAhrs.h:113](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L113)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionAhrsUpdate](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L113)


<a id="method-capi_8c2330c4add6a873"></a>
## `FusionAhrsUpdateExternalHeading`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `FusionAhrs_ptr_const` | structure AHRS. |
| `gyroscope` | `const_FusionVector` | Гироскоп в градусах в секунду. |
| `accelerometer` | `const_FusionVector` | Акселерометр в г. |
| `heading` | `const_float` | Направление в градусах. |

```c
void FusionAhrsUpdateExternalHeading ( FusionAhrs * const ahrs , const FusionVector gyroscope , const FusionVector accelerometer , const float heading )
```

Обновляет алгоритм AHRS с использованием гироскопа, акселерометра и внешнего измерения курса.

**Нативный результат:** `void`.

**Форма вызова [`FusionAhrsUpdateExternalHeading`](../sensor.lm2#L616):**

```lm2
sensor\fusion\FusionAhrsUpdateExternalHeading(input_ahrs input_gyroscope input_accelerometer input_heading)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [FusionAhrs.c:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-450)

Источник: [FusionAhrs.c:442](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L442) · [FusionAhrs.h:117](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L117)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionAhrsUpdateExternalHeading](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L117)


<a id="method-capi_54055d5cdb39db85"></a>
## `FusionAhrsUpdateNoMagnetometer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `FusionAhrs_ptr_const` | structure AHRS. |
| `gyroscope` | `const_FusionVector` | Гироскоп в градусах в секунду. |
| `accelerometer` | `const_FusionVector` | Акселерометр в г. |

```c
void FusionAhrsUpdateNoMagnetometer ( FusionAhrs * const ahrs , const FusionVector gyroscope , const FusionVector accelerometer )
```

Обновляет алгоритм AHRS с использованием гироскопа и акселерометра.

**Нативный результат:** `void`.

**Форма вызова [`FusionAhrsUpdateNoMagnetometer`](../sensor.lm2#L584):**

```lm2
sensor\fusion\FusionAhrsUpdateNoMagnetometer(input_ahrs input_gyroscope input_accelerometer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [FusionAhrs.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-433)

Источник: [FusionAhrs.c:427](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L427) · [FusionAhrs.h:115](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L115)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionAhrsUpdateNoMagnetometer](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L115)


<a id="method-capi_b18000eeb1985988"></a>
## `FusionArcSin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const_float` | Ценность. |

**Тип результата LMX:** `float`.

```c
static FUSION_INLINE float FusionArcSin ( const float value )
```

Возвращает арксинус значения. Значения, выходящие за пределы диапазона, фиксируются, чтобы избежать результата NaN.

**Результат:** Арксинус значения.

**Форма вызова [`FusionArcSin`](../sensor.lm2#L534):**

```lm2
sensor\fusion\FusionArcSin(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [FusionMath.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-145)

Источник: [FusionMath.h:139](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L139) · [FusionMath.h:145](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L145)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionArcSin](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L145)


<a id="method-capi_be0112f7c0cc6633"></a>
## `FusionBiasGetOffset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bias` | `const_FusionBias_ptr_const` | structure смещения. |

**Тип результата LMX:** `FusionVector`.

```c
FusionVector FusionBiasGetOffset ( const FusionBias * const bias )
```

Возвращает offset гироскопа.

**Результат:** offset гироскопа в градусах в секунду.

**Форма вызова [`FusionBiasGetOffset`](../sensor.lm2#L227):**

```lm2
sensor\fusion\FusionBiasGetOffset(input_bias)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [FusionBias.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=ru#line-90)

Источник: [FusionBias.c:85](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.c#L85) · [FusionBias.h:53](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L53)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionBiasGetOffset](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L53)


<a id="method-capi_34fbc5f6932b6c23"></a>
## `FusionBiasInitialise`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bias` | `FusionBias_ptr_const` | structure смещения. |

```c
void FusionBiasInitialise ( FusionBias * const bias )
```

Инициализирует structure смещения.

**Нативный результат:** `void`.

**Форма вызова [`FusionBiasInitialise`](../sensor.lm2#L76):**

```lm2
sensor\fusion\FusionBiasInitialise(input_bias)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [FusionBias.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=ru#line-37)

Источник: [FusionBias.c:33](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.c#L33) · [FusionBias.h:47](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L47)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionBiasInitialise](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L47)


<a id="method-capi_9162f777b693ce80"></a>
## `FusionBiasSetOffset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bias` | `FusionBias_ptr_const` | structure смещения. |
| `offset` | `const_FusionVector` | offset гироскопа в градусах в секунду. |

```c
void FusionBiasSetOffset ( FusionBias * const bias , const FusionVector offset )
```

Устанавливает offset гироскопа.

**Нативный результат:** `void`.

**Форма вызова [`FusionBiasSetOffset`](../sensor.lm2#L679):**

```lm2
sensor\fusion\FusionBiasSetOffset(input_bias input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [FusionBias.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=ru#line-99)

Источник: [FusionBias.c:94](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.c#L94) · [FusionBias.h:55](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L55)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionBiasSetOffset](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L55)


<a id="method-capi_dbfb7945985828c5"></a>
## `FusionBiasSetSettings`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bias` | `FusionBias_ptr_const` | structure смещения. |
| `settings` | `const_FusionBiasSettings_ptr_const` | Настройки. |

```c
void FusionBiasSetSettings ( FusionBias * const bias , const FusionBiasSettings * const settings )
```

Устанавливает настройки.

**Нативный результат:** `void`.

**Форма вызова [`FusionBiasSetSettings`](../sensor.lm2#L667):**

```lm2
sensor\fusion\FusionBiasSetSettings(input_bias input_settings)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [FusionBias.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=ru#line-48)

Источник: [FusionBias.c:43](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.c#L43) · [FusionBias.h:49](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L49)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionBiasSetSettings](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L49)


<a id="method-capi_59c9f5d3e31cdfd0"></a>
## `FusionBiasUpdate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bias` | `FusionBias_ptr_const` | structure смещения. |
| `gyroscope` | `FusionVector` | Гироскоп в градусах в секунду. |

**Тип результата LMX:** `FusionVector`.

```c
FusionVector FusionBiasUpdate ( FusionBias * const bias , FusionVector gyroscope )
```

Обновляет алгоритм offset и возвращает гироскоп с коррекцией offset. Эту function необходимо вызывать для каждой выборки гироскопа с настроенной частотой выборки.

**Результат:** Гироскоп с поправкой на offset в градусах в секунду.

**Форма вызова [`FusionBiasUpdate`](../sensor.lm2#L655):**

```lm2
sensor\fusion\FusionBiasUpdate(input_bias input_gyroscope)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [FusionBias.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=ru#line-62)

Источник: [FusionBias.c:54](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.c#L54) · [FusionBias.h:51](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L51)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionBiasUpdate](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L51)


<a id="method-capi_6a728d8d6d52e9bc"></a>
## `FusionCompass`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `accelerometer` | `const_FusionVector` | Акселерометр в любых калиброванных единицах измерения. |
| `magnetometer` | `const_FusionVector` | Магнитометр в любых калиброванных единицах измерения. |
| `convention` | `const_FusionConvention` | Соглашение о земных осях. |

**Тип результата LMX:** `float`.

```c
float FusionCompass ( const FusionVector accelerometer , const FusionVector magnetometer , const FusionConvention convention )
```

Вычисляет магнитный курс.

**Результат:** Магнитный курс в градусах.

**Форма вызова [`FusionCompass`](../sensor.lm2#L799):**

```lm2
sensor\fusion\FusionCompass(input_accelerometer input_magnetometer input_convention)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [FusionCompass.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionCompass.c&lang=ru#line-23)

Источник: [FusionCompass.c:16](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionCompass.c#L16) · [FusionCompass.h:19](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionCompass.h#L19)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion](https://github.com/xioTechnologies/Fusion)


<a id="method-capi_05764c99e17b0f39"></a>
## `FusionConventionToString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `convention` | `const_FusionConvention` | Соглашение о земных осях. |

**Тип результата LMX:** `const_char_ptr`.

```c
const char * FusionConventionToString ( const FusionConvention convention )
```

Возвращает строковое представление соглашения о земных осях.

**Результат:** Строковое представление соглашения о земных осях.

**Форма вызова [`FusionConventionToString`](../sensor.lm2#L249):**

```lm2
sensor\fusion\FusionConventionToString(input_convention)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [FusionConvention.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionConvention.c&lang=ru#line-20)

Источник: [FusionConvention.c:15](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionConvention.c#L15) · [FusionConvention.h:26](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionConvention.h#L26)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion](https://github.com/xioTechnologies/Fusion)


<a id="method-capi_dfee8ba25a523c7d"></a>
## `FusionDegreesToRadians`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `degrees` | `const_float` | Степени. |

**Тип результата LMX:** `float`.

```c
static FUSION_INLINE float FusionDegreesToRadians ( const float degrees )
```

Преобразует градусы в радианы.

**Результат:** Радиан.

**Пример LMX:**

```lm2
sensor\fusion\FusionDegreesToRadians(180.0)
```

Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 3.141592653589793. Пример не запускался (NOT_RUN).

**Форма вызова [`FusionDegreesToRadians`](../sensor.lm2#L512):**

```lm2
sensor\fusion\FusionDegreesToRadians(input_degrees)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [FusionMath.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-123)

Источник: [FusionMath.h:118](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L118) · [FusionMath.h:123](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L123)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionDegreesToRadians](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L123)


<a id="method-capi_ec8de1bb8135359f"></a>
## `FusionFastInverseSqrt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `const_float` | Операнд. |

**Тип результата LMX:** `float`.

```c
static FUSION_INLINE float FusionFastInverseSqrt ( const float x )
```

Вычисляет обратную величину квадратного корня. См. https://pizer.wordpress.com/2008/10/12/fast-inverse-square-root/.

**Результат:** Обратная величина квадратному корню из x.

**Форма вызова [`FusionFastInverseSqrt`](../sensor.lm2#L546):**

```lm2
sensor\fusion\FusionFastInverseSqrt(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [FusionMath.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-166)

Источник: [FusionMath.h:160](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L160) · [FusionMath.h:166](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L166)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionFastInverseSqrt](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L166)


<a id="method-capi_759132bf635fd23f"></a>
## `FusionMatrixMultiply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `const_FusionMatrix` | Матрица. |
| `v` | `const_FusionVector` | Вектор. |

**Тип результата LMX:** `FusionVector`.

```c
static FUSION_INLINE FusionVector FusionMatrixMultiply ( const FusionMatrix m , const FusionVector v )
```

Возвращает произведение матрицы и вектора: M * v.

**Результат:** Умножение матрицы и вектора.

**Форма вызова [`FusionMatrixMultiply`](../sensor.lm2#L693):**

```lm2
sensor\fusion\FusionMatrixMultiply(input_m input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [FusionMath.h:512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-512)

Источник: [FusionMath.h:506](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L506) · [FusionMath.h:512](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L512)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionMatrixMultiply](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L512)


<a id="method-capi_4d7830d7412f265f"></a>
## `FusionMatrixScale`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `const_FusionMatrix` | Матрица. |
| `s` | `const_float` | Скаляр. |

**Тип результата LMX:** `FusionMatrix`.

```c
static FUSION_INLINE FusionMatrix FusionMatrixScale ( const FusionMatrix m , const float s )
```

Возвращает масштабированную матрицу.

**Результат:** Масштабированная матрица.

**Форма вызова [`FusionMatrixScale`](../sensor.lm2#L707):**

```lm2
sensor\fusion\FusionMatrixScale(input_m input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [FusionMath.h:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-489)

Источник: [FusionMath.h:483](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L483) · [FusionMath.h:489](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L489)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionMatrixScale](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L489)


<a id="method-capi_aa61c5d1e387690f"></a>
## `FusionModelInertial`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uncalibrated` | `const_FusionVector` | Некалиброванный гироскоп или акселерометр. |
| `misalignment` | `const_FusionMatrix` | Матрица смещения. |
| `sensitivity` | `const_FusionVector` | Чувствительность. |
| `offset` | `const_FusionVector` | offset. |

**Тип результата LMX:** `FusionVector`.

```c
static FUSION_INLINE FusionVector FusionModelInertial ( const FusionVector uncalibrated , const FusionMatrix misalignment , const FusionVector sensitivity , const FusionVector offset )
```

Модель датчика гироскопа и акселерометра.

**Результат:** Калиброванный гироскоп или акселерометр.

**Форма вызова [`FusionModelInertial`](../sensor.lm2#L769):**

```lm2
sensor\fusion\FusionModelInertial(input_uncalibrated input_misalignment input_sensitivity input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [FusionModel.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionModel.h&lang=ru#line-27)

Источник: [FusionModel.h:19](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionModel.h#L19) · [FusionModel.h:27](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionModel.h#L27)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion](https://github.com/xioTechnologies/Fusion)


<a id="method-capi_4771c47c4edbc4f7"></a>
## `FusionModelMagnetic`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uncalibrated` | `const_FusionVector` | Некалиброванный магнитометр. |
| `softIronMatrix` | `const_FusionMatrix` | Матрица из мягкого железа. |
| `hardIronOffset` | `const_FusionVector` | Твердый офсет. |

**Тип результата LMX:** `FusionVector`.

```c
static FUSION_INLINE FusionVector FusionModelMagnetic ( const FusionVector uncalibrated , const FusionMatrix softIronMatrix , const FusionVector hardIronOffset )
```

Модель датчика магнитометра.

**Результат:** Калиброванный магнитометр.

**Форма вызова [`FusionModelMagnetic`](../sensor.lm2#L751):**

```lm2
sensor\fusion\FusionModelMagnetic(input_uncalibrated input_softIronMatrix input_hardIronOffset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [FusionModel.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionModel.h&lang=ru#line-38)

Источник: [FusionModel.h:31](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionModel.h#L31) · [FusionModel.h:38](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionModel.h#L38)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion](https://github.com/xioTechnologies/Fusion)


<a id="method-capi_b4c472f1e46a1b36"></a>
## `FusionQuaternionAdd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const_FusionQuaternion` | Кватернион а. |
| `b` | `const_FusionQuaternion` | Кватернион б. |

**Тип результата LMX:** `FusionQuaternion`.

```c
static FUSION_INLINE FusionQuaternion FusionQuaternionAdd ( const FusionQuaternion a , const FusionQuaternion b )
```

Возвращает сумму двух кватернионов.

**Результат:** Сумма двух кватернионов.

**Форма вызова [`FusionQuaternionAdd`](../sensor.lm2#L283):**

```lm2
sensor\fusion\FusionQuaternionAdd(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [FusionMath.h:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-347)

Источник: [FusionMath.h:341](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L341) · [FusionMath.h:347](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L347)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionQuaternionAdd](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L347)


<a id="method-capi_72c8501d62a919ac"></a>
## `FusionQuaternionHadamard`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const_FusionQuaternion` | Кватернион а. |
| `b` | `const_FusionQuaternion` | Кватернион б. |

**Тип результата LMX:** `FusionQuaternion`.

```c
static FUSION_INLINE FusionQuaternion FusionQuaternionHadamard ( const FusionQuaternion a , const FusionQuaternion b )
```

Возвращает произведение Адамара (поэлементное).

**Результат:** Произведение Адамара (поэлементное).

**Форма вызова [`FusionQuaternionHadamard`](../sensor.lm2#L291):**

```lm2
sensor\fusion\FusionQuaternionHadamard(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [FusionMath.h:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-392)

Источник: [FusionMath.h:386](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L386) · [FusionMath.h:392](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L392)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionQuaternionHadamard](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L392)


<a id="method-capi_201b67b38aa81548"></a>
## `FusionQuaternionNorm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `const_FusionQuaternion` | Кватернион. |

**Тип результата LMX:** `float`.

```c
static FUSION_INLINE float FusionQuaternionNorm ( const FusionQuaternion q )
```

Возвращает норму кватерниона.

**Результат:** Кватернионная норма.

**Форма вызова [`FusionQuaternionNorm`](../sensor.lm2#L343):**

```lm2
sensor\fusion\FusionQuaternionNorm(input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [FusionMath.h:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-463)

Источник: [FusionMath.h:458](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L458) · [FusionMath.h:463](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L463)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionQuaternionNorm](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L463)


<a id="method-capi_75befd6da64c69ed"></a>
## `FusionQuaternionNormSquared`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `const_FusionQuaternion` | Кватернион. |

**Тип результата LMX:** `float`.

```c
static FUSION_INLINE float FusionQuaternionNormSquared ( const FusionQuaternion q )
```

Возвращает квадрат нормы кватерниона.

**Результат:** Норма кватерниона в квадрате.

**Форма вызова [`FusionQuaternionNormSquared`](../sensor.lm2#L350):**

```lm2
sensor\fusion\FusionQuaternionNormSquared(input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [FusionMath.h:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-454)

Источник: [FusionMath.h:449](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L449) · [FusionMath.h:454](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L454)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionQuaternionNormSquared](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L454)


<a id="method-capi_57cacfb8e74f78b1"></a>
## `FusionQuaternionNormalise`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `const_FusionQuaternion` | Кватернион. |

**Тип результата LMX:** `FusionQuaternion`.

```c
static FUSION_INLINE FusionQuaternion FusionQuaternionNormalise ( const FusionQuaternion q )
```

Возвращает нормализованный кватернион.

**Результат:** Нормализованный кватернион.

**Форма вызова [`FusionQuaternionNormalise`](../sensor.lm2#L332):**

```lm2
sensor\fusion\FusionQuaternionNormalise(input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [FusionMath.h:472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-472)

Источник: [FusionMath.h:467](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L467) · [FusionMath.h:472](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L472)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionQuaternionNormalise](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L472)


<a id="method-capi_6ae9c3e734513099"></a>
## `FusionQuaternionProduct`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const_FusionQuaternion` | Кватернион а. |
| `b` | `const_FusionQuaternion` | Кватернион б. |

**Тип результата LMX:** `FusionQuaternion`.

```c
static FUSION_INLINE FusionQuaternion FusionQuaternionProduct ( const FusionQuaternion a , const FusionQuaternion b )
```

Возвращает произведение кватернионов: a * b.

**Результат:** Кватернионное произведение.

**Форма вызова [`FusionQuaternionProduct`](../sensor.lm2#L299):**

```lm2
sensor\fusion\FusionQuaternionProduct(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [FusionMath.h:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-410)

Источник: [FusionMath.h:404](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L404) · [FusionMath.h:410](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L410)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionQuaternionProduct](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L410)


<a id="method-capi_9555842eeb11ffbf"></a>
## `FusionQuaternionScale`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `const_FusionQuaternion` | Кватернион. |
| `s` | `const_float` | Скаляр. |

**Тип результата LMX:** `FusionQuaternion`.

```c
static FUSION_INLINE FusionQuaternion FusionQuaternionScale ( const FusionQuaternion q , const float s )
```

Возвращает масштабированный кватернион.

**Результат:** Масштабированный кватернион.

**Форма вызова [`FusionQuaternionScale`](../sensor.lm2#L735):**

```lm2
sensor\fusion\FusionQuaternionScale(input_q input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [FusionMath.h:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-365)

Источник: [FusionMath.h:359](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L359) · [FusionMath.h:365](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L365)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionQuaternionScale](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L365)


<a id="method-capi_2cf6f6c42310e9ac"></a>
## `FusionQuaternionSum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `const_FusionQuaternion` | Кватернион. |

**Тип результата LMX:** `float`.

```c
static FUSION_INLINE float FusionQuaternionSum ( const FusionQuaternion q )
```

Возвращает сумму элементов.

**Результат:** Сумма элементов.

**Форма вызова [`FusionQuaternionSum`](../sensor.lm2#L357):**

```lm2
sensor\fusion\FusionQuaternionSum(input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [FusionMath.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-382)

Источник: [FusionMath.h:377](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L377) · [FusionMath.h:382](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L382)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionQuaternionSum](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L382)


<a id="method-capi_03c4e193bdcaf6ff"></a>
## `FusionQuaternionToEuler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `const_FusionQuaternion` | Кватернион. |

**Тип результата LMX:** `FusionEuler`.

```c
static FUSION_INLINE FusionEuler FusionQuaternionToEuler ( const FusionQuaternion q )
```

Преобразует кватернион в углы Эйлера.

Кватернионы и последовательности вращения Джека Б. Койперса, ISBN 0-691-10298-8,
, страница 168.

**Результат:** Углы Эйлера.

**Форма вызова [`FusionQuaternionToEuler`](../sensor.lm2#L310):**

```lm2
sensor\fusion\FusionQuaternionToEuler(input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [FusionMath.h:571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-571)

Источник: [FusionMath.h:562](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L562) · [FusionMath.h:571](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L571)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionQuaternionToEuler](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L571)


<a id="method-capi_e0e0ed3c0b0faf65"></a>
## `FusionQuaternionToMatrix`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `const_FusionQuaternion` | Кватернион. |

**Тип результата LMX:** `FusionMatrix`.

```c
static FUSION_INLINE FusionMatrix FusionQuaternionToMatrix ( const FusionQuaternion q )
```

Преобразует кватернион в матрицу вращения.

Кватернионы и последовательности вращения Джека Б. Койперса, ISBN 0-691-10298-8,
, страница 168. Матрица представляет собой транспонирование той, что показана в книге.

**Результат:** Матрица вращения.

**Форма вызова [`FusionQuaternionToMatrix`](../sensor.lm2#L321):**

```lm2
sensor\fusion\FusionQuaternionToMatrix(input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [FusionMath.h:539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-539)

Источник: [FusionMath.h:530](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L530) · [FusionMath.h:539](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L539)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionQuaternionToMatrix](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L539)


<a id="method-capi_be35048c3fefb59e"></a>
## `FusionQuaternionVectorProduct`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `const_FusionQuaternion` | Кватернион. |
| `v` | `const_FusionVector` | Вектор. |

**Тип результата LMX:** `FusionQuaternion`.

```c
static FUSION_INLINE FusionQuaternion FusionQuaternionVectorProduct ( const FusionQuaternion q , const FusionVector v )
```

Возвращает произведение кватерниона на вектор: q * v. Вектор рассматривается как кватернион с w = 0.

**Результат:** Кватернионно-векторное произведение.

**Форма вызова [`FusionQuaternionVectorProduct`](../sensor.lm2#L721):**

```lm2
sensor\fusion\FusionQuaternionVectorProduct(input_q input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [FusionMath.h:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-433)

Источник: [FusionMath.h:426](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L426) · [FusionMath.h:433](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L433)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionQuaternionVectorProduct](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L433)


<a id="method-capi_35c7a1c25d1d4f6d"></a>
## `FusionRadiansToDegrees`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `radians` | `const_float` | Радиан. |

**Тип результата LMX:** `float`.

```c
static FUSION_INLINE float FusionRadiansToDegrees ( const float radians )
```

Преобразует радианы в градусы.

**Результат:** Степени.

**Форма вызова [`FusionRadiansToDegrees`](../sensor.lm2#L523):**

```lm2
sensor\fusion\FusionRadiansToDegrees(input_radians)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [FusionMath.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-132)

Источник: [FusionMath.h:127](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L127) · [FusionMath.h:132](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L132)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionRadiansToDegrees](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L132)


<a id="method-capi_2f13d24f58d1e3fa"></a>
## `FusionRemap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sensor` | `const_FusionVector` | Датчик. |
| `alignment` | `const_FusionRemapAlignment` | alignment. |

**Тип результата LMX:** `FusionVector`.

```c
static FUSION_INLINE FusionVector FusionRemap ( const FusionVector sensor , const FusionRemapAlignment alignment )
```

Переназначает оси датчика на каркас тела.

**Результат:** Датчик переназначен на корпус кузова.

**Форма вызова [`FusionRemap`](../sensor.lm2#L783):**

```lm2
sensor\fusion\FusionRemap(input_sensor input_alignment)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [FusionRemap.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionRemap.h&lang=ru#line-66)

Источник: [FusionRemap.h:60](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionRemap.h#L60) · [FusionRemap.h:66](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionRemap.h#L66)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion](https://github.com/xioTechnologies/Fusion)


<a id="method-capi_6b842cf432c65c1e"></a>
## `FusionRemapAlignmentToString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `alignment` | `const_FusionRemapAlignment` | alignment. |

**Тип результата LMX:** `const_char_ptr`.

```c
const char * FusionRemapAlignmentToString ( const FusionRemapAlignment alignment )
```

Возвращает строковое представление alignment.

**Результат:** Строковое представление alignment.

**Форма вызова [`FusionRemapAlignmentToString`](../sensor.lm2#L379):**

```lm2
sensor\fusion\FusionRemapAlignmentToString(input_alignment)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [FusionRemap.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionRemap.c&lang=ru#line-20)

Источник: [FusionRemap.c:15](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionRemap.c#L15) · [FusionRemap.h:55](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionRemap.h#L55)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion](https://github.com/xioTechnologies/Fusion)


<a id="method-capi_c7ea014fad2437f9"></a>
## `FusionVectorAdd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const_FusionVector` | Вектор а. |
| `b` | `const_FusionVector` | Вектор б. |

**Тип результата LMX:** `FusionVector`.

```c
static FUSION_INLINE FusionVector FusionVectorAdd ( const FusionVector a , const FusionVector b )
```

Возвращает сумму двух векторов.

**Результат:** Сумма двух векторов.

**Форма вызова [`FusionVectorAdd`](../sensor.lm2#L403):**

```lm2
sensor\fusion\FusionVectorAdd(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [FusionMath.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-209)

Источник: [FusionMath.h:203](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L203) · [FusionMath.h:209](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L209)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionVectorAdd](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L209)


<a id="method-capi_7889087a92396a4d"></a>
## `FusionVectorCross`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const_FusionVector` | Вектор а. |
| `b` | `const_FusionVector` | Вектор б. |

**Тип результата LMX:** `FusionVector`.

```c
static FUSION_INLINE FusionVector FusionVectorCross ( const FusionVector a , const FusionVector b )
```

Возвращает векторное произведение: крест b.

**Результат:** Перекрестное произведение.

**Форма вызова [`FusionVectorCross`](../sensor.lm2#L411):**

```lm2
sensor\fusion\FusionVectorCross(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [FusionMath.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-286)

Источник: [FusionMath.h:280](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L280) · [FusionMath.h:286](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L286)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionVectorCross](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L286)


<a id="method-capi_b6b28cbf2b9567e5"></a>
## `FusionVectorDot`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const_FusionVector` | Вектор а. |
| `b` | `const_FusionVector` | Вектор б. |

**Тип результата LMX:** `float`.

```c
static FUSION_INLINE float FusionVectorDot ( const FusionVector a , const FusionVector b )
```

Возвращает скалярное произведение.

**Результат:** Точечное произведение.

**Форма вызова [`FusionVectorDot`](../sensor.lm2#L440):**

```lm2
sensor\fusion\FusionVectorDot(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [FusionMath.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-303)

Источник: [FusionMath.h:297](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L297) · [FusionMath.h:303](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L303)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionVectorDot](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L303)


<a id="method-capi_44f740c921eef6bc"></a>
## `FusionVectorEqual`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const_FusionVector` | Вектор а. |
| `b` | `const_FusionVector` | Вектор б. |

**Тип результата LMX:** `native_bool`.

```c
static FUSION_INLINE bool FusionVectorEqual ( const FusionVector a , const FusionVector b )
```

Возвращает true, если векторы равны.

**Результат:** Верно, если векторы равны.

**Форма вызова [`FusionVectorEqual`](../sensor.lm2#L453):**

```lm2
sensor\fusion\FusionVectorEqual(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [FusionMath.h:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-197)

Источник: [FusionMath.h:191](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L191) · [FusionMath.h:197](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L197)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionVectorEqual](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L197)


<a id="method-capi_20d9d586701c5734"></a>
## `FusionVectorHadamard`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const_FusionVector` | Вектор а. |
| `b` | `const_FusionVector` | Вектор б. |

**Тип результата LMX:** `FusionVector`.

```c
static FUSION_INLINE FusionVector FusionVectorHadamard ( const FusionVector a , const FusionVector b )
```

Возвращает произведение Адамара (поэлементное).

**Результат:** Произведение Адамара (поэлементное).

**Форма вызова [`FusionVectorHadamard`](../sensor.lm2#L419):**

```lm2
sensor\fusion\FusionVectorHadamard(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [FusionMath.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-269)

Источник: [FusionMath.h:263](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L263) · [FusionMath.h:269](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L269)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionVectorHadamard](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L269)


<a id="method-capi_dae2363464d74ddf"></a>
## `FusionVectorIsZero`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `const_FusionVector` | Вектор. |

**Тип результата LMX:** `native_bool`.

```c
static FUSION_INLINE bool FusionVectorIsZero ( const FusionVector v )
```

Возвращает true, если вектор равен нулю.

**Результат:** Истинно, если вектор равен нулю.

**Форма вызова [`FusionVectorIsZero`](../sensor.lm2#L500):**

```lm2
sensor\fusion\FusionVectorIsZero(input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [FusionMath.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-187)

Источник: [FusionMath.h:182](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L182) · [FusionMath.h:187](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L187)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionVectorIsZero](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L187)


<a id="method-capi_a9bea39014c06d51"></a>
## `FusionVectorNorm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `const_FusionVector` | Вектор. |

**Тип результата LMX:** `float`.

```c
static FUSION_INLINE float FusionVectorNorm ( const FusionVector v )
```

Возвращает величину вектора.

**Результат:** Величина вектора.

**Форма вызова [`FusionVectorNorm`](../sensor.lm2#L475):**

```lm2
sensor\fusion\FusionVectorNorm(input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [FusionMath.h:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-321)

Источник: [FusionMath.h:316](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L316) · [FusionMath.h:321](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L321)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionVectorNorm](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L321)


<a id="method-capi_a94df8d27e4f179c"></a>
## `FusionVectorNormSquared`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `const_FusionVector` | Вектор. |

**Тип результата LMX:** `float`.

```c
static FUSION_INLINE float FusionVectorNormSquared ( const FusionVector v )
```

Возвращает квадрат величины вектора.

**Результат:** Величина вектора в квадрате.

**Форма вызова [`FusionVectorNormSquared`](../sensor.lm2#L482):**

```lm2
sensor\fusion\FusionVectorNormSquared(input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [FusionMath.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-312)

Источник: [FusionMath.h:307](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L307) · [FusionMath.h:312](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L312)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionVectorNormSquared](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L312)


<a id="method-capi_0b84d7006acb1d6e"></a>
## `FusionVectorNormalise`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `const_FusionVector` | Вектор. |

**Тип результата LMX:** `FusionVector`.

```c
static FUSION_INLINE FusionVector FusionVectorNormalise ( const FusionVector v )
```

Возвращает нормализованный вектор.

**Результат:** Нормализованный вектор.

**Форма вызова [`FusionVectorNormalise`](../sensor.lm2#L464):**

```lm2
sensor\fusion\FusionVectorNormalise(input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [FusionMath.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-330)

Источник: [FusionMath.h:325](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L325) · [FusionMath.h:330](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L330)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionVectorNormalise](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L330)


<a id="method-capi_be8af8241c0f719e"></a>
## `FusionVectorScale`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `const_FusionVector` | Вектор. |
| `s` | `const_float` | Скаляр. |

**Тип результата LMX:** `FusionVector`.

```c
static FUSION_INLINE FusionVector FusionVectorScale ( const FusionVector v , const float s )
```

Возвращает масштабированный вектор.

**Результат:** Масштабированный вектор.

**Форма вызова [`FusionVectorScale`](../sensor.lm2#L813):**

```lm2
sensor\fusion\FusionVectorScale(input_v input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [FusionMath.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-243)

Источник: [FusionMath.h:237](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L237) · [FusionMath.h:243](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L243)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionVectorScale](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L243)


<a id="method-capi_76a3850b6af6b646"></a>
## `FusionVectorSubtract`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const_FusionVector` | Вектор а. |
| `b` | `const_FusionVector` | Вектор б. |

**Тип результата LMX:** `FusionVector`.

```c
static FUSION_INLINE FusionVector FusionVectorSubtract ( const FusionVector a , const FusionVector b )
```

Возвращает вычитание двух векторов: a - b.

**Результат:** Вычитание двух векторов.

**Форма вызова [`FusionVectorSubtract`](../sensor.lm2#L427):**

```lm2
sensor\fusion\FusionVectorSubtract(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [FusionMath.h:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-226)

Источник: [FusionMath.h:220](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L220) · [FusionMath.h:226](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L226)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionVectorSubtract](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L226)


<a id="method-capi_c46b4c0d52f40eed"></a>
## `FusionVectorSum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `const_FusionVector` | Вектор. |

**Тип результата LMX:** `float`.

```c
static FUSION_INLINE float FusionVectorSum ( const FusionVector v )
```

Возвращает сумму элементов.

**Результат:** Сумма элементов.

**Форма вызова [`FusionVectorSum`](../sensor.lm2#L489):**

```lm2
sensor\fusion\FusionVectorSum(input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [FusionMath.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-259)

Источник: [FusionMath.h:254](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L254) · [FusionMath.h:259](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L259)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionVectorSum](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L259)
