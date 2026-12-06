# Датчики

Датчики — библиотеки Fusion и SDL 3.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `sensor`.

Сначала откройте датчик и получите измерения, затем передайте их оценивателю ориентации с временным шагом. Fusion использует угловую скорость в градусах в секунду и ускорение в `g`; выбранная система координат задаётся настройками.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Fusion | [Справка](../../docs/core_catalog/bindings/control_extra_fusion.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/sensor.lm2#L5) | Оценка ориентации по инерциальным датчикам, операции с векторами и кватернионами. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/sensor.lm2#L745) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`sensor\CloseSensor`](../../docs/core_catalog/bindings/sensor.lm2#L885)

  Close a sensor previously opened with SDL_OpenSensor().

  **Форма вызова:**

  ```lm2
  sensor\sdl\CloseSensor(sensor := input_sensor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_sensor.c:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/sensor/SDL_sensor.c#L492) · [SDL_sensor.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L290)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6550226b781facf6).

- [`sensor\GetSensorData`](../../docs/core_catalog/bindings/sensor.lm2#L811)

  Get the current state of an opened sensor.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  sensor\sdl\GetSensorData(sensor := input_sensor; data := input_data; num_values := input_num_values)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_sensor.c:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/sensor/SDL_sensor.c#L475) · [SDL_sensor.h:275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L275)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_35fbd87682928b01).

- [`sensor\GetSensorFromID`](../../docs/core_catalog/bindings/sensor.lm2#L788)

  Return the SDL_Sensor associated with an instance ID.

  **Результат:** an SDL_Sensor object or NULL on failure; call SDL_GetError() for
  more information.

  **Форма вызова:**

  ```lm2
  sensor\sdl\GetSensorFromID(instance_id := input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_sensor.c:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/sensor/SDL_sensor.c#L365) · [SDL_sensor.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L210)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_950165937fc50292).

- [`sensor\GetSensorID`](../../docs/core_catalog/bindings/sensor.lm2#L843)

  Get the instance ID of a sensor.

  **Результат:** the sensor instance ID, or 0 on failure; call SDL_GetError() for
  more information.

  **Форма вызова:**

  ```lm2
  sensor\sdl\GetSensorID(sensor := input_sensor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_sensor.c:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/sensor/SDL_sensor.c#L457) · [SDL_sensor.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L264)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a17c09194c9795fe).

- [`sensor\GetSensorName`](../../docs/core_catalog/bindings/sensor.lm2#L865)

  Get the implementation dependent name of a sensor.

  **Результат:** the sensor name or NULL on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  sensor\sdl\GetSensorName(sensor := input_sensor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_sensor.c:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/sensor/SDL_sensor.c#L403) · [SDL_sensor.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L232)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4a8f8ae1dc5b9b3f).

- [`sensor\GetSensorNameForID`](../../docs/core_catalog/bindings/sensor.lm2#L766)

  Get the implementation dependent name of a sensor.

  **Результат:** the sensor name, or NULL if `instance_id` is not valid.

  **Форма вызова:**

  ```lm2
  sensor\sdl\GetSensorNameForID(instance_id := input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_sensor.c:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/sensor/SDL_sensor.c#L242) · [SDL_sensor.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8966b99c8352ffa6).

- [`sensor\GetSensorNonPortableType`](../../docs/core_catalog/bindings/sensor.lm2#L876)

  Get the platform dependent type of a sensor.

  **Результат:** the sensor platform dependent type, or -1 if `sensor` is NULL.

  **Форма вызова:**

  ```lm2
  sensor\sdl\GetSensorNonPortableType(sensor := input_sensor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_sensor.c:439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/sensor/SDL_sensor.c#L439) · [SDL_sensor.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L254)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7b5a7a1707768e01).

- [`sensor\GetSensorNonPortableTypeForID`](../../docs/core_catalog/bindings/sensor.lm2#L777)

  Get the platform dependent type of a sensor.

  **Результат:** the sensor platform dependent type, or -1 if `instance_id` is not
  valid.

  **Форма вызова:**

  ```lm2
  sensor\sdl\GetSensorNonPortableTypeForID(instance_id := input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_sensor.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L186) · [SDL_sensor.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L197)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_79f4dfc052322398).

- [`sensor\GetSensorProperties`](../../docs/core_catalog/bindings/sensor.lm2#L832)

  Get the properties associated with a sensor.

  **Результат:** a valid property ID on success or 0 on failure; call
  SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  sensor\sdl\GetSensorProperties(sensor := input_sensor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_sensor.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L221) · [SDL_sensor.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L230)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f36eeb82a091742d).

- [`sensor\GetSensorType`](../../docs/core_catalog/bindings/sensor.lm2#L854)

  Get the type of a sensor.

  **Результат:** the SDL_SensorType type, or `SDL_SENSOR_INVALID` if `sensor` is
  NULL.

  **Форма вызова:**

  ```lm2
  sensor\sdl\GetSensorType(sensor := input_sensor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_sensor.c:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/sensor/SDL_sensor.c#L421) · [SDL_sensor.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L243)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cc37b95b3eb3c10d).

- [`sensor\GetSensorTypeForID`](../../docs/core_catalog/bindings/sensor.lm2#L755)

  Get the type of a sensor.

  **Результат:** the SDL_SensorType, or `SDL_SENSOR_INVALID` if `instance_id` is
  not valid.

  **Форма вызова:**

  ```lm2
  sensor\sdl\GetSensorTypeForID(instance_id := input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_sensor.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L173) · [SDL_sensor.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L184)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_00f401ece934abd5).

- [`sensor\GetSensors`](../../docs/core_catalog/bindings/sensor.lm2#L898)

  Get a list of currently connected sensors.

  **Результат:** a 0 terminated array of sensor instance IDs or NULL on failure;
  call SDL_GetError() for more information. This should be freed
  with SDL_free() when it is no longer needed.

  **Форма вызова:**

  ```lm2
  sensor\sdl\GetSensors(count := input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_sensor.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L148) · [SDL_sensor.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L159)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b052d524ffee5cf5).

- [`sensor\OpenSensor`](../../docs/core_catalog/bindings/sensor.lm2#L795)

  Open a sensor for use.

  **Результат:** an SDL_Sensor object or NULL on failure; call SDL_GetError() for
  more information.

  **Форма вызова:**

  ```lm2
  sensor\sdl\OpenSensor(instance_id := input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_sensor.c:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/sensor/SDL_sensor.c#L290) · [SDL_sensor.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L199)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e1136487c5b20fe1).

- [`sensor\UpdateSensors`](../../docs/core_catalog/bindings/sensor.lm2#L820)

  Update the current state of the open sensors.

  **Форма вызова:**

  ```lm2
  sensor\sdl\UpdateSensors()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_sensor.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L299) · [SDL_sensor.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L310)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dffc005f58b07d64).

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

- [`sensor\FusionAhrsGetEarthAcceleration`](../../docs/core_catalog/bindings/sensor.lm2#L81)

  Returns the earth acceleration.

  **Результат:** Earth acceleration in g.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionAhrsGetEarthAcceleration(ahrs := input_ahrs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionAhrs.c:506](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L506) · [FusionAhrs.h:127](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_42ea576fdd179681).

- [`sensor\FusionAhrsGetFlags`](../../docs/core_catalog/bindings/sensor.lm2#L48)

  Returns the flags.

  **Результат:** Flags.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionAhrsGetFlags(ahrs := input_ahrs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionAhrs.c:553](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L553) · [FusionAhrs.h:131](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_8e43735e0344f0a3).

- [`sensor\FusionAhrsGetGravity`](../../docs/core_catalog/bindings/sensor.lm2#L88)

  Returns the direction of gravity.

  **Результат:** Direction of gravity as a unit vector.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionAhrsGetGravity(ahrs := input_ahrs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionAhrs.c:488](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L488) · [FusionAhrs.h:123](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L123)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_be1318cb7cc1a833).

- [`sensor\FusionAhrsGetInternalStates`](../../docs/core_catalog/bindings/sensor.lm2#L59)

  Returns the internal states.

  **Результат:** Internal states.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionAhrsGetInternalStates(ahrs := input_ahrs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionAhrs.c:536](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L536) · [FusionAhrs.h:129](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L129)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_31623832b395a578).

- [`sensor\FusionAhrsGetLinearAcceleration`](../../docs/core_catalog/bindings/sensor.lm2#L95)

  Returns the linear acceleration.

  **Результат:** Linear acceleration in g.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionAhrsGetLinearAcceleration(ahrs := input_ahrs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionAhrs.c:497](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L497) · [FusionAhrs.h:125](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L125)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_3271a64aea65db7a).

- [`sensor\FusionAhrsGetQuaternion`](../../docs/core_catalog/bindings/sensor.lm2#L70)

  Returns the quaternion.

  **Результат:** Quaternion.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionAhrsGetQuaternion(ahrs := input_ahrs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionAhrs.c:470](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L470) · [FusionAhrs.h:119](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_5e37f6e3b0ff843b).

- [`sensor\FusionAhrsInitialise`](../../docs/core_catalog/bindings/sensor.lm2#L13)

  Initialises the AHRS structure.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionAhrsInitialise(ahrs := input_ahrs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionAhrs.c:65](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L65) · [FusionAhrs.h:103](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_c67c71481b79fcca).

- [`sensor\FusionAhrsRestart`](../../docs/core_catalog/bindings/sensor.lm2#L19)

  Restarts the AHRS algorithm.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionAhrsRestart(ahrs := input_ahrs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionAhrs.c:113](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L113) · [FusionAhrs.h:109](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_7ff3f79cec07aebb).

- [`sensor\FusionAhrsSetHeading`](../../docs/core_catalog/bindings/sensor.lm2#L446)

  Sets the heading.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionAhrsSetHeading(ahrs := input_ahrs; heading := input_heading)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionAhrs.c:568](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L568) · [FusionAhrs.h:133](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L133)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_f5c7bea81bbc53e6).

- [`sensor\FusionAhrsSetQuaternion`](../../docs/core_catalog/bindings/sensor.lm2#L470)

  Sets the quaternion.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionAhrsSetQuaternion(ahrs := input_ahrs; quaternion := input_quaternion)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionAhrs.c:479](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L479) · [FusionAhrs.h:121](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_9fa27daae68e38bf).

- [`sensor\FusionAhrsSetSamplePeriod`](../../docs/core_catalog/bindings/sensor.lm2#L458)

  Sets the sample period. The sample period must be approximately equal to the current settings. This function is intended to be called before each algorithm update to compensate for gyroscope sample clock errors.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionAhrsSetSamplePeriod(ahrs := input_ahrs; samplePeriod := input_samplePeriod)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionAhrs.c:102](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L102) · [FusionAhrs.h:107](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_e44944b8c962200d).

- [`sensor\FusionAhrsSetSettings`](../../docs/core_catalog/bindings/sensor.lm2#L388)

  Sets the settings.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionAhrsSetSettings(ahrs := input_ahrs; settings := input_settings)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionAhrs.c:74](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L74) · [FusionAhrs.h:105](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_59fca9fc6c8a3e2f).

- [`sensor\FusionAhrsSkipStartup`](../../docs/core_catalog/bindings/sensor.lm2#L26)

  Skips startup. This function is intended to be called before the first algorithm update when the initial orientation is already known.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionAhrsSkipStartup(ahrs := input_ahrs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionAhrs.c:137](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L137) · [FusionAhrs.h:111](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_78a42c12935d4572).

- [`sensor\FusionAhrsUpdate`](../../docs/core_catalog/bindings/sensor.lm2#L404)

  Updates the AHRS algorithm using the gyroscope, accelerometer, and magnetometer.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionAhrsUpdate(ahrs := input_ahrs; gyroscope := input_gyroscope; accelerometer := input_accelerometer; magnetometer := input_magnetometer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionAhrs.c:147](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L147) · [FusionAhrs.h:113](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L113)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_1cd9124b3ec908f2).

- [`sensor\FusionAhrsUpdateExternalHeading`](../../docs/core_catalog/bindings/sensor.lm2#L420)

  Updates the AHRS algorithm using the gyroscope, accelerometer, and an external measurement of heading.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionAhrsUpdateExternalHeading(ahrs := input_ahrs; gyroscope := input_gyroscope; accelerometer := input_accelerometer; heading := input_heading)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionAhrs.c:442](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L442) · [FusionAhrs.h:117](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_8c2330c4add6a873).

- [`sensor\FusionAhrsUpdateNoMagnetometer`](../../docs/core_catalog/bindings/sensor.lm2#L434)

  Updates the AHRS algorithm using the gyroscope and accelerometer.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionAhrsUpdateNoMagnetometer(ahrs := input_ahrs; gyroscope := input_gyroscope; accelerometer := input_accelerometer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionAhrs.c:427](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L427) · [FusionAhrs.h:115](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_54055d5cdb39db85).

- [`sensor\FusionBiasGetOffset`](../../docs/core_catalog/bindings/sensor.lm2#L107)

  Returns the gyroscope offset.

  **Результат:** Gyroscope offset in degrees per second.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionBiasGetOffset(bias := input_bias)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionBias.c:85](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.c#L85) · [FusionBias.h:53](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_be0112f7c0cc6633).

- [`sensor\FusionBiasInitialise`](../../docs/core_catalog/bindings/sensor.lm2#L36)

  Initialises the bias structure.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionBiasInitialise(bias := input_bias)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionBias.c:33](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.c#L33) · [FusionBias.h:47](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_34fbc5f6932b6c23).

- [`sensor\FusionBiasSetOffset`](../../docs/core_catalog/bindings/sensor.lm2#L497)

  Sets the gyroscope offset.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionBiasSetOffset(bias := input_bias; offset := input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionBias.c:94](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.c#L94) · [FusionBias.h:55](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_9162f777b693ce80).

- [`sensor\FusionBiasSetSettings`](../../docs/core_catalog/bindings/sensor.lm2#L509)

  Sets the settings.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionBiasSetSettings(bias := input_bias; settings := input_settings)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionBias.c:43](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.c#L43) · [FusionBias.h:49](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_dbfb7945985828c5).

- [`sensor\FusionBiasUpdate`](../../docs/core_catalog/bindings/sensor.lm2#L485)

  Updates the bias algorithm and returns the offset-corrected gyroscope. This function must be called for every gyroscope sample at the configured sample rate.

  **Результат:** Offset-corrected gyroscope in degrees per second.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionBiasUpdate(bias := input_bias; gyroscope := input_gyroscope)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionBias.c:54](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.c#L54) · [FusionBias.h:51](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_59c9f5d3e31cdfd0).

- [`sensor\FusionCompass`](../../docs/core_catalog/bindings/sensor.lm2#L643)

  Calculates magnetic heading.

  **Результат:** Magnetic heading in degrees.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionCompass(accelerometer := input_accelerometer; magnetometer := input_magnetometer; convention := input_convention)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionCompass.c:16](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionCompass.c#L16) · [FusionCompass.h:19](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionCompass.h#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_6a728d8d6d52e9bc).

- [`sensor\FusionModelInertial`](../../docs/core_catalog/bindings/sensor.lm2#L599)

  Gyroscope and accelerometer sensor model.

  **Результат:** Calibrated gyroscope or accelerometer.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionModelInertial(uncalibrated := input_uncalibrated; misalignment := input_misalignment; sensitivity := input_sensitivity; offset := input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionModel.h:19](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionModel.h#L19) · [FusionModel.h:27](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionModel.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_aa61c5d1e387690f).

- [`sensor\FusionModelMagnetic`](../../docs/core_catalog/bindings/sensor.lm2#L581)

  Magnetometer sensor model.

  **Результат:** Calibrated magnetometer.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionModelMagnetic(uncalibrated := input_uncalibrated; softIronMatrix := input_softIronMatrix; hardIronOffset := input_hardIronOffset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionModel.h:31](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionModel.h#L31) · [FusionModel.h:38](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionModel.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_4771c47c4edbc4f7).

<a id="purpose-math"></a>
## Векторы, матрицы и кватернионы

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `q`, `m` | Векторы из трёх компонентов, кватернионы и матрицы 3 × 3 в типах Fusion. |
| `s`, `value`, `x` | Скалярный множитель или аргумент числовой операции. |
| `degrees`, `radians` | Угол в градусах/радианах для явного преобразования единиц. |

- [`sensor\FusionArcSin`](../../docs/core_catalog/bindings/sensor.lm2#L364)

  Returns the arc sine of a value. Out of range values are clamped to avoid a NaN result.

  **Результат:** Arc sine of the value.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionArcSin(value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionMath.h:139](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L139) · [FusionMath.h:145](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L145)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_b18000eeb1985988).

- [`sensor\FusionDegreesToRadians`](../../docs/core_catalog/bindings/sensor.lm2#L342)

  Converts degrees to radians.

  **Результат:** Radians.

  **Пример LMX:**

  ```lm2
  sensor\fusion\FusionDegreesToRadians(180.0)
  ```

  Source-grounded example from the component help. Expected result: 3.141592653589793. Execution: NOT_RUN.

  Источник: [FusionMath.h:118](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L118) · [FusionMath.h:123](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L123)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_dfee8ba25a523c7d).

- [`sensor\FusionFastInverseSqrt`](../../docs/core_catalog/bindings/sensor.lm2#L376)

  Calculates the reciprocal of the square root. See https://pizer.wordpress.com/2008/10/12/fast-inverse-square-root/

  **Результат:** Reciprocal of the square root of x.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionFastInverseSqrt(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionMath.h:160](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L160) · [FusionMath.h:166](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L166)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_ec8de1bb8135359f).

- [`sensor\FusionMatrixMultiply`](../../docs/core_catalog/bindings/sensor.lm2#L523)

  Returns the multiplication of a matrix and a vector: M * v.

  **Результат:** Multiplication of a matrix and a vector.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionMatrixMultiply(m := input_m; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionMath.h:506](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L506) · [FusionMath.h:512](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L512)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_759132bf635fd23f).

- [`sensor\FusionMatrixScale`](../../docs/core_catalog/bindings/sensor.lm2#L537)

  Returns a scaled matrix.

  **Результат:** Scaled matrix.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionMatrixScale(m := input_m; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionMath.h:483](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L483) · [FusionMath.h:489](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L489)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_4d7830d7412f265f).

- [`sensor\FusionQuaternionAdd`](../../docs/core_catalog/bindings/sensor.lm2#L133)

  Returns the sum of two quaternions.

  **Результат:** Sum of two quaternions.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionQuaternionAdd(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionMath.h:341](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L341) · [FusionMath.h:347](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L347)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_b4c472f1e46a1b36).

- [`sensor\FusionQuaternionHadamard`](../../docs/core_catalog/bindings/sensor.lm2#L141)

  Returns the Hadamard (element-wise) product.

  **Результат:** Hadamard (element-wise) product.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionQuaternionHadamard(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionMath.h:386](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L386) · [FusionMath.h:392](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L392)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_72c8501d62a919ac).

- [`sensor\FusionQuaternionNorm`](../../docs/core_catalog/bindings/sensor.lm2#L193)

  Returns the quaternion norm.

  **Результат:** Quaternion norm.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionQuaternionNorm(q := input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionMath.h:458](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L458) · [FusionMath.h:463](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L463)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_201b67b38aa81548).

- [`sensor\FusionQuaternionNormSquared`](../../docs/core_catalog/bindings/sensor.lm2#L200)

  Returns the quaternion norm squared.

  **Результат:** Quaternion norm squared.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionQuaternionNormSquared(q := input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionMath.h:449](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L449) · [FusionMath.h:454](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L454)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_75befd6da64c69ed).

- [`sensor\FusionQuaternionNormalise`](../../docs/core_catalog/bindings/sensor.lm2#L182)

  Returns the normalised quaternion.

  **Результат:** Normalised quaternion.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionQuaternionNormalise(q := input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionMath.h:467](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L467) · [FusionMath.h:472](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L472)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_57cacfb8e74f78b1).

- [`sensor\FusionQuaternionProduct`](../../docs/core_catalog/bindings/sensor.lm2#L149)

  Returns the quaternion product: a * b.

  **Результат:** Quaternion product.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionQuaternionProduct(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionMath.h:404](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L404) · [FusionMath.h:410](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L410)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_6ae9c3e734513099).

- [`sensor\FusionQuaternionScale`](../../docs/core_catalog/bindings/sensor.lm2#L565)

  Returns a scaled quaternion.

  **Результат:** Scaled quaternion.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionQuaternionScale(q := input_q; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionMath.h:359](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L359) · [FusionMath.h:365](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L365)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_9555842eeb11ffbf).

- [`sensor\FusionQuaternionSum`](../../docs/core_catalog/bindings/sensor.lm2#L207)

  Returns the sum of the elements.

  **Результат:** Sum of the elements.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionQuaternionSum(q := input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionMath.h:377](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L377) · [FusionMath.h:382](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L382)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_2cf6f6c42310e9ac).

- [`sensor\FusionQuaternionToEuler`](../../docs/core_catalog/bindings/sensor.lm2#L160)

  Converts a quaternion to Euler angles.

  **Результат:** Euler angles.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionQuaternionToEuler(q := input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionMath.h:562](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L562) · [FusionMath.h:571](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L571)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_03c4e193bdcaf6ff).

- [`sensor\FusionQuaternionToMatrix`](../../docs/core_catalog/bindings/sensor.lm2#L171)

  Converts a quaternion to a rotation matrix.

  **Результат:** Rotation matrix.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionQuaternionToMatrix(q := input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionMath.h:530](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L530) · [FusionMath.h:539](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L539)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_e0e0ed3c0b0faf65).

- [`sensor\FusionQuaternionVectorProduct`](../../docs/core_catalog/bindings/sensor.lm2#L551)

  Returns the quaternion-vector product: q * v. The vector is treated as a quaternion with w = 0.

  **Результат:** Quaternion-vector product.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionQuaternionVectorProduct(q := input_q; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionMath.h:426](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L426) · [FusionMath.h:433](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L433)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_be35048c3fefb59e).

- [`sensor\FusionRadiansToDegrees`](../../docs/core_catalog/bindings/sensor.lm2#L353)

  Converts radians to degrees.

  **Результат:** Degrees.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionRadiansToDegrees(radians := input_radians)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionMath.h:127](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L127) · [FusionMath.h:132](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L132)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_35c7a1c25d1d4f6d).

- [`sensor\FusionVectorAdd`](../../docs/core_catalog/bindings/sensor.lm2#L233)

  Returns the sum of two vectors.

  **Результат:** Sum of two vectors.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionVectorAdd(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionMath.h:203](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L203) · [FusionMath.h:209](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L209)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_c7ea014fad2437f9).

- [`sensor\FusionVectorCross`](../../docs/core_catalog/bindings/sensor.lm2#L241)

  Returns the cross product: a cross b.

  **Результат:** Cross product.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionVectorCross(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionMath.h:280](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L280) · [FusionMath.h:286](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L286)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_7889087a92396a4d).

- [`sensor\FusionVectorDot`](../../docs/core_catalog/bindings/sensor.lm2#L283)

  Returns the dot product.

  **Результат:** Dot product.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionVectorDot(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionMath.h:297](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L297) · [FusionMath.h:303](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L303)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_b6b28cbf2b9567e5).

- [`sensor\FusionVectorEqual`](../../docs/core_catalog/bindings/sensor.lm2#L270)

  Returns true if the vectors are equal.

  **Результат:** True if the vectors are equal.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionVectorEqual(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionMath.h:191](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L191) · [FusionMath.h:197](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L197)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_44f740c921eef6bc).

- [`sensor\FusionVectorHadamard`](../../docs/core_catalog/bindings/sensor.lm2#L249)

  Returns the Hadamard (element-wise) product.

  **Результат:** Hadamard (element-wise) product.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionVectorHadamard(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionMath.h:263](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L263) · [FusionMath.h:269](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L269)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_20d9d586701c5734).

- [`sensor\FusionVectorIsZero`](../../docs/core_catalog/bindings/sensor.lm2#L305)

  Returns true if the vector is zero.

  **Результат:** True if the vector is zero.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionVectorIsZero(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionMath.h:182](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L182) · [FusionMath.h:187](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L187)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_dae2363464d74ddf).

- [`sensor\FusionVectorNorm`](../../docs/core_catalog/bindings/sensor.lm2#L316)

  Returns the vector magnitude.

  **Результат:** Vector magnitude.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionVectorNorm(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionMath.h:316](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L316) · [FusionMath.h:321](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L321)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_a9bea39014c06d51).

- [`sensor\FusionVectorNormSquared`](../../docs/core_catalog/bindings/sensor.lm2#L323)

  Returns the vector magnitude squared.

  **Результат:** Vector magnitude squared.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionVectorNormSquared(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionMath.h:307](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L307) · [FusionMath.h:312](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L312)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_a94df8d27e4f179c).

- [`sensor\FusionVectorNormalise`](../../docs/core_catalog/bindings/sensor.lm2#L294)

  Returns the normalised vector.

  **Результат:** Normalised vector.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionVectorNormalise(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionMath.h:325](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L325) · [FusionMath.h:330](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L330)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_0b84d7006acb1d6e).

- [`sensor\FusionVectorScale`](../../docs/core_catalog/bindings/sensor.lm2#L627)

  Returns a scaled vector.

  **Результат:** Scaled vector.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionVectorScale(v := input_v; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionMath.h:237](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L237) · [FusionMath.h:243](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L243)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_be8af8241c0f719e).

- [`sensor\FusionVectorSubtract`](../../docs/core_catalog/bindings/sensor.lm2#L257)

  Returns the subtraction of two vectors: a - b.

  **Результат:** Subtraction of two vectors.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionVectorSubtract(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionMath.h:220](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L220) · [FusionMath.h:226](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L226)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_76a3850b6af6b646).

- [`sensor\FusionVectorSum`](../../docs/core_catalog/bindings/sensor.lm2#L330)

  Returns the sum of the elements.

  **Результат:** Sum of the elements.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionVectorSum(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionMath.h:254](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L254) · [FusionMath.h:259](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L259)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_c46b4c0d52f40eed).

<a id="example-capi_dfee8ba25a523c7d"></a>
### Пример: `sensor\FusionDegreesToRadians`

Перевод 180 градусов в радианы.

```lm2
Examples:
    usage:
        c.lmx_control_extra_fusion_readonly_float_b970c677c6: degrees 180.0
        return: float
        run:
            return: sensor\FusionDegreesToRadians(degrees := degrees)
```

С этими начальными значениями вызов в CODE:

```lm2
C99Help_control_extra_fusion\Examples\usage\run()
```

Проверка ожидает нативный результат: `3.141592653589793 ± 0.000001`.

[Пример LMX](../../docs/core_catalog/bindings/control_extra_fusion.help.lm2#L41) · [Проверка LMX](../../docs/core_catalog/bindings/control_extra_fusion.help.lm2#L53)

Статус исполнения проверок: `NOT_RUN`.

<a id="purpose-configuration"></a>
## Параметры и события

| Аргументы | Назначение и использование |
| --- | --- |
| `alignment`, `convention` | Перестановка/направления осей датчика и координатное соглашение; функции `ToString` возвращают их названия. |
| `sensor` | Трёхкомпонентный вектор показаний Fusion; `FusionRemap` возвращает его с переставленными осями и выбранными знаками. |

- [`sensor\FusionConventionToString`](../../docs/core_catalog/bindings/sensor.lm2#L119)

  Returns a string representation of the earth axes convention.

  **Результат:** String representation of the earth axes convention.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionConventionToString(convention := input_convention)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionConvention.c:15](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionConvention.c#L15) · [FusionConvention.h:26](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionConvention.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_05764c99e17b0f39).

- [`sensor\FusionRemap`](../../docs/core_catalog/bindings/sensor.lm2#L613)

  Remaps the sensor axes to the body frame.

  **Результат:** Sensor remapped to the body frame.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionRemap(sensor := input_sensor; alignment := input_alignment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionRemap.h:60](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionRemap.h#L60) · [FusionRemap.h:66](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionRemap.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_2f13d24f58d1e3fa).

- [`sensor\FusionRemapAlignmentToString`](../../docs/core_catalog/bindings/sensor.lm2#L219)

  Returns a string representation of the alignment.

  **Результат:** String representation of the alignment.

  **Форма вызова:**

  ```lm2
  sensor\fusion\FusionRemapAlignmentToString(alignment := input_alignment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [FusionRemap.c:15](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionRemap.c#L15) · [FusionRemap.h:55](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionRemap.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_6b842cf432c65c1e).

[Все группы операторов](../operators.ru.md)
