# Датчики

Датчики — библиотеки Fusion и SDL 3.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `sensor`.

Сначала откройте датчик и получите измерения, затем передайте их оценивателю ориентации с временным шагом. Fusion использует угловую скорость в градусах в секунду и ускорение в `g`; выбранная система координат задаётся настройками.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Fusion | [Справка](../../docs/core_catalog/bindings/control_extra_fusion.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/sensor.lm2#L8) | Оценка ориентации по инерциальным датчикам, операции с векторами и кватернионами. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/sensor.lm2#L1023) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`sensor\CloseSensor`](../../docs/core_catalog/bindings/sensor.lm2#L1260) — Закрыть датчик, открытый через `SDL_OpenSensor()`.
- [`sensor\GetSensorData`](../../docs/core_catalog/bindings/sensor.lm2#L1317) — Получить текущее состояние открытого датчика.
- [`sensor\GetSensorFromID`](../../docs/core_catalog/bindings/sensor.lm2#L1318)
- [`sensor\GetSensorID`](../../docs/core_catalog/bindings/sensor.lm2#L1319) — Получить идентификатор экземпляра датчика.
- [`sensor\GetSensorName`](../../docs/core_catalog/bindings/sensor.lm2#L1320) — Получить имя датчика, заданное реализацией.
- [`sensor\GetSensorNameForID`](../../docs/core_catalog/bindings/sensor.lm2#L1321) — Получить имя датчика, заданное реализацией.
- [`sensor\GetSensorNonPortableType`](../../docs/core_catalog/bindings/sensor.lm2#L1322) — Получить тип датчика в обозначениях платформы.
- [`sensor\GetSensorNonPortableTypeForID`](../../docs/core_catalog/bindings/sensor.lm2#L1323) — Получить тип датчика в обозначениях платформы.
- [`sensor\GetSensorProperties`](../../docs/core_catalog/bindings/sensor.lm2#L1324) — Получить свойства датчика.
- [`sensor\GetSensorType`](../../docs/core_catalog/bindings/sensor.lm2#L1325) — Получить тип датчика.
- [`sensor\GetSensorTypeForID`](../../docs/core_catalog/bindings/sensor.lm2#L1326) — Получить тип датчика.
- [`sensor\GetSensors`](../../docs/core_catalog/bindings/sensor.lm2#L1327) — Получить список подключённых датчиков.
- [`sensor\OpenSensor`](../../docs/core_catalog/bindings/sensor.lm2#L1328) — Открыть датчик для использования.
- [`sensor\UpdateSensors`](../../docs/core_catalog/bindings/sensor.lm2#L1329) — Обновить текущее состояние открытых датчиков.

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

- [`sensor\FusionAhrsGetEarthAcceleration`](../../docs/core_catalog/bindings/sensor.lm2#L1261)
- [`sensor\FusionAhrsGetFlags`](../../docs/core_catalog/bindings/sensor.lm2#L1262)
- [`sensor\FusionAhrsGetGravity`](../../docs/core_catalog/bindings/sensor.lm2#L1263)
- [`sensor\FusionAhrsGetInternalStates`](../../docs/core_catalog/bindings/sensor.lm2#L1264)
- [`sensor\FusionAhrsGetLinearAcceleration`](../../docs/core_catalog/bindings/sensor.lm2#L1265)
- [`sensor\FusionAhrsGetQuaternion`](../../docs/core_catalog/bindings/sensor.lm2#L1266)
- [`sensor\FusionAhrsInitialise`](../../docs/core_catalog/bindings/sensor.lm2#L1267)
- [`sensor\FusionAhrsRestart`](../../docs/core_catalog/bindings/sensor.lm2#L1268)
- [`sensor\FusionAhrsSetHeading`](../../docs/core_catalog/bindings/sensor.lm2#L1269)
- [`sensor\FusionAhrsSetQuaternion`](../../docs/core_catalog/bindings/sensor.lm2#L1270)
- [`sensor\FusionAhrsSetSamplePeriod`](../../docs/core_catalog/bindings/sensor.lm2#L1271)
- [`sensor\FusionAhrsSetSettings`](../../docs/core_catalog/bindings/sensor.lm2#L1272)
- [`sensor\FusionAhrsSkipStartup`](../../docs/core_catalog/bindings/sensor.lm2#L1273)
- [`sensor\FusionAhrsUpdate`](../../docs/core_catalog/bindings/sensor.lm2#L1274)
- [`sensor\FusionAhrsUpdateExternalHeading`](../../docs/core_catalog/bindings/sensor.lm2#L1275)
- [`sensor\FusionAhrsUpdateNoMagnetometer`](../../docs/core_catalog/bindings/sensor.lm2#L1276)
- [`sensor\FusionBiasGetOffset`](../../docs/core_catalog/bindings/sensor.lm2#L1278)
- [`sensor\FusionBiasInitialise`](../../docs/core_catalog/bindings/sensor.lm2#L1279)
- [`sensor\FusionBiasSetOffset`](../../docs/core_catalog/bindings/sensor.lm2#L1280)
- [`sensor\FusionBiasSetSettings`](../../docs/core_catalog/bindings/sensor.lm2#L1281)
- [`sensor\FusionBiasUpdate`](../../docs/core_catalog/bindings/sensor.lm2#L1282)
- [`sensor\FusionCompass`](../../docs/core_catalog/bindings/sensor.lm2#L1283)
- [`sensor\FusionModelInertial`](../../docs/core_catalog/bindings/sensor.lm2#L1289) — Задать модель гироскопа и акселерометра.
- [`sensor\FusionModelMagnetic`](../../docs/core_catalog/bindings/sensor.lm2#L1290)

<a id="purpose-math"></a>
## Векторы, матрицы и кватернионы

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `q`, `m` | Векторы из трёх компонентов, кватернионы и матрицы 3 × 3 в типах Fusion. |
| `s`, `value`, `x` | Скалярный множитель или аргумент числовой операции. |
| `degrees`, `radians` | Угол в градусах/радианах для явного преобразования единиц. |

- [`sensor\FusionArcSin`](../../docs/core_catalog/bindings/sensor.lm2#L1277) — Получить арксинус значения.
- [`sensor\FusionDegreesToRadians`](../../docs/core_catalog/bindings/sensor.lm2#L1285) — Преобразовать градусы в радианы.
- [`sensor\FusionFastInverseSqrt`](../../docs/core_catalog/bindings/sensor.lm2#L1286) — Вычислить величину, обратную квадратному корню.
- [`sensor\FusionMatrixMultiply`](../../docs/core_catalog/bindings/sensor.lm2#L1287) — Получить произведение матрицы и вектора `M * v`.
- [`sensor\FusionMatrixScale`](../../docs/core_catalog/bindings/sensor.lm2#L1288) — Получить масштабированную матрицу.
- [`sensor\FusionQuaternionAdd`](../../docs/core_catalog/bindings/sensor.lm2#L1291) — Получить сумму двух кватернионов.
- [`sensor\FusionQuaternionHadamard`](../../docs/core_catalog/bindings/sensor.lm2#L1292) — Получить произведение Адамара, вычисляемое поэлементно.
- [`sensor\FusionQuaternionNorm`](../../docs/core_catalog/bindings/sensor.lm2#L1293) — Получить норму кватерниона.
- [`sensor\FusionQuaternionNormSquared`](../../docs/core_catalog/bindings/sensor.lm2#L1294) — Получить квадрат нормы кватерниона.
- [`sensor\FusionQuaternionNormalise`](../../docs/core_catalog/bindings/sensor.lm2#L1295) — Получить нормализованный кватернион.
- [`sensor\FusionQuaternionProduct`](../../docs/core_catalog/bindings/sensor.lm2#L1296) — Получить произведение кватернионов `a * b`.
- [`sensor\FusionQuaternionScale`](../../docs/core_catalog/bindings/sensor.lm2#L1297) — Получить масштабированный кватернион.
- [`sensor\FusionQuaternionSum`](../../docs/core_catalog/bindings/sensor.lm2#L1298) — Получить сумму элементов.
- [`sensor\FusionQuaternionToEuler`](../../docs/core_catalog/bindings/sensor.lm2#L1299) — Преобразовать кватернион в углы Эйлера.
- [`sensor\FusionQuaternionToMatrix`](../../docs/core_catalog/bindings/sensor.lm2#L1300) — Преобразовать кватернион в матрицу вращения.
- [`sensor\FusionQuaternionVectorProduct`](../../docs/core_catalog/bindings/sensor.lm2#L1301) — Получить произведение кватерниона и вектора `q * v`.
- [`sensor\FusionRadiansToDegrees`](../../docs/core_catalog/bindings/sensor.lm2#L1302) — Преобразовать радианы в градусы.
- [`sensor\FusionVectorAdd`](../../docs/core_catalog/bindings/sensor.lm2#L1305) — Получить сумму двух векторов.
- [`sensor\FusionVectorCross`](../../docs/core_catalog/bindings/sensor.lm2#L1306) — Получить векторное произведение `a` и `b`.
- [`sensor\FusionVectorDot`](../../docs/core_catalog/bindings/sensor.lm2#L1307) — Получить скалярное произведение.
- [`sensor\FusionVectorEqual`](../../docs/core_catalog/bindings/sensor.lm2#L1308) — Вернуть `true`, если векторы равны.
- [`sensor\FusionVectorHadamard`](../../docs/core_catalog/bindings/sensor.lm2#L1309) — Получить произведение Адамара, вычисляемое поэлементно.
- [`sensor\FusionVectorIsZero`](../../docs/core_catalog/bindings/sensor.lm2#L1310) — Вернуть `true`, если вектор нулевой.
- [`sensor\FusionVectorNorm`](../../docs/core_catalog/bindings/sensor.lm2#L1311) — Получить длину вектора.
- [`sensor\FusionVectorNormSquared`](../../docs/core_catalog/bindings/sensor.lm2#L1312) — Получить квадрат длины вектора.
- [`sensor\FusionVectorNormalise`](../../docs/core_catalog/bindings/sensor.lm2#L1313) — Получить нормализованный вектор.
- [`sensor\FusionVectorScale`](../../docs/core_catalog/bindings/sensor.lm2#L1314) — Получить масштабированный вектор.
- [`sensor\FusionVectorSubtract`](../../docs/core_catalog/bindings/sensor.lm2#L1315) — Получить разность векторов `a - b`.
- [`sensor\FusionVectorSum`](../../docs/core_catalog/bindings/sensor.lm2#L1316) — Получить сумму элементов.

<a id="example-capi_dfee8ba25a523c7d"></a>
### Пример: `sensor\FusionDegreesToRadians`

Перевод 180 градусов в радианы.

```lmx
Examples:
    usage:
        float: degrees 180.0
        return: float
        run:
            return: sensor\FusionDegreesToRadians(degrees := degrees)
```

В CODE этот пример можно вызвать с конкретными аргументами:

```lmx
C99Help_control_extra_fusion\Examples\usage\run(180.0)
```

Результаты по порядку: `3.141592653589793`. Допуск: `0.000001`.


В проверке примера ожидается: `3.141592653589793`.

[Пример на LMX](../../docs/core_catalog/bindings/control_extra_fusion.help.lmx#L43) · [Тест на LMX](../../docs/core_catalog/bindings/control_extra_fusion.help.lmx#L57)


<a id="purpose-configuration"></a>
## Параметры и события

| Аргументы | Назначение и использование |
| --- | --- |
| `alignment`, `convention` | Перестановка/направления осей датчика и координатное соглашение; функции `ToString` возвращают их названия. |
| `sensor` | Трёхкомпонентный вектор показаний Fusion; `FusionRemap` возвращает его с переставленными осями и выбранными знаками. |

- [`sensor\FusionConventionToString`](../../docs/core_catalog/bindings/sensor.lm2#L1284)
- [`sensor\FusionRemap`](../../docs/core_catalog/bindings/sensor.lm2#L1303) — Преобразовать оси датчика в систему координат корпуса.
- [`sensor\FusionRemapAlignmentToString`](../../docs/core_catalog/bindings/sensor.lm2#L1304)

[Все группы операторов](../operators.ru.md)
