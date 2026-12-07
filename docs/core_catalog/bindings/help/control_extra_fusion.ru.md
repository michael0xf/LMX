# control_extra:fusion — справка по методам

Закреплённая версия исходников: `snapshot a8d7224f36a0`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_42ea576fdd179681"></a>
## `FusionAhrsGetEarthAcceleration`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `c.lmx_control_extra_fusion_readonly_FusionAhrs_const_965ee85089` | structure AHRS. |

```c
FusionVector FusionAhrsGetEarthAcceleration ( const FusionAhrs * const ahrs )
```

Возвращает ускорение земли.

**Результат:** Ускорение Земли в g.

**Форма вызова [`FusionAhrsGetEarthAcceleration`](../sensor.lm2#L81):**

```lm2
sensor\fusion\FusionAhrsGetEarthAcceleration(input_ahrs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionAhrs.c:506](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L506) · [FusionAhrs.h:127](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L127)


<a id="method-capi_8e43735e0344f0a3"></a>
## `FusionAhrsGetFlags`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `c.lmx_control_extra_fusion_readonly_FusionAhrs_const_965ee85089` | structure AHRS. |

```c
FusionAhrsFlags FusionAhrsGetFlags ( const FusionAhrs * const ahrs )
```

Возвращает flag.

**Результат:** flag.

**Форма вызова [`FusionAhrsGetFlags`](../sensor.lm2#L48):**

```lm2
sensor\fusion\FusionAhrsGetFlags(input_ahrs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionAhrs.c:553](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L553) · [FusionAhrs.h:131](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L131)


<a id="method-capi_be1318cb7cc1a833"></a>
## `FusionAhrsGetGravity`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `c.lmx_control_extra_fusion_readonly_FusionAhrs_const_965ee85089` | structure AHRS. |

```c
FusionVector FusionAhrsGetGravity ( const FusionAhrs * const ahrs )
```

Возвращает направление силы тяжести.

**Результат:** Направление силы тяжести как единичный вектор.

**Форма вызова [`FusionAhrsGetGravity`](../sensor.lm2#L88):**

```lm2
sensor\fusion\FusionAhrsGetGravity(input_ahrs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionAhrs.c:488](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L488) · [FusionAhrs.h:123](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L123)


<a id="method-capi_31623832b395a578"></a>
## `FusionAhrsGetInternalStates`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `c.lmx_control_extra_fusion_readonly_FusionAhrs_const_965ee85089` | structure AHRS. |

```c
FusionAhrsInternalStates FusionAhrsGetInternalStates ( const FusionAhrs * const ahrs )
```

Возвращает внутренние состояния.

**Результат:** Внутренние состояния.

**Форма вызова [`FusionAhrsGetInternalStates`](../sensor.lm2#L59):**

```lm2
sensor\fusion\FusionAhrsGetInternalStates(input_ahrs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionAhrs.c:536](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L536) · [FusionAhrs.h:129](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L129)


<a id="method-capi_3271a64aea65db7a"></a>
## `FusionAhrsGetLinearAcceleration`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `c.lmx_control_extra_fusion_readonly_FusionAhrs_const_965ee85089` | structure AHRS. |

```c
FusionVector FusionAhrsGetLinearAcceleration ( const FusionAhrs * const ahrs )
```

Возвращает линейное ускорение.

**Результат:** Линейное ускорение в g.

**Форма вызова [`FusionAhrsGetLinearAcceleration`](../sensor.lm2#L95):**

```lm2
sensor\fusion\FusionAhrsGetLinearAcceleration(input_ahrs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionAhrs.c:497](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L497) · [FusionAhrs.h:125](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L125)


<a id="method-capi_5e37f6e3b0ff843b"></a>
## `FusionAhrsGetQuaternion`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `c.lmx_control_extra_fusion_readonly_FusionAhrs_const_965ee85089` | structure AHRS. |

```c
FusionQuaternion FusionAhrsGetQuaternion ( const FusionAhrs * const ahrs )
```

Возвращает кватернион.

**Результат:** Кватернион.

**Форма вызова [`FusionAhrsGetQuaternion`](../sensor.lm2#L70):**

```lm2
sensor\fusion\FusionAhrsGetQuaternion(input_ahrs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionAhrs.c:470](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L470) · [FusionAhrs.h:119](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L119)


<a id="method-capi_c67c71481b79fcca"></a>
## `FusionAhrsInitialise`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `c.lmx_control_extra_fusion_FusionAhrs_const_54b6221583` | structure AHRS. |

```c
void FusionAhrsInitialise ( FusionAhrs * const ahrs )
```

Инициализирует structure AHRS.

**Native result:** `void`.

**Форма вызова [`FusionAhrsInitialise`](../sensor.lm2#L13):**

```lm2
sensor\fusion\FusionAhrsInitialise(input_ahrs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionAhrs.c:65](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L65) · [FusionAhrs.h:103](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L103)


<a id="method-capi_7ff3f79cec07aebb"></a>
## `FusionAhrsRestart`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `c.lmx_control_extra_fusion_FusionAhrs_const_54b6221583` | structure AHRS. |

```c
void FusionAhrsRestart ( FusionAhrs * const ahrs )
```

Перезапускает алгоритм AHRS.

**Native result:** `void`.

**Форма вызова [`FusionAhrsRestart`](../sensor.lm2#L19):**

```lm2
sensor\fusion\FusionAhrsRestart(input_ahrs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionAhrs.c:113](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L113) · [FusionAhrs.h:109](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L109)


<a id="method-capi_f5c7bea81bbc53e6"></a>
## `FusionAhrsSetHeading`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `c.lmx_control_extra_fusion_FusionAhrs_const_54b6221583` | structure AHRS. |
| `heading` | `c.lmx_control_extra_fusion_readonly_float_b970c677c6` | Направление в градусах. |

```c
void FusionAhrsSetHeading ( FusionAhrs * const ahrs , const float heading )
```

Устанавливает заголовок.

**Native result:** `void`.

**Форма вызова [`FusionAhrsSetHeading`](../sensor.lm2#L446):**

```lm2
sensor\fusion\FusionAhrsSetHeading(input_ahrs input_heading)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionAhrs.c:568](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L568) · [FusionAhrs.h:133](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L133)


<a id="method-capi_9fa27daae68e38bf"></a>
## `FusionAhrsSetQuaternion`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `c.lmx_control_extra_fusion_FusionAhrs_const_54b6221583` | structure AHRS. |
| `quaternion` | `c.lmx_control_extra_fusion_readonly_FusionQuaternion_7b04eec882` | Кватернион. |

```c
void FusionAhrsSetQuaternion ( FusionAhrs * const ahrs , const FusionQuaternion quaternion )
```

Устанавливает кватернион.

**Native result:** `void`.

**Форма вызова [`FusionAhrsSetQuaternion`](../sensor.lm2#L470):**

```lm2
sensor\fusion\FusionAhrsSetQuaternion(input_ahrs input_quaternion)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionAhrs.c:479](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L479) · [FusionAhrs.h:121](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L121)


<a id="method-capi_e44944b8c962200d"></a>
## `FusionAhrsSetSamplePeriod`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `c.lmx_control_extra_fusion_FusionAhrs_const_54b6221583` | structure AHRS. |
| `samplePeriod` | `c.lmx_control_extra_fusion_readonly_float_b970c677c6` | Период выборки в секундах. |

```c
void FusionAhrsSetSamplePeriod ( FusionAhrs * const ahrs , const float samplePeriod )
```

Устанавливает период выборки. Период выборки должен быть примерно равен текущим настройкам. Эта function предназначена для вызова перед каждым обновлением алгоритма для компенсации ошибок тактовой частоты выборки гироскопа.

**Native result:** `void`.

**Форма вызова [`FusionAhrsSetSamplePeriod`](../sensor.lm2#L458):**

```lm2
sensor\fusion\FusionAhrsSetSamplePeriod(input_ahrs input_samplePeriod)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionAhrs.c:102](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L102) · [FusionAhrs.h:107](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L107)


<a id="method-capi_59fca9fc6c8a3e2f"></a>
## `FusionAhrsSetSettings`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `c.lmx_control_extra_fusion_FusionAhrs_const_54b6221583` | structure AHRS. |
| `settings` | `c.lmx_control_extra_fusion_readonly_FusionAhrsSettings_const_71a079b46e` | Настройки. |

```c
void FusionAhrsSetSettings ( FusionAhrs * const ahrs , const FusionAhrsSettings * const settings )
```

Устанавливает настройки.

**Native result:** `void`.

**Форма вызова [`FusionAhrsSetSettings`](../sensor.lm2#L388):**

```lm2
sensor\fusion\FusionAhrsSetSettings(input_ahrs input_settings)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionAhrs.c:74](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L74) · [FusionAhrs.h:105](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L105)


<a id="method-capi_78a42c12935d4572"></a>
## `FusionAhrsSkipStartup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `c.lmx_control_extra_fusion_FusionAhrs_const_54b6221583` | structure AHRS. |

```c
void FusionAhrsSkipStartup ( FusionAhrs * const ahrs )
```

Пропускает запуск. Эта function предназначена для вызова перед первым обновлением алгоритма, когда начальная ориентация уже известна.

**Native result:** `void`.

**Форма вызова [`FusionAhrsSkipStartup`](../sensor.lm2#L26):**

```lm2
sensor\fusion\FusionAhrsSkipStartup(input_ahrs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionAhrs.c:137](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L137) · [FusionAhrs.h:111](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L111)


<a id="method-capi_1cd9124b3ec908f2"></a>
## `FusionAhrsUpdate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `c.lmx_control_extra_fusion_FusionAhrs_const_54b6221583` | structure AHRS. |
| `gyroscope` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Гироскоп в градусах в секунду. |
| `accelerometer` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Акселерометр в г. |
| `magnetometer` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Магнитометр в любых калиброванных единицах измерения. |

```c
void FusionAhrsUpdate ( FusionAhrs * const ahrs , const FusionVector gyroscope , const FusionVector accelerometer , const FusionVector magnetometer )
```

Обновляет алгоритм AHRS с использованием гироскопа, акселерометра и магнитометра.

**Native result:** `void`.

**Форма вызова [`FusionAhrsUpdate`](../sensor.lm2#L404):**

```lm2
sensor\fusion\FusionAhrsUpdate(input_ahrs input_gyroscope input_accelerometer input_magnetometer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionAhrs.c:147](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L147) · [FusionAhrs.h:113](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L113)


<a id="method-capi_8c2330c4add6a873"></a>
## `FusionAhrsUpdateExternalHeading`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `c.lmx_control_extra_fusion_FusionAhrs_const_54b6221583` | structure AHRS. |
| `gyroscope` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Гироскоп в градусах в секунду. |
| `accelerometer` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Акселерометр в г. |
| `heading` | `c.lmx_control_extra_fusion_readonly_float_b970c677c6` | Направление в градусах. |

```c
void FusionAhrsUpdateExternalHeading ( FusionAhrs * const ahrs , const FusionVector gyroscope , const FusionVector accelerometer , const float heading )
```

Обновляет алгоритм AHRS с использованием гироскопа, акселерометра и внешнего измерения курса.

**Native result:** `void`.

**Форма вызова [`FusionAhrsUpdateExternalHeading`](../sensor.lm2#L420):**

```lm2
sensor\fusion\FusionAhrsUpdateExternalHeading(input_ahrs input_gyroscope input_accelerometer input_heading)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionAhrs.c:442](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L442) · [FusionAhrs.h:117](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L117)


<a id="method-capi_54055d5cdb39db85"></a>
## `FusionAhrsUpdateNoMagnetometer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ahrs` | `c.lmx_control_extra_fusion_FusionAhrs_const_54b6221583` | structure AHRS. |
| `gyroscope` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Гироскоп в градусах в секунду. |
| `accelerometer` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Акселерометр в г. |

```c
void FusionAhrsUpdateNoMagnetometer ( FusionAhrs * const ahrs , const FusionVector gyroscope , const FusionVector accelerometer )
```

Обновляет алгоритм AHRS с использованием гироскопа и акселерометра.

**Native result:** `void`.

**Форма вызова [`FusionAhrsUpdateNoMagnetometer`](../sensor.lm2#L434):**

```lm2
sensor\fusion\FusionAhrsUpdateNoMagnetometer(input_ahrs input_gyroscope input_accelerometer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionAhrs.c:427](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L427) · [FusionAhrs.h:115](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L115)


<a id="method-capi_b18000eeb1985988"></a>
## `FusionArcSin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `c.lmx_control_extra_fusion_readonly_float_b970c677c6` | Ценность. |

```c
static FUSION_INLINE float FusionArcSin ( const float value )
```

Возвращает арксинус значения. Значения, выходящие за пределы диапазона, фиксируются, чтобы избежать результата NaN.

**Результат:** Арксинус значения.

**Форма вызова [`FusionArcSin`](../sensor.lm2#L364):**

```lm2
sensor\fusion\FusionArcSin(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionMath.h:139](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L139) · [FusionMath.h:145](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L145)


<a id="method-capi_be0112f7c0cc6633"></a>
## `FusionBiasGetOffset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bias` | `c.lmx_control_extra_fusion_readonly_FusionBias_const_16c3129931` | structure смещения. |

```c
FusionVector FusionBiasGetOffset ( const FusionBias * const bias )
```

Возвращает offset гироскопа.

**Результат:** offset гироскопа в градусах в секунду.

**Форма вызова [`FusionBiasGetOffset`](../sensor.lm2#L107):**

```lm2
sensor\fusion\FusionBiasGetOffset(input_bias)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionBias.c:85](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.c#L85) · [FusionBias.h:53](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L53)


<a id="method-capi_34fbc5f6932b6c23"></a>
## `FusionBiasInitialise`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bias` | `c.lmx_control_extra_fusion_FusionBias_const_e1b145b95d` | structure смещения. |

```c
void FusionBiasInitialise ( FusionBias * const bias )
```

Инициализирует structure смещения.

**Native result:** `void`.

**Форма вызова [`FusionBiasInitialise`](../sensor.lm2#L36):**

```lm2
sensor\fusion\FusionBiasInitialise(input_bias)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionBias.c:33](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.c#L33) · [FusionBias.h:47](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L47)


<a id="method-capi_9162f777b693ce80"></a>
## `FusionBiasSetOffset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bias` | `c.lmx_control_extra_fusion_FusionBias_const_e1b145b95d` | structure смещения. |
| `offset` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | offset гироскопа в градусах в секунду. |

```c
void FusionBiasSetOffset ( FusionBias * const bias , const FusionVector offset )
```

Устанавливает offset гироскопа.

**Native result:** `void`.

**Форма вызова [`FusionBiasSetOffset`](../sensor.lm2#L497):**

```lm2
sensor\fusion\FusionBiasSetOffset(input_bias input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionBias.c:94](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.c#L94) · [FusionBias.h:55](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L55)


<a id="method-capi_dbfb7945985828c5"></a>
## `FusionBiasSetSettings`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bias` | `c.lmx_control_extra_fusion_FusionBias_const_e1b145b95d` | structure смещения. |
| `settings` | `c.lmx_control_extra_fusion_readonly_FusionBiasSettings_const_959e74f37f` | Настройки. |

```c
void FusionBiasSetSettings ( FusionBias * const bias , const FusionBiasSettings * const settings )
```

Устанавливает настройки.

**Native result:** `void`.

**Форма вызова [`FusionBiasSetSettings`](../sensor.lm2#L509):**

```lm2
sensor\fusion\FusionBiasSetSettings(input_bias input_settings)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionBias.c:43](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.c#L43) · [FusionBias.h:49](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L49)


<a id="method-capi_59c9f5d3e31cdfd0"></a>
## `FusionBiasUpdate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bias` | `c.lmx_control_extra_fusion_FusionBias_const_e1b145b95d` | structure смещения. |
| `gyroscope` | `c.FusionVector` | Гироскоп в градусах в секунду. |

```c
FusionVector FusionBiasUpdate ( FusionBias * const bias , FusionVector gyroscope )
```

Обновляет алгоритм offset и возвращает гироскоп с коррекцией offset. Эту function необходимо вызывать для каждой выборки гироскопа с настроенной частотой выборки.

**Результат:** Гироскоп с поправкой на offset в градусах в секунду.

**Форма вызова [`FusionBiasUpdate`](../sensor.lm2#L485):**

```lm2
sensor\fusion\FusionBiasUpdate(input_bias input_gyroscope)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionBias.c:54](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.c#L54) · [FusionBias.h:51](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L51)


<a id="method-capi_6a728d8d6d52e9bc"></a>
## `FusionCompass`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `accelerometer` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Акселерометр в любых калиброванных единицах измерения. |
| `magnetometer` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Магнитометр в любых калиброванных единицах измерения. |
| `convention` | `c.lmx_control_extra_fusion_readonly_FusionConvention_8cea8f7d8a` | Соглашение о земных осях. |

```c
float FusionCompass ( const FusionVector accelerometer , const FusionVector magnetometer , const FusionConvention convention )
```

Вычисляет магнитный курс.

**Результат:** Магнитный курс в градусах.

**Форма вызова [`FusionCompass`](../sensor.lm2#L643):**

```lm2
sensor\fusion\FusionCompass(input_accelerometer input_magnetometer input_convention)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionCompass.c:16](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionCompass.c#L16) · [FusionCompass.h:19](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionCompass.h#L19)


<a id="method-capi_05764c99e17b0f39"></a>
## `FusionConventionToString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `convention` | `c.lmx_control_extra_fusion_readonly_FusionConvention_8cea8f7d8a` | Соглашение о земных осях. |

```c
const char * FusionConventionToString ( const FusionConvention convention )
```

Возвращает строковое представление соглашения о земных осях.

**Результат:** Строковое представление соглашения о земных осях.

**Форма вызова [`FusionConventionToString`](../sensor.lm2#L119):**

```lm2
sensor\fusion\FusionConventionToString(input_convention)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionConvention.c:15](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionConvention.c#L15) · [FusionConvention.h:26](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionConvention.h#L26)


<a id="method-capi_dfee8ba25a523c7d"></a>
## `FusionDegreesToRadians`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `degrees` | `c.lmx_control_extra_fusion_readonly_float_b970c677c6` | Степени. |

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

**Форма вызова [`FusionDegreesToRadians`](../sensor.lm2#L342):**

```lm2
sensor\fusion\FusionDegreesToRadians(input_degrees)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionMath.h:118](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L118) · [FusionMath.h:123](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L123)


<a id="method-capi_ec8de1bb8135359f"></a>
## `FusionFastInverseSqrt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `c.lmx_control_extra_fusion_readonly_float_b970c677c6` | Операнд. |

```c
static FUSION_INLINE float FusionFastInverseSqrt ( const float x )
```

Вычисляет обратную величину квадратного корня. См. https://pizer.wordpress.com/2008/10/12/fast-inverse-square-root/.

**Результат:** Обратная величина квадратному корню из x.

**Форма вызова [`FusionFastInverseSqrt`](../sensor.lm2#L376):**

```lm2
sensor\fusion\FusionFastInverseSqrt(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionMath.h:160](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L160) · [FusionMath.h:166](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L166)


<a id="method-capi_759132bf635fd23f"></a>
## `FusionMatrixMultiply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `c.lmx_control_extra_fusion_readonly_FusionMatrix_ad41c37e6a` | Матрица. |
| `v` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Вектор. |

```c
static FUSION_INLINE FusionVector FusionMatrixMultiply ( const FusionMatrix m , const FusionVector v )
```

Возвращает произведение матрицы и вектора: M * v.

**Результат:** Умножение матрицы и вектора.

**Форма вызова [`FusionMatrixMultiply`](../sensor.lm2#L523):**

```lm2
sensor\fusion\FusionMatrixMultiply(input_m input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionMath.h:506](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L506) · [FusionMath.h:512](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L512)


<a id="method-capi_4d7830d7412f265f"></a>
## `FusionMatrixScale`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `c.lmx_control_extra_fusion_readonly_FusionMatrix_ad41c37e6a` | Матрица. |
| `s` | `c.lmx_control_extra_fusion_readonly_float_b970c677c6` | Скаляр. |

```c
static FUSION_INLINE FusionMatrix FusionMatrixScale ( const FusionMatrix m , const float s )
```

Возвращает масштабированную матрицу.

**Результат:** Масштабированная матрица.

**Форма вызова [`FusionMatrixScale`](../sensor.lm2#L537):**

```lm2
sensor\fusion\FusionMatrixScale(input_m input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionMath.h:483](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L483) · [FusionMath.h:489](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L489)


<a id="method-capi_aa61c5d1e387690f"></a>
## `FusionModelInertial`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uncalibrated` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Некалиброванный гироскоп или акселерометр. |
| `misalignment` | `c.lmx_control_extra_fusion_readonly_FusionMatrix_ad41c37e6a` | Матрица смещения. |
| `sensitivity` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Чувствительность. |
| `offset` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | offset. |

```c
static FUSION_INLINE FusionVector FusionModelInertial ( const FusionVector uncalibrated , const FusionMatrix misalignment , const FusionVector sensitivity , const FusionVector offset )
```

Модель датчика гироскопа и акселерометра.

**Результат:** Калиброванный гироскоп или акселерометр.

**Форма вызова [`FusionModelInertial`](../sensor.lm2#L599):**

```lm2
sensor\fusion\FusionModelInertial(input_uncalibrated input_misalignment input_sensitivity input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionModel.h:19](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionModel.h#L19) · [FusionModel.h:27](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionModel.h#L27)


<a id="method-capi_4771c47c4edbc4f7"></a>
## `FusionModelMagnetic`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uncalibrated` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Некалиброванный магнитометр. |
| `softIronMatrix` | `c.lmx_control_extra_fusion_readonly_FusionMatrix_ad41c37e6a` | Матрица из мягкого железа. |
| `hardIronOffset` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Твердый офсет. |

```c
static FUSION_INLINE FusionVector FusionModelMagnetic ( const FusionVector uncalibrated , const FusionMatrix softIronMatrix , const FusionVector hardIronOffset )
```

Модель датчика магнитометра.

**Результат:** Калиброванный магнитометр.

**Форма вызова [`FusionModelMagnetic`](../sensor.lm2#L581):**

```lm2
sensor\fusion\FusionModelMagnetic(input_uncalibrated input_softIronMatrix input_hardIronOffset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionModel.h:31](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionModel.h#L31) · [FusionModel.h:38](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionModel.h#L38)


<a id="method-capi_b4c472f1e46a1b36"></a>
## `FusionQuaternionAdd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c.lmx_control_extra_fusion_readonly_FusionQuaternion_7b04eec882` | Кватернион а. |
| `b` | `c.lmx_control_extra_fusion_readonly_FusionQuaternion_7b04eec882` | Кватернион б. |

```c
static FUSION_INLINE FusionQuaternion FusionQuaternionAdd ( const FusionQuaternion a , const FusionQuaternion b )
```

Возвращает сумму двух кватернионов.

**Результат:** Сумма двух кватернионов.

**Форма вызова [`FusionQuaternionAdd`](../sensor.lm2#L133):**

```lm2
sensor\fusion\FusionQuaternionAdd(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionMath.h:341](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L341) · [FusionMath.h:347](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L347)


<a id="method-capi_72c8501d62a919ac"></a>
## `FusionQuaternionHadamard`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c.lmx_control_extra_fusion_readonly_FusionQuaternion_7b04eec882` | Кватернион а. |
| `b` | `c.lmx_control_extra_fusion_readonly_FusionQuaternion_7b04eec882` | Кватернион б. |

```c
static FUSION_INLINE FusionQuaternion FusionQuaternionHadamard ( const FusionQuaternion a , const FusionQuaternion b )
```

Возвращает произведение Адамара (поэлементное).

**Результат:** Произведение Адамара (поэлементное).

**Форма вызова [`FusionQuaternionHadamard`](../sensor.lm2#L141):**

```lm2
sensor\fusion\FusionQuaternionHadamard(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionMath.h:386](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L386) · [FusionMath.h:392](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L392)


<a id="method-capi_201b67b38aa81548"></a>
## `FusionQuaternionNorm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `c.lmx_control_extra_fusion_readonly_FusionQuaternion_7b04eec882` | Кватернион. |

```c
static FUSION_INLINE float FusionQuaternionNorm ( const FusionQuaternion q )
```

Возвращает норму кватерниона.

**Результат:** Кватернионная норма.

**Форма вызова [`FusionQuaternionNorm`](../sensor.lm2#L193):**

```lm2
sensor\fusion\FusionQuaternionNorm(input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionMath.h:458](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L458) · [FusionMath.h:463](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L463)


<a id="method-capi_75befd6da64c69ed"></a>
## `FusionQuaternionNormSquared`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `c.lmx_control_extra_fusion_readonly_FusionQuaternion_7b04eec882` | Кватернион. |

```c
static FUSION_INLINE float FusionQuaternionNormSquared ( const FusionQuaternion q )
```

Возвращает квадрат нормы кватерниона.

**Результат:** Норма кватерниона в квадрате.

**Форма вызова [`FusionQuaternionNormSquared`](../sensor.lm2#L200):**

```lm2
sensor\fusion\FusionQuaternionNormSquared(input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionMath.h:449](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L449) · [FusionMath.h:454](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L454)


<a id="method-capi_57cacfb8e74f78b1"></a>
## `FusionQuaternionNormalise`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `c.lmx_control_extra_fusion_readonly_FusionQuaternion_7b04eec882` | Кватернион. |

```c
static FUSION_INLINE FusionQuaternion FusionQuaternionNormalise ( const FusionQuaternion q )
```

Возвращает нормализованный кватернион.

**Результат:** Нормализованный кватернион.

**Форма вызова [`FusionQuaternionNormalise`](../sensor.lm2#L182):**

```lm2
sensor\fusion\FusionQuaternionNormalise(input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionMath.h:467](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L467) · [FusionMath.h:472](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L472)


<a id="method-capi_6ae9c3e734513099"></a>
## `FusionQuaternionProduct`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c.lmx_control_extra_fusion_readonly_FusionQuaternion_7b04eec882` | Кватернион а. |
| `b` | `c.lmx_control_extra_fusion_readonly_FusionQuaternion_7b04eec882` | Кватернион б. |

```c
static FUSION_INLINE FusionQuaternion FusionQuaternionProduct ( const FusionQuaternion a , const FusionQuaternion b )
```

Возвращает произведение кватернионов: a * b.

**Результат:** Кватернионное произведение.

**Форма вызова [`FusionQuaternionProduct`](../sensor.lm2#L149):**

```lm2
sensor\fusion\FusionQuaternionProduct(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionMath.h:404](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L404) · [FusionMath.h:410](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L410)


<a id="method-capi_9555842eeb11ffbf"></a>
## `FusionQuaternionScale`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `c.lmx_control_extra_fusion_readonly_FusionQuaternion_7b04eec882` | Кватернион. |
| `s` | `c.lmx_control_extra_fusion_readonly_float_b970c677c6` | Скаляр. |

```c
static FUSION_INLINE FusionQuaternion FusionQuaternionScale ( const FusionQuaternion q , const float s )
```

Возвращает масштабированный кватернион.

**Результат:** Масштабированный кватернион.

**Форма вызова [`FusionQuaternionScale`](../sensor.lm2#L565):**

```lm2
sensor\fusion\FusionQuaternionScale(input_q input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionMath.h:359](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L359) · [FusionMath.h:365](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L365)


<a id="method-capi_2cf6f6c42310e9ac"></a>
## `FusionQuaternionSum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `c.lmx_control_extra_fusion_readonly_FusionQuaternion_7b04eec882` | Кватернион. |

```c
static FUSION_INLINE float FusionQuaternionSum ( const FusionQuaternion q )
```

Возвращает сумму элементов.

**Результат:** Сумма элементов.

**Форма вызова [`FusionQuaternionSum`](../sensor.lm2#L207):**

```lm2
sensor\fusion\FusionQuaternionSum(input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionMath.h:377](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L377) · [FusionMath.h:382](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L382)


<a id="method-capi_03c4e193bdcaf6ff"></a>
## `FusionQuaternionToEuler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `c.lmx_control_extra_fusion_readonly_FusionQuaternion_7b04eec882` | Кватернион. |

```c
static FUSION_INLINE FusionEuler FusionQuaternionToEuler ( const FusionQuaternion q )
```

Преобразует кватернион в углы Эйлера.

Кватернионы и последовательности вращения Джека Б. Койперса, ISBN 0-691-10298-8,
, страница 168.

**Результат:** Углы Эйлера.

**Форма вызова [`FusionQuaternionToEuler`](../sensor.lm2#L160):**

```lm2
sensor\fusion\FusionQuaternionToEuler(input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionMath.h:562](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L562) · [FusionMath.h:571](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L571)


<a id="method-capi_e0e0ed3c0b0faf65"></a>
## `FusionQuaternionToMatrix`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `c.lmx_control_extra_fusion_readonly_FusionQuaternion_7b04eec882` | Кватернион. |

```c
static FUSION_INLINE FusionMatrix FusionQuaternionToMatrix ( const FusionQuaternion q )
```

Преобразует кватернион в матрицу вращения.

Кватернионы и последовательности вращения Джека Б. Койперса, ISBN 0-691-10298-8,
, страница 168. Матрица представляет собой транспонирование той, что показана в книге.

**Результат:** Матрица вращения.

**Форма вызова [`FusionQuaternionToMatrix`](../sensor.lm2#L171):**

```lm2
sensor\fusion\FusionQuaternionToMatrix(input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionMath.h:530](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L530) · [FusionMath.h:539](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L539)


<a id="method-capi_be35048c3fefb59e"></a>
## `FusionQuaternionVectorProduct`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `c.lmx_control_extra_fusion_readonly_FusionQuaternion_7b04eec882` | Кватернион. |
| `v` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Вектор. |

```c
static FUSION_INLINE FusionQuaternion FusionQuaternionVectorProduct ( const FusionQuaternion q , const FusionVector v )
```

Возвращает произведение кватерниона на вектор: q * v. Вектор рассматривается как кватернион с w = 0.

**Результат:** Кватернионно-векторное произведение.

**Форма вызова [`FusionQuaternionVectorProduct`](../sensor.lm2#L551):**

```lm2
sensor\fusion\FusionQuaternionVectorProduct(input_q input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionMath.h:426](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L426) · [FusionMath.h:433](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L433)


<a id="method-capi_35c7a1c25d1d4f6d"></a>
## `FusionRadiansToDegrees`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `radians` | `c.lmx_control_extra_fusion_readonly_float_b970c677c6` | Радиан. |

```c
static FUSION_INLINE float FusionRadiansToDegrees ( const float radians )
```

Преобразует радианы в градусы.

**Результат:** Степени.

**Форма вызова [`FusionRadiansToDegrees`](../sensor.lm2#L353):**

```lm2
sensor\fusion\FusionRadiansToDegrees(input_radians)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionMath.h:127](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L127) · [FusionMath.h:132](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L132)


<a id="method-capi_2f13d24f58d1e3fa"></a>
## `FusionRemap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sensor` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Датчик. |
| `alignment` | `c.lmx_control_extra_fusion_readonly_FusionRemapAlignment_2e8f06ea98` | alignment. |

```c
static FUSION_INLINE FusionVector FusionRemap ( const FusionVector sensor , const FusionRemapAlignment alignment )
```

Переназначает оси датчика на каркас тела.

**Результат:** Датчик переназначен на корпус кузова.

**Форма вызова [`FusionRemap`](../sensor.lm2#L613):**

```lm2
sensor\fusion\FusionRemap(input_sensor input_alignment)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionRemap.h:60](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionRemap.h#L60) · [FusionRemap.h:66](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionRemap.h#L66)


<a id="method-capi_6b842cf432c65c1e"></a>
## `FusionRemapAlignmentToString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `alignment` | `c.lmx_control_extra_fusion_readonly_FusionRemapAlignment_2e8f06ea98` | alignment. |

```c
const char * FusionRemapAlignmentToString ( const FusionRemapAlignment alignment )
```

Возвращает строковое представление alignment.

**Результат:** Строковое представление alignment.

**Форма вызова [`FusionRemapAlignmentToString`](../sensor.lm2#L219):**

```lm2
sensor\fusion\FusionRemapAlignmentToString(input_alignment)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionRemap.c:15](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionRemap.c#L15) · [FusionRemap.h:55](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionRemap.h#L55)


<a id="method-capi_c7ea014fad2437f9"></a>
## `FusionVectorAdd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Вектор а. |
| `b` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Вектор б. |

```c
static FUSION_INLINE FusionVector FusionVectorAdd ( const FusionVector a , const FusionVector b )
```

Возвращает сумму двух векторов.

**Результат:** Сумма двух векторов.

**Форма вызова [`FusionVectorAdd`](../sensor.lm2#L233):**

```lm2
sensor\fusion\FusionVectorAdd(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionMath.h:203](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L203) · [FusionMath.h:209](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L209)


<a id="method-capi_7889087a92396a4d"></a>
## `FusionVectorCross`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Вектор а. |
| `b` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Вектор б. |

```c
static FUSION_INLINE FusionVector FusionVectorCross ( const FusionVector a , const FusionVector b )
```

Возвращает векторное произведение: крест b.

**Результат:** Перекрестное произведение.

**Форма вызова [`FusionVectorCross`](../sensor.lm2#L241):**

```lm2
sensor\fusion\FusionVectorCross(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionMath.h:280](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L280) · [FusionMath.h:286](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L286)


<a id="method-capi_b6b28cbf2b9567e5"></a>
## `FusionVectorDot`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Вектор а. |
| `b` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Вектор б. |

```c
static FUSION_INLINE float FusionVectorDot ( const FusionVector a , const FusionVector b )
```

Возвращает скалярное произведение.

**Результат:** Точечное произведение.

**Форма вызова [`FusionVectorDot`](../sensor.lm2#L283):**

```lm2
sensor\fusion\FusionVectorDot(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionMath.h:297](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L297) · [FusionMath.h:303](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L303)


<a id="method-capi_44f740c921eef6bc"></a>
## `FusionVectorEqual`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Вектор а. |
| `b` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Вектор б. |

```c
static FUSION_INLINE bool FusionVectorEqual ( const FusionVector a , const FusionVector b )
```

Возвращает true, если векторы равны.

**Результат:** Верно, если векторы равны.

**Форма вызова [`FusionVectorEqual`](../sensor.lm2#L270):**

```lm2
sensor\fusion\FusionVectorEqual(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionMath.h:191](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L191) · [FusionMath.h:197](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L197)


<a id="method-capi_20d9d586701c5734"></a>
## `FusionVectorHadamard`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Вектор а. |
| `b` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Вектор б. |

```c
static FUSION_INLINE FusionVector FusionVectorHadamard ( const FusionVector a , const FusionVector b )
```

Возвращает произведение Адамара (поэлементное).

**Результат:** Произведение Адамара (поэлементное).

**Форма вызова [`FusionVectorHadamard`](../sensor.lm2#L249):**

```lm2
sensor\fusion\FusionVectorHadamard(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionMath.h:263](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L263) · [FusionMath.h:269](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L269)


<a id="method-capi_dae2363464d74ddf"></a>
## `FusionVectorIsZero`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Вектор. |

```c
static FUSION_INLINE bool FusionVectorIsZero ( const FusionVector v )
```

Возвращает true, если вектор равен нулю.

**Результат:** Истинно, если вектор равен нулю.

**Форма вызова [`FusionVectorIsZero`](../sensor.lm2#L305):**

```lm2
sensor\fusion\FusionVectorIsZero(input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionMath.h:182](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L182) · [FusionMath.h:187](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L187)


<a id="method-capi_a9bea39014c06d51"></a>
## `FusionVectorNorm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Вектор. |

```c
static FUSION_INLINE float FusionVectorNorm ( const FusionVector v )
```

Возвращает величину вектора.

**Результат:** Величина вектора.

**Форма вызова [`FusionVectorNorm`](../sensor.lm2#L316):**

```lm2
sensor\fusion\FusionVectorNorm(input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionMath.h:316](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L316) · [FusionMath.h:321](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L321)


<a id="method-capi_a94df8d27e4f179c"></a>
## `FusionVectorNormSquared`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Вектор. |

```c
static FUSION_INLINE float FusionVectorNormSquared ( const FusionVector v )
```

Возвращает квадрат величины вектора.

**Результат:** Величина вектора в квадрате.

**Форма вызова [`FusionVectorNormSquared`](../sensor.lm2#L323):**

```lm2
sensor\fusion\FusionVectorNormSquared(input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionMath.h:307](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L307) · [FusionMath.h:312](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L312)


<a id="method-capi_0b84d7006acb1d6e"></a>
## `FusionVectorNormalise`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Вектор. |

```c
static FUSION_INLINE FusionVector FusionVectorNormalise ( const FusionVector v )
```

Возвращает нормализованный вектор.

**Результат:** Нормализованный вектор.

**Форма вызова [`FusionVectorNormalise`](../sensor.lm2#L294):**

```lm2
sensor\fusion\FusionVectorNormalise(input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionMath.h:325](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L325) · [FusionMath.h:330](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L330)


<a id="method-capi_be8af8241c0f719e"></a>
## `FusionVectorScale`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Вектор. |
| `s` | `c.lmx_control_extra_fusion_readonly_float_b970c677c6` | Скаляр. |

```c
static FUSION_INLINE FusionVector FusionVectorScale ( const FusionVector v , const float s )
```

Возвращает масштабированный вектор.

**Результат:** Масштабированный вектор.

**Форма вызова [`FusionVectorScale`](../sensor.lm2#L627):**

```lm2
sensor\fusion\FusionVectorScale(input_v input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionMath.h:237](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L237) · [FusionMath.h:243](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L243)


<a id="method-capi_76a3850b6af6b646"></a>
## `FusionVectorSubtract`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Вектор а. |
| `b` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Вектор б. |

```c
static FUSION_INLINE FusionVector FusionVectorSubtract ( const FusionVector a , const FusionVector b )
```

Возвращает вычитание двух векторов: a - b.

**Результат:** Вычитание двух векторов.

**Форма вызова [`FusionVectorSubtract`](../sensor.lm2#L257):**

```lm2
sensor\fusion\FusionVectorSubtract(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionMath.h:220](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L220) · [FusionMath.h:226](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L226)


<a id="method-capi_c46b4c0d52f40eed"></a>
## `FusionVectorSum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Вектор. |

```c
static FUSION_INLINE float FusionVectorSum ( const FusionVector v )
```

Возвращает сумму элементов.

**Результат:** Сумма элементов.

**Форма вызова [`FusionVectorSum`](../sensor.lm2#L330):**

```lm2
sensor\fusion\FusionVectorSum(input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [FusionMath.h:254](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L254) · [FusionMath.h:259](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L259)
