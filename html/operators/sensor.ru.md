# Датчики

Датчики — библиотеки Fusion и SDL 3.

[Все группы операторов](../operators.ru.md)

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

- `sensor\SDL_CloseSensor` — Закрыть датчик, открытый через `SDL_OpenSensor()`.
- `sensor\SDL_GetSensorData` — Получить текущее состояние открытого датчика.
- `sensor\SDL_GetSensorFromID`
- `sensor\SDL_GetSensorID` — Получить идентификатор экземпляра датчика.
- `sensor\SDL_GetSensorName` — Получить имя датчика, заданное реализацией.
- `sensor\SDL_GetSensorNameForID` — Получить имя датчика, заданное реализацией.
- `sensor\SDL_GetSensorNonPortableType` — Получить тип датчика в обозначениях платформы.
- `sensor\SDL_GetSensorNonPortableTypeForID` — Получить тип датчика в обозначениях платформы.
- `sensor\SDL_GetSensorProperties` — Получить свойства датчика.
- `sensor\SDL_GetSensorType` — Получить тип датчика.
- `sensor\SDL_GetSensorTypeForID` — Получить тип датчика.
- `sensor\SDL_GetSensors` — Получить список подключённых датчиков.
- `sensor\SDL_OpenSensor` — Открыть датчик для использования.
- `sensor\SDL_UpdateSensors` — Обновить текущее состояние открытых датчиков.

<a id="purpose-fusion"></a>
## Объединение данных и оценка ориентации

Состояние AHRS сохраняется между измерениями. После обновления можно получить кватернион ориентации и производные от него величины; отдельные варианты работают без магнитометра или с заданным курсом.

- `sensor\FusionAhrsGetEarthAcceleration`
- `sensor\FusionAhrsGetFlags`
- `sensor\FusionAhrsGetGravity`
- `sensor\FusionAhrsGetInternalStates`
- `sensor\FusionAhrsGetLinearAcceleration`
- `sensor\FusionAhrsGetQuaternion`
- `sensor\FusionAhrsInitialise`
- `sensor\FusionAhrsRestart`
- `sensor\FusionAhrsSetHeading`
- `sensor\FusionAhrsSetQuaternion`
- `sensor\FusionAhrsSetSamplePeriod`
- `sensor\FusionAhrsSetSettings`
- `sensor\FusionAhrsSkipStartup`
- `sensor\FusionAhrsUpdate`
- `sensor\FusionAhrsUpdateExternalHeading`
- `sensor\FusionAhrsUpdateNoMagnetometer`
- `sensor\FusionBiasGetOffset`
- `sensor\FusionBiasInitialise`
- `sensor\FusionBiasSetOffset`
- `sensor\FusionBiasSetSettings`
- `sensor\FusionBiasUpdate`
- `sensor\FusionCompass`
- `sensor\FusionModelInertial` — Задать модель гироскопа и акселерометра.
- `sensor\FusionModelMagnetic`

<a id="purpose-math"></a>
## Векторы, матрицы и кватернионы

- `sensor\FusionArcSin` — Получить арксинус значения.
- `sensor\FusionDegreesToRadians` — Преобразовать градусы в радианы.
- `sensor\FusionFastInverseSqrt` — Вычислить величину, обратную квадратному корню.
- `sensor\FusionMatrixMultiply` — Получить произведение матрицы и вектора `M * v`.
- `sensor\FusionMatrixScale` — Получить масштабированную матрицу.
- `sensor\FusionQuaternionAdd` — Получить сумму двух кватернионов.
- `sensor\FusionQuaternionHadamard` — Получить произведение Адамара, вычисляемое поэлементно.
- `sensor\FusionQuaternionNorm` — Получить норму кватерниона.
- `sensor\FusionQuaternionNormSquared` — Получить квадрат нормы кватерниона.
- `sensor\FusionQuaternionNormalise` — Получить нормализованный кватернион.
- `sensor\FusionQuaternionProduct` — Получить произведение кватернионов `a * b`.
- `sensor\FusionQuaternionScale` — Получить масштабированный кватернион.
- `sensor\FusionQuaternionSum` — Получить сумму элементов.
- `sensor\FusionQuaternionToEuler` — Преобразовать кватернион в углы Эйлера.
- `sensor\FusionQuaternionToMatrix` — Преобразовать кватернион в матрицу вращения.
- `sensor\FusionQuaternionVectorProduct` — Получить произведение кватерниона и вектора `q * v`.
- `sensor\FusionRadiansToDegrees` — Преобразовать радианы в градусы.
- `sensor\FusionVectorAdd` — Получить сумму двух векторов.
- `sensor\FusionVectorCross` — Получить векторное произведение `a` и `b`.
- `sensor\FusionVectorDot` — Получить скалярное произведение.
- `sensor\FusionVectorEqual` — Вернуть `true`, если векторы равны.
- `sensor\FusionVectorHadamard` — Получить произведение Адамара, вычисляемое поэлементно.
- `sensor\FusionVectorIsZero` — Вернуть `true`, если вектор нулевой.
- `sensor\FusionVectorNorm` — Получить длину вектора.
- `sensor\FusionVectorNormSquared` — Получить квадрат длины вектора.
- `sensor\FusionVectorNormalise` — Получить нормализованный вектор.
- `sensor\FusionVectorScale` — Получить масштабированный вектор.
- `sensor\FusionVectorSubtract` — Получить разность векторов `a - b`.
- `sensor\FusionVectorSum` — Получить сумму элементов.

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

- `sensor\FusionConventionToString`
- `sensor\FusionRemap` — Преобразовать оси датчика в систему координат корпуса.
- `sensor\FusionRemapAlignmentToString`

[Все группы операторов](../operators.ru.md)
