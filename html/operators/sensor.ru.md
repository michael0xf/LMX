# Датчики

Датчики — библиотеки Fusion и SDL 3.

[Все группы операторов](../operators.ru.md)

Группа: `sensor`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| Fusion | [Справка](../../docs/core_catalog/bindings/control_extra_fusion.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/control_extra_fusion.lm3) | [Каталог](../../docs/core_catalog/catalog/control_extra_fusion.lmx) |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |

## Содержание

- [Устройства и состояние датчиков](#purpose-devices)
- [Объединение данных и оценка ориентации](#purpose-fusion)
- [Векторы, матрицы и кватернионы](#purpose-math)
- [Параметры и события](#purpose-configuration)

<a id="purpose-devices"></a>
## Устройства и состояние датчиков

- [`sensor\SDL_CloseSensor`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4755) — Закрыть датчик, открытый через `SDL_OpenSensor()`.
- [`sensor\SDL_GetSensorData`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5312) — Получить текущее состояние открытого датчика.
- [`sensor\SDL_GetSensorFromID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5313)
- [`sensor\SDL_GetSensorID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5314) — Получить идентификатор экземпляра датчика.
- [`sensor\SDL_GetSensorName`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5315) — Получить имя датчика, заданное реализацией.
- [`sensor\SDL_GetSensorNameForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5316) — Получить имя датчика, заданное реализацией.
- [`sensor\SDL_GetSensorNonPortableType`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5317) — Получить тип датчика в обозначениях платформы.
- [`sensor\SDL_GetSensorNonPortableTypeForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5318) — Получить тип датчика в обозначениях платформы.
- [`sensor\SDL_GetSensorProperties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5319) — Получить свойства датчика.
- [`sensor\SDL_GetSensorType`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5320) — Получить тип датчика.
- [`sensor\SDL_GetSensorTypeForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5321) — Получить тип датчика.
- [`sensor\SDL_GetSensors`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5322) — Получить список подключённых датчиков.
- [`sensor\SDL_OpenSensor`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5655) — Открыть датчик для использования.
- [`sensor\SDL_UpdateSensors`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6114) — Обновить текущее состояние открытых датчиков.

<a id="purpose-fusion"></a>
## Объединение данных и оценка ориентации

- [`sensor\FusionAhrsGetEarthAcceleration`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L43)
- [`sensor\FusionAhrsGetFlags`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L44)
- [`sensor\FusionAhrsGetGravity`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L45)
- [`sensor\FusionAhrsGetInternalStates`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L46)
- [`sensor\FusionAhrsGetLinearAcceleration`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L47)
- [`sensor\FusionAhrsGetQuaternion`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L48)
- [`sensor\FusionAhrsInitialise`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L49)
- [`sensor\FusionAhrsRestart`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L50)
- [`sensor\FusionAhrsSetHeading`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L51)
- [`sensor\FusionAhrsSetQuaternion`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L52)
- [`sensor\FusionAhrsSetSamplePeriod`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L53)
- [`sensor\FusionAhrsSetSettings`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L54)
- [`sensor\FusionAhrsSkipStartup`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L55)
- [`sensor\FusionAhrsUpdate`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L56)
- [`sensor\FusionAhrsUpdateExternalHeading`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L57)
- [`sensor\FusionAhrsUpdateNoMagnetometer`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L58)
- [`sensor\FusionBiasGetOffset`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L60)
- [`sensor\FusionBiasInitialise`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L61)
- [`sensor\FusionBiasSetOffset`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L62)
- [`sensor\FusionBiasSetSettings`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L63)
- [`sensor\FusionBiasUpdate`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L64)
- [`sensor\FusionCompass`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L65)
- [`sensor\FusionModelInertial`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L71) — Задать модель гироскопа и акселерометра.
- [`sensor\FusionModelMagnetic`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L72)

<a id="purpose-math"></a>
## Векторы, матрицы и кватернионы

- [`sensor\FusionArcSin`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L59) — Получить арксинус значения.
- [`sensor\FusionDegreesToRadians`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L67) — Преобразовать градусы в радианы.
- [`sensor\FusionFastInverseSqrt`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L68) — Вычислить величину, обратную квадратному корню.
- [`sensor\FusionMatrixMultiply`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L69) — Получить произведение матрицы и вектора `M * v`.
- [`sensor\FusionMatrixScale`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L70) — Получить масштабированную матрицу.
- [`sensor\FusionQuaternionAdd`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L73) — Получить сумму двух кватернионов.
- [`sensor\FusionQuaternionHadamard`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L74) — Получить произведение Адамара, вычисляемое поэлементно.
- [`sensor\FusionQuaternionNorm`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L75) — Получить норму кватерниона.
- [`sensor\FusionQuaternionNormSquared`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L76) — Получить квадрат нормы кватерниона.
- [`sensor\FusionQuaternionNormalise`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L77) — Получить нормализованный кватернион.
- [`sensor\FusionQuaternionProduct`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L78) — Получить произведение кватернионов `a * b`.
- [`sensor\FusionQuaternionScale`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L79) — Получить масштабированный кватернион.
- [`sensor\FusionQuaternionSum`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L80) — Получить сумму элементов.
- [`sensor\FusionQuaternionToEuler`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L81) — Преобразовать кватернион в углы Эйлера.
- [`sensor\FusionQuaternionToMatrix`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L82) — Преобразовать кватернион в матрицу вращения.
- [`sensor\FusionQuaternionVectorProduct`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L83) — Получить произведение кватерниона и вектора `q * v`.
- [`sensor\FusionRadiansToDegrees`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L84) — Преобразовать радианы в градусы.
- [`sensor\FusionVectorAdd`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L87) — Получить сумму двух векторов.
- [`sensor\FusionVectorCross`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L88) — Получить векторное произведение `a` и `b`.
- [`sensor\FusionVectorDot`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L89) — Получить скалярное произведение.
- [`sensor\FusionVectorEqual`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L90) — Вернуть `true`, если векторы равны.
- [`sensor\FusionVectorHadamard`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L91) — Получить произведение Адамара, вычисляемое поэлементно.
- [`sensor\FusionVectorIsZero`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L92) — Вернуть `true`, если вектор нулевой.
- [`sensor\FusionVectorNorm`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L93) — Получить длину вектора.
- [`sensor\FusionVectorNormSquared`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L94) — Получить квадрат длины вектора.
- [`sensor\FusionVectorNormalise`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L95) — Получить нормализованный вектор.
- [`sensor\FusionVectorScale`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L96) — Получить масштабированный вектор.
- [`sensor\FusionVectorSubtract`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L97) — Получить разность векторов `a - b`.
- [`sensor\FusionVectorSum`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L98) — Получить сумму элементов.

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

В проверке примера ожидается: `3.141592653589793`.

[Пример и проверка результата](../../docs/core_catalog/bindings/control_extra_fusion.help.lmx)

<a id="purpose-configuration"></a>
## Параметры и события

- [`sensor\FusionConventionToString`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L66)
- [`sensor\FusionRemap`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L85) — Преобразовать оси датчика в систему координат корпуса.
- [`sensor\FusionRemapAlignmentToString`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L86)

[Все группы операторов](../operators.ru.md)
