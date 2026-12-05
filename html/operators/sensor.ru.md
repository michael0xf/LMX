# Датчики

Датчики — библиотеки Fusion и SDL 3.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `sensor`.

Сначала откройте датчик и получите измерения, затем передайте их оценивателю ориентации с временным шагом. Fusion использует угловую скорость в градусах в секунду и ускорение в `g`; выбранная система координат задаётся настройками.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Fusion | [Справка](../../docs/core_catalog/bindings/control_extra_fusion.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/control_extra_fusion.lm3) | Оценка ориентации по инерциальным датчикам, операции с векторами и кватернионами. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

## Содержание

- [Устройства и состояние датчиков](#purpose-devices)
- [Объединение данных и оценка ориентации](#purpose-fusion)
- [Векторы, матрицы и кватернионы](#purpose-math)
- [Параметры и события](#purpose-configuration)

<a id="purpose-devices"></a>
## Устройства и состояние датчиков

| Аргументы | Назначение и использование |
| --- | --- |
| `sensor`, `instance_id` | Открытый датчик SDL либо его идентификатор для открытия/поиска. |
| `data`, `num_values` | Выходной массив float и его вместимость в элементах. |
| `count` | Место для числа устройств в возвращаемом списке. |

- [`sensor\SDL_CloseSensor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44261) — Закрыть датчик, открытый через `SDL_OpenSensor()`.
- [`sensor\SDL_GetSensorData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49665) — Получить текущее состояние открытого датчика.
- [`sensor\SDL_GetSensorFromID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49679)
- [`sensor\SDL_GetSensorID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49691) — Получить идентификатор экземпляра датчика.
- [`sensor\SDL_GetSensorName`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49703) — Получить имя датчика, заданное реализацией.
- [`sensor\SDL_GetSensorNameForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49715) — Получить имя датчика, заданное реализацией.
- [`sensor\SDL_GetSensorNonPortableType`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49727) — Получить тип датчика в обозначениях платформы.
- [`sensor\SDL_GetSensorNonPortableTypeForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49739) — Получить тип датчика в обозначениях платформы.
- [`sensor\SDL_GetSensorProperties`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49751) — Получить свойства датчика.
- [`sensor\SDL_GetSensorType`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49763) — Получить тип датчика.
- [`sensor\SDL_GetSensorTypeForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49775) — Получить тип датчика.
- [`sensor\SDL_GetSensors`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49787) — Получить список подключённых датчиков.
- [`sensor\SDL_OpenSensor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52176) — Открыть датчик для использования.
- [`sensor\SDL_UpdateSensors`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41879) — Обновить текущее состояние открытых датчиков.

<a id="purpose-fusion"></a>
## Объединение данных и оценка ориентации

Состояние AHRS сохраняется между измерениями. После обновления можно получить кватернион ориентации и производные от него величины; отдельные варианты работают без магнитометра или с заданным курсом.

| Аргументы | Назначение и использование |
| --- | --- |
| `ahrs`, `bias`, `settings` | Состояние оценки ориентации/смещения гироскопа и настройки алгоритма. |
| `gyroscope`, `accelerometer`, `magnetometer` | Три компонента: гироскоп в °/s, акселерометр в g, магнитометр в согласованных калиброванных единицах. |
| `samplePeriod`, `heading`, `quaternion` | Период отсчёта в секундах, курс в градусах и кватернион ориентации. |
| `uncalibrated`, `misalignment`, `sensitivity`, `offset`, `softIronMatrix`, `hardIronOffset` | Исходный вектор и параметры калибровки: матрицы перекоса/soft iron, чувствительность и смещения. |
| `convention` | Соглашение координат NWU, ENU или NED. |

- [`sensor\FusionAhrsGetEarthAcceleration`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L512)
- [`sensor\FusionAhrsGetFlags`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L524)
- [`sensor\FusionAhrsGetGravity`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L536)
- [`sensor\FusionAhrsGetInternalStates`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L548)
- [`sensor\FusionAhrsGetLinearAcceleration`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L560)
- [`sensor\FusionAhrsGetQuaternion`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L572)
- [`sensor\FusionAhrsInitialise`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L584)
- [`sensor\FusionAhrsRestart`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L596)
- [`sensor\FusionAhrsSetHeading`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L608)
- [`sensor\FusionAhrsSetQuaternion`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L621)
- [`sensor\FusionAhrsSetSamplePeriod`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L634)
- [`sensor\FusionAhrsSetSettings`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L647)
- [`sensor\FusionAhrsSkipStartup`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L660)
- [`sensor\FusionAhrsUpdate`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L672)
- [`sensor\FusionAhrsUpdateExternalHeading`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L687)
- [`sensor\FusionAhrsUpdateNoMagnetometer`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L702)
- [`sensor\FusionBiasGetOffset`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L716)
- [`sensor\FusionBiasInitialise`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L728)
- [`sensor\FusionBiasSetOffset`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L740)
- [`sensor\FusionBiasSetSettings`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L753)
- [`sensor\FusionBiasUpdate`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L766)
- [`sensor\FusionCompass`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L779)
- [`sensor\FusionModelInertial`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L831) — Задать модель гироскопа и акселерометра.
- [`sensor\FusionModelMagnetic`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L846)

<a id="purpose-math"></a>
## Векторы, матрицы и кватернионы

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `q`, `m` | Векторы из трёх компонентов, кватернионы и матрицы 3 × 3 в типах Fusion. |
| `s`, `value`, `x` | Скалярный множитель или аргумент числовой операции. |
| `degrees`, `radians` | Угол в градусах/радианах для явного преобразования единиц. |

- [`sensor\FusionArcSin`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L478) — Получить арксинус значения.
- [`sensor\FusionDegreesToRadians`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L486) — Преобразовать градусы в радианы.
- [`sensor\FusionFastInverseSqrt`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L494) — Вычислить величину, обратную квадратному корню.
- [`sensor\FusionMatrixMultiply`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L805) — Получить произведение матрицы и вектора `M * v`.
- [`sensor\FusionMatrixScale`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L818) — Получить масштабированную матрицу.
- [`sensor\FusionQuaternionAdd`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L860) — Получить сумму двух кватернионов.
- [`sensor\FusionQuaternionHadamard`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L873) — Получить произведение Адамара, вычисляемое поэлементно.
- [`sensor\FusionQuaternionNorm`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L886) — Получить норму кватерниона.
- [`sensor\FusionQuaternionNormSquared`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L898) — Получить квадрат нормы кватерниона.
- [`sensor\FusionQuaternionNormalise`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L910) — Получить нормализованный кватернион.
- [`sensor\FusionQuaternionProduct`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L922) — Получить произведение кватернионов `a * b`.
- [`sensor\FusionQuaternionScale`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L935) — Получить масштабированный кватернион.
- [`sensor\FusionQuaternionSum`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L948) — Получить сумму элементов.
- [`sensor\FusionQuaternionToEuler`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L960) — Преобразовать кватернион в углы Эйлера.
- [`sensor\FusionQuaternionToMatrix`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L972) — Преобразовать кватернион в матрицу вращения.
- [`sensor\FusionQuaternionVectorProduct`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L984) — Получить произведение кватерниона и вектора `q * v`.
- [`sensor\FusionRadiansToDegrees`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L502) — Преобразовать радианы в градусы.
- [`sensor\FusionVectorAdd`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L1022) — Получить сумму двух векторов.
- [`sensor\FusionVectorCross`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L1035) — Получить векторное произведение `a` и `b`.
- [`sensor\FusionVectorDot`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L1048) — Получить скалярное произведение.
- [`sensor\FusionVectorEqual`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L1061) — Вернуть `true`, если векторы равны.
- [`sensor\FusionVectorHadamard`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L1074) — Получить произведение Адамара, вычисляемое поэлементно.
- [`sensor\FusionVectorIsZero`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L1087) — Вернуть `true`, если вектор нулевой.
- [`sensor\FusionVectorNorm`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L1099) — Получить длину вектора.
- [`sensor\FusionVectorNormSquared`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L1111) — Получить квадрат длины вектора.
- [`sensor\FusionVectorNormalise`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L1123) — Получить нормализованный вектор.
- [`sensor\FusionVectorScale`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L1135) — Получить масштабированный вектор.
- [`sensor\FusionVectorSubtract`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L1148) — Получить разность векторов `a - b`.
- [`sensor\FusionVectorSum`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L1161) — Получить сумму элементов.

<a id="example-capi_dfee8ba25a523c7d"></a>
### Пример: `sensor\FusionDegreesToRadians`

Перевод 180 градусов в радианы.

```lmx
Examples:
    usage:
        float: degrees 180.0
        return: float
        run:
            return: C99Direct_capi_dfee8ba25a523c7d\invoke(degrees := degrees)
```

В CODE этот пример можно вызвать с конкретными аргументами:

```lmx
C99Help_control_extra_fusion\Examples\usage\run(180.0)
```

Результаты по порядку: `3.141592653589793`. Допуск: `0.000001`.


В проверке примера ожидается: `3.141592653589793`.

[Пример на LMX](../../docs/core_catalog/bindings/control_extra_fusion.help.lmx#L41) · [Тест на LMX](../../docs/core_catalog/bindings/control_extra_fusion.help.lmx#L55)


<a id="purpose-configuration"></a>
## Параметры и события

| Аргументы | Назначение и использование |
| --- | --- |
| `alignment`, `convention` | Перестановка/направления осей датчика и координатное соглашение; функции `ToString` возвращают их названия. |
| `sensor` | Трёхкомпонентный вектор показаний Fusion; `FusionRemap` возвращает его с переставленными осями и выбранными знаками. |

- [`sensor\FusionConventionToString`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L793)
- [`sensor\FusionRemap`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L997) — Преобразовать оси датчика в систему координат корпуса.
- [`sensor\FusionRemapAlignmentToString`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L1010)

[Все группы операторов](../operators.ru.md)
