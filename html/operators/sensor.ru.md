# Датчики

Датчики — библиотеки Fusion и SDL 3.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `sensor`.

Сначала откройте датчик и получите измерения, затем передайте их оценивателю ориентации с временным шагом. Fusion использует угловую скорость в градусах в секунду и ускорение в `g`; выбранная система координат задаётся настройками.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Fusion | [Справка](../../docs/core_catalog/bindings/control_extra_fusion.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/sensor.lm2#L5) | Оценка ориентации по инерциальным датчикам, операции с векторами и кватернионами. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/sensor.lm2#L884) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`sensor\CloseSensor`](../../docs/core_catalog/bindings/sensor.lm2#L1072)

  Закройте датчик, ранее открытый с помощью SDL_OpenSensor().

  **Форма вызова [`SDL_CloseSensor`](../../docs/core_catalog/bindings/sensor.lm2#L1072):**

  ```lm2
  sensor\sdl\CloseSensor(input_sensor)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Закройте датчик, ранее открытый с помощью SDL_OpenSensor().

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_sensor.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=ru#line-495)

  Источник: [SDL_sensor.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=ru#line-492) · [SDL_sensor.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_sensor.h&lang=ru#line-290) · [Адаптер LMX: sensor.lm2:1067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-1067)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6550226b781facf6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CloseSensor](https://wiki.libsdl.org/SDL3/SDL_CloseSensor) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`sensor\GetSensorData`](../../docs/core_catalog/bindings/sensor.lm2#L998)

  Получить текущее состояние открытого датчика.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetSensorData`](../../docs/core_catalog/bindings/sensor.lm2#L998):**

  ```lm2
  sensor\sdl\GetSensorData(input_sensor input_data input_num_values)
  ```

  <a id="worked-capi_35fbd87682928b01"></a>
  **Пример на LMX · `SDL_GetSensorData`**

  Получим три показания открытого датчика ускорения. В `axes` подготовлен буфер для трёх чисел типа `float`.

  ```lm2
  int: dimensions := 3
  native_bool: ready := sensor\sdl\GetSensorData(accelerometer axes dimensions)
  ```

  При успехе в буфере будут значения по осям X, Y и Z. Если `ready` ложно, использовать данные как новое измерение нельзя.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Количество значений и интерпретация данных зависят от датчика.

  Получить текущее состояние этого датчика

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_sensor.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=ru#line-478)

  Источник: [SDL_sensor.c:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=ru#line-475) · [SDL_sensor.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_sensor.h&lang=ru#line-275) · [Адаптер LMX: sensor.lm2:987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-987)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_35fbd87682928b01).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetSensorData](https://wiki.libsdl.org/SDL3/SDL_GetSensorData) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`sensor\GetSensorFromID`](../../docs/core_catalog/bindings/sensor.lm2#L963)

  Верните SDL_Sensor, связанный с instance ID.

  **Результат:** object SDL_Sensor или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetSensorFromID`](../../docs/core_catalog/bindings/sensor.lm2#L963):**

  ```lm2
  sensor\sdl\GetSensorFromID(input_instance_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Найдите SDL_Sensor, которому принадлежит этот идентификатор instance.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_sensor.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=ru#line-368)

  Источник: [SDL_sensor.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=ru#line-365) · [SDL_sensor.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_sensor.h&lang=ru#line-210) · [Адаптер LMX: sensor.lm2:956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-956)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_950165937fc50292).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetSensorFromID](https://wiki.libsdl.org/SDL3/SDL_GetSensorFromID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`sensor\GetSensorID`](../../docs/core_catalog/bindings/sensor.lm2#L1030)

  Получите instance ID датчика.

  **Результат:** instance датчика ID или 0 в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetSensorID`](../../docs/core_catalog/bindings/sensor.lm2#L1030):**

  ```lm2
  sensor\sdl\GetSensorID(input_sensor)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получите идентификатор instance для этого открытого датчика

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_sensor.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=ru#line-460)

  Источник: [SDL_sensor.c:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=ru#line-457) · [SDL_sensor.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_sensor.h&lang=ru#line-264) · [Адаптер LMX: sensor.lm2:1023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-1023)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a17c09194c9795fe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetSensorID](https://wiki.libsdl.org/SDL3/SDL_GetSensorID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`sensor\GetSensorName`](../../docs/core_catalog/bindings/sensor.lm2#L1052)

  Получите имя датчика, зависящее от реализации.

  **Результат:** название датчика или NULL в случае неисправности; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetSensorName`](../../docs/core_catalog/bindings/sensor.lm2#L1052):**

  ```lm2
  sensor\sdl\GetSensorName(input_sensor)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получите понятное имя этого датчика

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_sensor.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=ru#line-406)

  Источник: [SDL_sensor.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=ru#line-403) · [SDL_sensor.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_sensor.h&lang=ru#line-232) · [Адаптер LMX: sensor.lm2:1045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-1045)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4a8f8ae1dc5b9b3f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetSensorName](https://wiki.libsdl.org/SDL3/SDL_GetSensorName) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`sensor\GetSensorNameForID`](../../docs/core_catalog/bindings/sensor.lm2#L941)

  Получите имя датчика, зависящее от реализации.

  **Результат:** имя датчика или NULL, если `instance_id` недействителен.

  **Форма вызова [`SDL_GetSensorNameForID`](../../docs/core_catalog/bindings/sensor.lm2#L941):**

  ```lm2
  sensor\sdl\GetSensorNameForID(input_instance_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это можно вызвать до открытия каких-либо датчиков.

  Получить зависящее от реализации имя датчика

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_sensor.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=ru#line-245)

  Источник: [SDL_sensor.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=ru#line-242) · [SDL_sensor.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_sensor.h&lang=ru#line-161) · [Адаптер LMX: sensor.lm2:934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-934)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8966b99c8352ffa6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetSensorNameForID](https://wiki.libsdl.org/SDL3/SDL_GetSensorNameForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`sensor\GetSensorNonPortableType`](../../docs/core_catalog/bindings/sensor.lm2#L1063)

  Получите type датчика, зависящий от платформы.

  **Результат:** type, зависящий от платформы датчика, или -1, если `sensor` — NULL.

  **Форма вызова [`SDL_GetSensorNonPortableType`](../../docs/core_catalog/bindings/sensor.lm2#L1063):**

  ```lm2
  sensor\sdl\GetSensorNonPortableType(input_sensor)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получите type этого датчика, зависящий от платформы.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_sensor.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=ru#line-442)

  Источник: [SDL_sensor.c:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=ru#line-439) · [SDL_sensor.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_sensor.h&lang=ru#line-254) · [Адаптер LMX: sensor.lm2:1056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-1056)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7b5a7a1707768e01).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetSensorNonPortableType](https://wiki.libsdl.org/SDL3/SDL_GetSensorNonPortableType) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`sensor\GetSensorNonPortableTypeForID`](../../docs/core_catalog/bindings/sensor.lm2#L952)

  Получите type датчика, зависящий от платформы.

  **Результат:** type, зависящий от платформы датчика, или -1, если `instance_id` недействителен.

  **Форма вызова [`SDL_GetSensorNonPortableTypeForID`](../../docs/core_catalog/bindings/sensor.lm2#L952):**

  ```lm2
  sensor\sdl\GetSensorNonPortableTypeForID(input_instance_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это можно вызвать до открытия каких-либо датчиков.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_sensor.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=ru#line-275)

  Источник: [SDL_sensor.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_sensor.h&lang=ru#line-186) · [Адаптер LMX: sensor.lm2:945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-945) · [SDL_sensor.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_sensor.h&lang=ru#line-197) · [Адаптер LMX: sensor.lm2:945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-945)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_79f4dfc052322398).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetSensorNonPortableTypeForID](https://wiki.libsdl.org/SDL3/SDL_GetSensorNonPortableTypeForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`sensor\GetSensorProperties`](../../docs/core_catalog/bindings/sensor.lm2#L1019)

  Получите свойства, связанные с датчиком.

  **Результат:** допустимое свойство ID в случае успеха или 0 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetSensorProperties`](../../docs/core_catalog/bindings/sensor.lm2#L1019):**

  ```lm2
  sensor\sdl\GetSensorProperties(input_sensor)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_sensor.c:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=ru#line-385)

  Источник: [SDL_sensor.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_sensor.h&lang=ru#line-221) · [Адаптер LMX: sensor.lm2:1012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-1012) · [SDL_sensor.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_sensor.h&lang=ru#line-230) · [Адаптер LMX: sensor.lm2:1012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-1012)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f36eeb82a091742d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetSensorProperties](https://wiki.libsdl.org/SDL3/SDL_GetSensorProperties) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`sensor\GetSensorType`](../../docs/core_catalog/bindings/sensor.lm2#L1041)

  Получите type датчика.

  **Результат:** type SDL_SensorType или `SDL_SENSOR_INVALID`, если `sensor` равен NULL.

  **Форма вызова [`SDL_GetSensorType`](../../docs/core_catalog/bindings/sensor.lm2#L1041):**

  ```lm2
  sensor\sdl\GetSensorType(input_sensor)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Узнать type этого датчика

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_sensor.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=ru#line-424)

  Источник: [SDL_sensor.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=ru#line-421) · [SDL_sensor.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_sensor.h&lang=ru#line-243) · [Адаптер LMX: sensor.lm2:1034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-1034)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cc37b95b3eb3c10d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetSensorType](https://wiki.libsdl.org/SDL3/SDL_GetSensorType) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`sensor\GetSensorTypeForID`](../../docs/core_catalog/bindings/sensor.lm2#L930)

  Получите type датчика.

  **Результат:** SDL_SensorType или `SDL_SENSOR_INVALID`, если `instance_id` недействителен.

  **Форма вызова [`SDL_GetSensorTypeForID`](../../docs/core_catalog/bindings/sensor.lm2#L930):**

  ```lm2
  sensor\sdl\GetSensorTypeForID(input_instance_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это можно вызвать до открытия каких-либо датчиков.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_sensor.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=ru#line-260)

  Источник: [SDL_sensor.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_sensor.h&lang=ru#line-173) · [Адаптер LMX: sensor.lm2:923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-923) · [SDL_sensor.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_sensor.h&lang=ru#line-184) · [Адаптер LMX: sensor.lm2:923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-923)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_00f401ece934abd5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetSensorTypeForID](https://wiki.libsdl.org/SDL3/SDL_GetSensorTypeForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`sensor\GetSensors`](../../docs/core_catalog/bindings/sensor.lm2#L1085)

  Получите список подключенных в данный момент датчиков.

  **Результат:** array ID instance sensors, завершающийся 0, либо NULL при ошибке; дополнительные сведения можно получить вызовом SDL_GetError(). Когда array больше не нужен, его следует освободить через SDL_free().

  **Форма вызова [`SDL_GetSensors`](../../docs/core_catalog/bindings/sensor.lm2#L1085):**

  ```lm2
  sensor\sdl\GetSensors(input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_sensor.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=ru#line-177)

  Источник: [SDL_sensor.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_sensor.h&lang=ru#line-148) · [Адаптер LMX: sensor.lm2:1077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-1077) · [SDL_sensor.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_sensor.h&lang=ru#line-159) · [Адаптер LMX: sensor.lm2:1077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-1077)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b052d524ffee5cf5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetSensors](https://wiki.libsdl.org/SDL3/SDL_GetSensors) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`sensor\OpenSensor`](../../docs/core_catalog/bindings/sensor.lm2#L970)

  Откройте датчик для использования.

  **Результат:** object SDL_Sensor или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_OpenSensor`](../../docs/core_catalog/bindings/sensor.lm2#L970):**

  ```lm2
  sensor\sdl\OpenSensor(input_instance_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Откройте датчик для использования — index, передаваемый в качестве argument, относится к N-му датчику в системе.  Этот index представляет собой значение, которое будет идентифицировать этот датчик в будущих событиях датчика.

  Эта function возвращает идентификатор датчика или NULL, если произошла ошибка.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_sensor.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=ru#line-297)

  Источник: [SDL_sensor.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=ru#line-290) · [SDL_sensor.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_sensor.h&lang=ru#line-199) · [Адаптер LMX: sensor.lm2:956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-956)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e1136487c5b20fe1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_OpenSensor](https://wiki.libsdl.org/SDL3/SDL_OpenSensor) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`sensor\UpdateSensors`](../../docs/core_catalog/bindings/sensor.lm2#L1007)

  Обновите текущее состояние открытых датчиков.

  **Форма вызова [`SDL_UpdateSensors`](../../docs/core_catalog/bindings/sensor.lm2#L1007):**

  ```lm2
  sensor\sdl\UpdateSensors()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это автоматически вызывается event loop, если события датчика включены.

  Это необходимо вызвать из thread, который инициализировал подсистему датчика.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_sensor.c:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=ru#line-602)

  Источник: [SDL_sensor.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_sensor.h&lang=ru#line-299) · [Адаптер LMX: sensor.lm2:1002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-1002) · [SDL_sensor.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_sensor.h&lang=ru#line-310) · [Адаптер LMX: sensor.lm2:1002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-1002)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dffc005f58b07d64).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_UpdateSensors](https://wiki.libsdl.org/SDL3/SDL_UpdateSensors) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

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

- [`sensor\FusionAhrsGetEarthAcceleration`](../../docs/core_catalog/bindings/sensor.lm2#L225)

  Возвращает ускорение земли.

  **Результат:** Ускорение Земли в g.

  **Форма вызова [`FusionAhrsGetEarthAcceleration`](../../docs/core_catalog/bindings/sensor.lm2#L225):**

  ```lm2
  sensor\fusion\FusionAhrsGetEarthAcceleration(input_ahrs)
  ```

  **Реализация C:** [FusionAhrs.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-511)

  Источник: [FusionAhrs.c:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-506) · [FusionAhrs.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-127) · [Адаптер LMX: sensor.lm2:218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-218)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_42ea576fdd179681).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionAhrs.h:127 (fusion: FusionAhrsGetEarthAcceleration)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-127) · [Адаптер LMX: sensor.lm2:218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-218)

- [`sensor\FusionAhrsGetFlags`](../../docs/core_catalog/bindings/sensor.lm2#L192)

  Возвращает flag.

  **Результат:** flag.

  **Форма вызова [`FusionAhrsGetFlags`](../../docs/core_catalog/bindings/sensor.lm2#L192):**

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

  **Реализация C:** [FusionAhrs.c:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-558)

  Источник: [FusionAhrs.c:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-553) · [FusionAhrs.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-131) · [Адаптер LMX: sensor.lm2:185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-185)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_8e43735e0344f0a3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionAhrs.h:131 (fusion: FusionAhrsGetFlags)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-131) · [Адаптер LMX: sensor.lm2:185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-185)

- [`sensor\FusionAhrsGetGravity`](../../docs/core_catalog/bindings/sensor.lm2#L232)

  Возвращает направление силы тяжести.

  **Результат:** Направление силы тяжести как единичный вектор.

  **Форма вызова [`FusionAhrsGetGravity`](../../docs/core_catalog/bindings/sensor.lm2#L232):**

  ```lm2
  sensor\fusion\FusionAhrsGetGravity(input_ahrs)
  ```

  **Реализация C:** [FusionAhrs.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-493)

  Источник: [FusionAhrs.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-488) · [FusionAhrs.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-123) · [Адаптер LMX: sensor.lm2:218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-218)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_be1318cb7cc1a833).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionAhrs.h:123 (fusion: FusionAhrsGetGravity)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-123) · [Адаптер LMX: sensor.lm2:218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-218)

- [`sensor\FusionAhrsGetInternalStates`](../../docs/core_catalog/bindings/sensor.lm2#L203)

  Возвращает внутренние состояния.

  **Результат:** Внутренние состояния.

  **Форма вызова [`FusionAhrsGetInternalStates`](../../docs/core_catalog/bindings/sensor.lm2#L203):**

  ```lm2
  sensor\fusion\FusionAhrsGetInternalStates(input_ahrs)
  ```

  **Реализация C:** [FusionAhrs.c:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-541)

  Источник: [FusionAhrs.c:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-536) · [FusionAhrs.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-129) · [Адаптер LMX: sensor.lm2:196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-196)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_31623832b395a578).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionAhrs.h:129 (fusion: FusionAhrsGetInternalStates)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-129) · [Адаптер LMX: sensor.lm2:196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-196)

- [`sensor\FusionAhrsGetLinearAcceleration`](../../docs/core_catalog/bindings/sensor.lm2#L239)

  Возвращает линейное ускорение.

  **Результат:** Линейное ускорение в g.

  **Форма вызова [`FusionAhrsGetLinearAcceleration`](../../docs/core_catalog/bindings/sensor.lm2#L239):**

  ```lm2
  sensor\fusion\FusionAhrsGetLinearAcceleration(input_ahrs)
  ```

  **Реализация C:** [FusionAhrs.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-502)

  Источник: [FusionAhrs.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-497) · [FusionAhrs.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-125) · [Адаптер LMX: sensor.lm2:218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-218)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_3271a64aea65db7a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionAhrs.h:125 (fusion: FusionAhrsGetLinearAcceleration)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-125) · [Адаптер LMX: sensor.lm2:218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-218)

- [`sensor\FusionAhrsGetQuaternion`](../../docs/core_catalog/bindings/sensor.lm2#L214)

  Возвращает кватернион.

  **Результат:** Кватернион.

  **Форма вызова [`FusionAhrsGetQuaternion`](../../docs/core_catalog/bindings/sensor.lm2#L214):**

  ```lm2
  sensor\fusion\FusionAhrsGetQuaternion(input_ahrs)
  ```

  **Реализация C:** [FusionAhrs.c:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-475)

  Источник: [FusionAhrs.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-470) · [FusionAhrs.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-119) · [Адаптер LMX: sensor.lm2:207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-207)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_5e37f6e3b0ff843b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionAhrs.h:119 (fusion: FusionAhrsGetQuaternion)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-119) · [Адаптер LMX: sensor.lm2:207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-207)

- [`sensor\FusionAhrsInitialise`](../../docs/core_catalog/bindings/sensor.lm2#L61)

  Инициализирует structure AHRS.

  **Форма вызова [`FusionAhrsInitialise`](../../docs/core_catalog/bindings/sensor.lm2#L61):**

  ```lm2
  sensor\fusion\FusionAhrsInitialise(input_ahrs)
  ```

  **Реализация C:** [FusionAhrs.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-69)

  Источник: [FusionAhrs.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-65) · [FusionAhrs.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-103) · [Адаптер LMX: sensor.lm2:56](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-56)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_c67c71481b79fcca).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionAhrs.h:103 (fusion: FusionAhrsInitialise)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-103) · [Адаптер LMX: sensor.lm2:56](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-56)

- [`sensor\FusionAhrsRestart`](../../docs/core_catalog/bindings/sensor.lm2#L67)

  Перезапускает алгоритм AHRS.

  **Форма вызова [`FusionAhrsRestart`](../../docs/core_catalog/bindings/sensor.lm2#L67):**

  ```lm2
  sensor\fusion\FusionAhrsRestart(input_ahrs)
  ```

  **Реализация C:** [FusionAhrs.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-117)

  Источник: [FusionAhrs.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-113) · [FusionAhrs.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-109) · [Адаптер LMX: sensor.lm2:56](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-56)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_7ff3f79cec07aebb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionAhrs.h:109 (fusion: FusionAhrsRestart)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-109) · [Адаптер LMX: sensor.lm2:56](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-56)

- [`sensor\FusionAhrsSetHeading`](../../docs/core_catalog/bindings/sensor.lm2#L594)

  Устанавливает заголовок.

  **Форма вызова [`FusionAhrsSetHeading`](../../docs/core_catalog/bindings/sensor.lm2#L594):**

  ```lm2
  sensor\fusion\FusionAhrsSetHeading(input_ahrs input_heading)
  ```

  **Реализация C:** [FusionAhrs.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-573)

  Источник: [FusionAhrs.c:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-568) · [FusionAhrs.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-133) · [Адаптер LMX: sensor.lm2:587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-587)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_f5c7bea81bbc53e6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionAhrs.h:133 (fusion: FusionAhrsSetHeading)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-133) · [Адаптер LMX: sensor.lm2:587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-587)

- [`sensor\FusionAhrsSetQuaternion`](../../docs/core_catalog/bindings/sensor.lm2#L540)

  Устанавливает кватернион.

  **Форма вызова [`FusionAhrsSetQuaternion`](../../docs/core_catalog/bindings/sensor.lm2#L540):**

  ```lm2
  sensor\fusion\FusionAhrsSetQuaternion(input_ahrs input_quaternion)
  ```

  **Реализация C:** [FusionAhrs.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-484)

  Источник: [FusionAhrs.c:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-479) · [FusionAhrs.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-121) · [Адаптер LMX: sensor.lm2:533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-533)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_9fa27daae68e38bf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionAhrs.h:121 (fusion: FusionAhrsSetQuaternion)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-121) · [Адаптер LMX: sensor.lm2:533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-533)

- [`sensor\FusionAhrsSetSamplePeriod`](../../docs/core_catalog/bindings/sensor.lm2#L606)

  Устанавливает период выборки. Период выборки должен быть примерно равен текущим настройкам. Эта function предназначена для вызова перед каждым обновлением алгоритма для компенсации ошибок тактовой частоты выборки гироскопа.

  **Форма вызова [`FusionAhrsSetSamplePeriod`](../../docs/core_catalog/bindings/sensor.lm2#L606):**

  ```lm2
  sensor\fusion\FusionAhrsSetSamplePeriod(input_ahrs input_samplePeriod)
  ```

  **Реализация C:** [FusionAhrs.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-109)

  Источник: [FusionAhrs.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-102) · [FusionAhrs.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-107) · [Адаптер LMX: sensor.lm2:598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-598)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_e44944b8c962200d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionAhrs.h:107 (fusion: FusionAhrsSetSamplePeriod)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-107) · [Адаптер LMX: sensor.lm2:598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-598)

- [`sensor\FusionAhrsSetSettings`](../../docs/core_catalog/bindings/sensor.lm2#L528)

  Устанавливает настройки.

  **Форма вызова [`FusionAhrsSetSettings`](../../docs/core_catalog/bindings/sensor.lm2#L528):**

  ```lm2
  sensor\fusion\FusionAhrsSetSettings(input_ahrs input_settings)
  ```

  **Реализация C:** [FusionAhrs.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-79)

  Источник: [FusionAhrs.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-74) · [FusionAhrs.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-105) · [Адаптер LMX: sensor.lm2:521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-521)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_59fca9fc6c8a3e2f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionAhrs.h:105 (fusion: FusionAhrsSetSettings)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-105) · [Адаптер LMX: sensor.lm2:521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-521)

- [`sensor\FusionAhrsSkipStartup`](../../docs/core_catalog/bindings/sensor.lm2#L74)

  Пропускает запуск. Эта function предназначена для вызова перед первым обновлением алгоритма, когда начальная ориентация уже известна.

  **Форма вызова [`FusionAhrsSkipStartup`](../../docs/core_catalog/bindings/sensor.lm2#L74):**

  ```lm2
  sensor\fusion\FusionAhrsSkipStartup(input_ahrs)
  ```

  **Реализация C:** [FusionAhrs.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-142)

  Источник: [FusionAhrs.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-137) · [FusionAhrs.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-111) · [Адаптер LMX: sensor.lm2:56](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-56)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_78a42c12935d4572).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionAhrs.h:111 (fusion: FusionAhrsSkipStartup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-111) · [Адаптер LMX: sensor.lm2:56](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-56)

- [`sensor\FusionAhrsUpdate`](../../docs/core_catalog/bindings/sensor.lm2#L567)

  Обновляет алгоритм AHRS с использованием гироскопа, акселерометра и магнитометра.

  **Форма вызова [`FusionAhrsUpdate`](../../docs/core_catalog/bindings/sensor.lm2#L567):**

  ```lm2
  sensor\fusion\FusionAhrsUpdate(input_ahrs input_gyroscope input_accelerometer input_magnetometer)
  ```

  **Реализация C:** [FusionAhrs.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-155)

  Источник: [FusionAhrs.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-147) · [FusionAhrs.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-113) · [Адаптер LMX: sensor.lm2:558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-558)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_1cd9124b3ec908f2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionAhrs.h:113 (fusion: FusionAhrsUpdate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-113) · [Адаптер LMX: sensor.lm2:558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-558)

- [`sensor\FusionAhrsUpdateExternalHeading`](../../docs/core_catalog/bindings/sensor.lm2#L582)

  Обновляет алгоритм AHRS с использованием гироскопа, акселерометра и внешнего измерения курса.

  **Форма вызова [`FusionAhrsUpdateExternalHeading`](../../docs/core_catalog/bindings/sensor.lm2#L582):**

  ```lm2
  sensor\fusion\FusionAhrsUpdateExternalHeading(input_ahrs input_gyroscope input_accelerometer input_heading)
  ```

  **Реализация C:** [FusionAhrs.c:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-450)

  Источник: [FusionAhrs.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-442) · [FusionAhrs.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-117) · [Адаптер LMX: sensor.lm2:572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-572)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_8c2330c4add6a873).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionAhrs.h:117 (fusion: FusionAhrsUpdateExternalHeading)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-117) · [Адаптер LMX: sensor.lm2:572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-572)

- [`sensor\FusionAhrsUpdateNoMagnetometer`](../../docs/core_catalog/bindings/sensor.lm2#L553)

  Обновляет алгоритм AHRS с использованием гироскопа и акселерометра.

  **Форма вызова [`FusionAhrsUpdateNoMagnetometer`](../../docs/core_catalog/bindings/sensor.lm2#L553):**

  ```lm2
  sensor\fusion\FusionAhrsUpdateNoMagnetometer(input_ahrs input_gyroscope input_accelerometer)
  ```

  **Реализация C:** [FusionAhrs.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-433)

  Источник: [FusionAhrs.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-427) · [FusionAhrs.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-115) · [Адаптер LMX: sensor.lm2:545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-545)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_54055d5cdb39db85).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionAhrs.h:115 (fusion: FusionAhrsUpdateNoMagnetometer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=ru#line-115) · [Адаптер LMX: sensor.lm2:545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-545)

- [`sensor\FusionBiasGetOffset`](../../docs/core_catalog/bindings/sensor.lm2#L251)

  Возвращает offset гироскопа.

  **Результат:** offset гироскопа в градусах в секунду.

  **Форма вызова [`FusionBiasGetOffset`](../../docs/core_catalog/bindings/sensor.lm2#L251):**

  ```lm2
  sensor\fusion\FusionBiasGetOffset(input_bias)
  ```

  **Реализация C:** [FusionBias.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=ru#line-90)

  Источник: [FusionBias.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=ru#line-85) · [FusionBias.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.h&lang=ru#line-53) · [Адаптер LMX: sensor.lm2:244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-244)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_be0112f7c0cc6633).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionBias.h:53 (fusion: FusionBiasGetOffset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.h&lang=ru#line-53) · [Адаптер LMX: sensor.lm2:244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-244)

- [`sensor\FusionBiasInitialise`](../../docs/core_catalog/bindings/sensor.lm2#L108)

  Инициализирует structure смещения.

  **Форма вызова [`FusionBiasInitialise`](../../docs/core_catalog/bindings/sensor.lm2#L108):**

  ```lm2
  sensor\fusion\FusionBiasInitialise(input_bias)
  ```

  **Реализация C:** [FusionBias.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=ru#line-37)

  Источник: [FusionBias.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=ru#line-33) · [FusionBias.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.h&lang=ru#line-47) · [Адаптер LMX: sensor.lm2:103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-103)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_34fbc5f6932b6c23).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionBias.h:47 (fusion: FusionBiasInitialise)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.h&lang=ru#line-47) · [Адаптер LMX: sensor.lm2:103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-103)

- [`sensor\FusionBiasSetOffset`](../../docs/core_catalog/bindings/sensor.lm2#L645)

  Устанавливает offset гироскопа.

  **Форма вызова [`FusionBiasSetOffset`](../../docs/core_catalog/bindings/sensor.lm2#L645):**

  ```lm2
  sensor\fusion\FusionBiasSetOffset(input_bias input_offset)
  ```

  **Реализация C:** [FusionBias.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=ru#line-99)

  Источник: [FusionBias.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=ru#line-94) · [FusionBias.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.h&lang=ru#line-55) · [Адаптер LMX: sensor.lm2:638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-638)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_9162f777b693ce80).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionBias.h:55 (fusion: FusionBiasSetOffset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.h&lang=ru#line-55) · [Адаптер LMX: sensor.lm2:638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-638)

- [`sensor\FusionBiasSetSettings`](../../docs/core_catalog/bindings/sensor.lm2#L633)

  Устанавливает настройки.

  **Форма вызова [`FusionBiasSetSettings`](../../docs/core_catalog/bindings/sensor.lm2#L633):**

  ```lm2
  sensor\fusion\FusionBiasSetSettings(input_bias input_settings)
  ```

  **Реализация C:** [FusionBias.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=ru#line-48)

  Источник: [FusionBias.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=ru#line-43) · [FusionBias.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.h&lang=ru#line-49) · [Адаптер LMX: sensor.lm2:626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-626)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_dbfb7945985828c5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionBias.h:49 (fusion: FusionBiasSetSettings)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.h&lang=ru#line-49) · [Адаптер LMX: sensor.lm2:626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-626)

- [`sensor\FusionBiasUpdate`](../../docs/core_catalog/bindings/sensor.lm2#L621)

  Обновляет алгоритм offset и возвращает гироскоп с коррекцией offset. Эту function необходимо вызывать для каждой выборки гироскопа с настроенной частотой выборки.

  **Результат:** Гироскоп с поправкой на offset в градусах в секунду.

  **Форма вызова [`FusionBiasUpdate`](../../docs/core_catalog/bindings/sensor.lm2#L621):**

  ```lm2
  sensor\fusion\FusionBiasUpdate(input_bias input_gyroscope)
  ```

  **Реализация C:** [FusionBias.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=ru#line-62)

  Источник: [FusionBias.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=ru#line-54) · [FusionBias.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.h&lang=ru#line-51) · [Адаптер LMX: sensor.lm2:611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-611)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_59c9f5d3e31cdfd0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionBias.h:51 (fusion: FusionBiasUpdate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.h&lang=ru#line-51) · [Адаптер LMX: sensor.lm2:611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-611)

- [`sensor\FusionCompass`](../../docs/core_catalog/bindings/sensor.lm2#L763)

  Вычисляет магнитный курс.

  **Результат:** Магнитный курс в градусах.

  **Форма вызова [`FusionCompass`](../../docs/core_catalog/bindings/sensor.lm2#L763):**

  ```lm2
  sensor\fusion\FusionCompass(input_accelerometer input_magnetometer input_convention)
  ```

  **Реализация C:** [FusionCompass.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionCompass.c&lang=ru#line-23)

  Источник: [FusionCompass.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionCompass.c&lang=ru#line-16) · [FusionCompass.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionCompass.h&lang=ru#line-19) · [Адаптер LMX: sensor.lm2:753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-753)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_6a728d8d6d52e9bc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion](https://github.com/xioTechnologies/Fusion)

- [`sensor\FusionModelInertial`](../../docs/core_catalog/bindings/sensor.lm2#L734)

  Модель датчика гироскопа и акселерометра.

  **Результат:** Калиброванный гироскоп или акселерометр.

  **Форма вызова [`FusionModelInertial`](../../docs/core_catalog/bindings/sensor.lm2#L734):**

  ```lm2
  sensor\fusion\FusionModelInertial(input_uncalibrated input_misalignment input_sensitivity input_offset)
  ```

  **Реализация в заголовке:** [FusionModel.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionModel.h&lang=ru#line-27) · [Адаптер LMX: sensor.lm2:722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-722)

  Источник: [FusionModel.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionModel.h&lang=ru#line-19) · [Адаптер LMX: sensor.lm2:722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-722) · [FusionModel.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionModel.h&lang=ru#line-27) · [Адаптер LMX: sensor.lm2:722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-722)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_aa61c5d1e387690f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion](https://github.com/xioTechnologies/Fusion)

- [`sensor\FusionModelMagnetic`](../../docs/core_catalog/bindings/sensor.lm2#L717)

  Модель датчика магнитометра.

  **Результат:** Калиброванный магнитометр.

  **Форма вызова [`FusionModelMagnetic`](../../docs/core_catalog/bindings/sensor.lm2#L717):**

  ```lm2
  sensor\fusion\FusionModelMagnetic(input_uncalibrated input_softIronMatrix input_hardIronOffset)
  ```

  **Реализация в заголовке:** [FusionModel.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionModel.h&lang=ru#line-38) · [Адаптер LMX: sensor.lm2:706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-706)

  Источник: [FusionModel.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionModel.h&lang=ru#line-31) · [Адаптер LMX: sensor.lm2:706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-706) · [FusionModel.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionModel.h&lang=ru#line-38) · [Адаптер LMX: sensor.lm2:706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-706)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_4771c47c4edbc4f7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion](https://github.com/xioTechnologies/Fusion)

<a id="purpose-math"></a>
## Векторы, матрицы и кватернионы

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `q`, `m` | Векторы из трёх компонентов, кватернионы и матрицы 3 × 3 в типах Fusion. |
| `s`, `value`, `x` | Скалярный множитель или аргумент числовой операции. |
| `degrees`, `radians` | Угол в градусах/радианах для явного преобразования единиц. |

- [`sensor\FusionArcSin`](../../docs/core_catalog/bindings/sensor.lm2#L504)

  Возвращает арксинус значения. Значения, выходящие за пределы диапазона, фиксируются, чтобы избежать результата NaN.

  **Результат:** Арксинус значения.

  **Форма вызова [`FusionArcSin`](../../docs/core_catalog/bindings/sensor.lm2#L504):**

  ```lm2
  sensor\fusion\FusionArcSin(input_value)
  ```

  **Реализация в заголовке:** [FusionMath.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-145) · [Адаптер LMX: sensor.lm2:497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-497)

  Источник: [FusionMath.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-139) · [Адаптер LMX: sensor.lm2:497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-497) · [FusionMath.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-145) · [Адаптер LMX: sensor.lm2:497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-497)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_b18000eeb1985988).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:145 (fusion: FusionArcSin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-145) · [Адаптер LMX: sensor.lm2:497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-497)

- [`sensor\FusionDegreesToRadians`](../../docs/core_catalog/bindings/sensor.lm2#L482)

  Преобразует градусы в радианы.

  **Результат:** Радиан.

  **Пример LMX:**

  ```lm2
  sensor\fusion\FusionDegreesToRadians(180.0)
  ```

  Ожидаемый результат — `3.141592653589793`.

  **Форма вызова [`FusionDegreesToRadians`](../../docs/core_catalog/bindings/sensor.lm2#L482):**

  ```lm2
  sensor\fusion\FusionDegreesToRadians(input_degrees)
  ```

  **Реализация в заголовке:** [FusionMath.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-123) · [Адаптер LMX: sensor.lm2:475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-475)

  Источник: [FusionMath.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-118) · [Адаптер LMX: sensor.lm2:475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-475) · [FusionMath.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-123) · [Адаптер LMX: sensor.lm2:475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-475)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_dfee8ba25a523c7d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:123 (fusion: FusionDegreesToRadians)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-123) · [Адаптер LMX: sensor.lm2:475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-475)

- [`sensor\FusionFastInverseSqrt`](../../docs/core_catalog/bindings/sensor.lm2#L516)

  Вычисляет обратную величину квадратного корня. См. https://pizer.wordpress.com/2008/10/12/fast-inverse-square-root/.

  **Результат:** Обратная величина квадратному корню из x.

  **Форма вызова [`FusionFastInverseSqrt`](../../docs/core_catalog/bindings/sensor.lm2#L516):**

  ```lm2
  sensor\fusion\FusionFastInverseSqrt(input_x)
  ```

  **Реализация в заголовке:** [FusionMath.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-166) · [Адаптер LMX: sensor.lm2:508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-508)

  Источник: [FusionMath.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-160) · [Адаптер LMX: sensor.lm2:508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-508) · [FusionMath.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-166) · [Адаптер LMX: sensor.lm2:508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-508)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_ec8de1bb8135359f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:166 (fusion: FusionFastInverseSqrt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-166) · [Адаптер LMX: sensor.lm2:508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-508)

- [`sensor\FusionMatrixMultiply`](../../docs/core_catalog/bindings/sensor.lm2#L659)

  Возвращает произведение матрицы и вектора: M * v.

  **Результат:** Умножение матрицы и вектора.

  **Форма вызова [`FusionMatrixMultiply`](../../docs/core_catalog/bindings/sensor.lm2#L659):**

  ```lm2
  sensor\fusion\FusionMatrixMultiply(input_m input_v)
  ```

  **Реализация в заголовке:** [FusionMath.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-512) · [Адаптер LMX: sensor.lm2:650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-650)

  Источник: [FusionMath.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-506) · [Адаптер LMX: sensor.lm2:650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-650) · [FusionMath.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-512) · [Адаптер LMX: sensor.lm2:650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-650)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_759132bf635fd23f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:512 (fusion: FusionMatrixMultiply)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-512) · [Адаптер LMX: sensor.lm2:650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-650)

- [`sensor\FusionMatrixScale`](../../docs/core_catalog/bindings/sensor.lm2#L673)

  Возвращает масштабированную матрицу.

  **Результат:** Масштабированная матрица.

  **Форма вызова [`FusionMatrixScale`](../../docs/core_catalog/bindings/sensor.lm2#L673):**

  ```lm2
  sensor\fusion\FusionMatrixScale(input_m input_s)
  ```

  **Реализация в заголовке:** [FusionMath.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-489) · [Адаптер LMX: sensor.lm2:664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-664)

  Источник: [FusionMath.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-483) · [Адаптер LMX: sensor.lm2:664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-664) · [FusionMath.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-489) · [Адаптер LMX: sensor.lm2:664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-664)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_4d7830d7412f265f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:489 (fusion: FusionMatrixScale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-489) · [Адаптер LMX: sensor.lm2:664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-664)

- [`sensor\FusionQuaternionAdd`](../../docs/core_catalog/bindings/sensor.lm2#L276)

  Возвращает сумму двух кватернионов.

  **Результат:** Сумма двух кватернионов.

  **Форма вызова [`FusionQuaternionAdd`](../../docs/core_catalog/bindings/sensor.lm2#L276):**

  ```lm2
  sensor\fusion\FusionQuaternionAdd(input_a input_b)
  ```

  **Реализация в заголовке:** [FusionMath.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-347) · [Адаптер LMX: sensor.lm2:268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-268)

  Источник: [FusionMath.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-341) · [Адаптер LMX: sensor.lm2:268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-268) · [FusionMath.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-347) · [Адаптер LMX: sensor.lm2:268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-268)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_b4c472f1e46a1b36).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:347 (fusion: FusionQuaternionAdd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-347) · [Адаптер LMX: sensor.lm2:268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-268)

- [`sensor\FusionQuaternionHadamard`](../../docs/core_catalog/bindings/sensor.lm2#L284)

  Возвращает произведение Адамара (поэлементное).

  **Результат:** Произведение Адамара (поэлементное).

  **Форма вызова [`FusionQuaternionHadamard`](../../docs/core_catalog/bindings/sensor.lm2#L284):**

  ```lm2
  sensor\fusion\FusionQuaternionHadamard(input_a input_b)
  ```

  **Реализация в заголовке:** [FusionMath.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-392) · [Адаптер LMX: sensor.lm2:268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-268)

  Источник: [FusionMath.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-386) · [Адаптер LMX: sensor.lm2:268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-268) · [FusionMath.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-392) · [Адаптер LMX: sensor.lm2:268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-268)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_72c8501d62a919ac).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:392 (fusion: FusionQuaternionHadamard)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-392) · [Адаптер LMX: sensor.lm2:268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-268)

- [`sensor\FusionQuaternionNorm`](../../docs/core_catalog/bindings/sensor.lm2#L336)

  Возвращает норму кватерниона.

  **Результат:** Кватернионная норма.

  **Форма вызова [`FusionQuaternionNorm`](../../docs/core_catalog/bindings/sensor.lm2#L336):**

  ```lm2
  sensor\fusion\FusionQuaternionNorm(input_q)
  ```

  **Реализация в заголовке:** [FusionMath.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-463) · [Адаптер LMX: sensor.lm2:329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-329)

  Источник: [FusionMath.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-458) · [Адаптер LMX: sensor.lm2:329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-329) · [FusionMath.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-463) · [Адаптер LMX: sensor.lm2:329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-329)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_201b67b38aa81548).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:463 (fusion: FusionQuaternionNorm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-463) · [Адаптер LMX: sensor.lm2:329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-329)

- [`sensor\FusionQuaternionNormSquared`](../../docs/core_catalog/bindings/sensor.lm2#L343)

  Возвращает квадрат нормы кватерниона.

  **Результат:** Норма кватерниона в квадрате.

  **Форма вызова [`FusionQuaternionNormSquared`](../../docs/core_catalog/bindings/sensor.lm2#L343):**

  ```lm2
  sensor\fusion\FusionQuaternionNormSquared(input_q)
  ```

  **Реализация в заголовке:** [FusionMath.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-454) · [Адаптер LMX: sensor.lm2:329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-329)

  Источник: [FusionMath.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-449) · [Адаптер LMX: sensor.lm2:329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-329) · [FusionMath.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-454) · [Адаптер LMX: sensor.lm2:329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-329)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_75befd6da64c69ed).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:454 (fusion: FusionQuaternionNormSquared)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-454) · [Адаптер LMX: sensor.lm2:329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-329)

- [`sensor\FusionQuaternionNormalise`](../../docs/core_catalog/bindings/sensor.lm2#L325)

  Возвращает нормализованный кватернион.

  **Результат:** Нормализованный кватернион.

  **Форма вызова [`FusionQuaternionNormalise`](../../docs/core_catalog/bindings/sensor.lm2#L325):**

  ```lm2
  sensor\fusion\FusionQuaternionNormalise(input_q)
  ```

  **Реализация в заголовке:** [FusionMath.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-472) · [Адаптер LMX: sensor.lm2:318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-318)

  Источник: [FusionMath.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-467) · [Адаптер LMX: sensor.lm2:318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-318) · [FusionMath.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-472) · [Адаптер LMX: sensor.lm2:318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-318)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_57cacfb8e74f78b1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:472 (fusion: FusionQuaternionNormalise)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-472) · [Адаптер LMX: sensor.lm2:318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-318)

- [`sensor\FusionQuaternionProduct`](../../docs/core_catalog/bindings/sensor.lm2#L292)

  Возвращает произведение кватернионов: a * b.

  **Результат:** Кватернионное произведение.

  **Форма вызова [`FusionQuaternionProduct`](../../docs/core_catalog/bindings/sensor.lm2#L292):**

  ```lm2
  sensor\fusion\FusionQuaternionProduct(input_a input_b)
  ```

  **Реализация в заголовке:** [FusionMath.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-410) · [Адаптер LMX: sensor.lm2:268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-268)

  Источник: [FusionMath.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-404) · [Адаптер LMX: sensor.lm2:268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-268) · [FusionMath.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-410) · [Адаптер LMX: sensor.lm2:268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-268)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_6ae9c3e734513099).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:410 (fusion: FusionQuaternionProduct)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-410) · [Адаптер LMX: sensor.lm2:268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-268)

- [`sensor\FusionQuaternionScale`](../../docs/core_catalog/bindings/sensor.lm2#L701)

  Возвращает масштабированный кватернион.

  **Результат:** Масштабированный кватернион.

  **Форма вызова [`FusionQuaternionScale`](../../docs/core_catalog/bindings/sensor.lm2#L701):**

  ```lm2
  sensor\fusion\FusionQuaternionScale(input_q input_s)
  ```

  **Реализация в заголовке:** [FusionMath.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-365) · [Адаптер LMX: sensor.lm2:692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-692)

  Источник: [FusionMath.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-359) · [Адаптер LMX: sensor.lm2:692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-692) · [FusionMath.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-365) · [Адаптер LMX: sensor.lm2:692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-692)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_9555842eeb11ffbf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:365 (fusion: FusionQuaternionScale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-365) · [Адаптер LMX: sensor.lm2:692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-692)

- [`sensor\FusionQuaternionSum`](../../docs/core_catalog/bindings/sensor.lm2#L350)

  Возвращает сумму элементов.

  **Результат:** Сумма элементов.

  **Форма вызова [`FusionQuaternionSum`](../../docs/core_catalog/bindings/sensor.lm2#L350):**

  ```lm2
  sensor\fusion\FusionQuaternionSum(input_q)
  ```

  **Реализация в заголовке:** [FusionMath.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-382) · [Адаптер LMX: sensor.lm2:329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-329)

  Источник: [FusionMath.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-377) · [Адаптер LMX: sensor.lm2:329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-329) · [FusionMath.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-382) · [Адаптер LMX: sensor.lm2:329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-329)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_2cf6f6c42310e9ac).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:382 (fusion: FusionQuaternionSum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-382) · [Адаптер LMX: sensor.lm2:329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-329)

- [`sensor\FusionQuaternionToEuler`](../../docs/core_catalog/bindings/sensor.lm2#L303)

  Преобразует кватернион в углы Эйлера.

  **Результат:** Углы Эйлера.

  **Форма вызова [`FusionQuaternionToEuler`](../../docs/core_catalog/bindings/sensor.lm2#L303):**

  ```lm2
  sensor\fusion\FusionQuaternionToEuler(input_q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Кватернионы и последовательности вращения Джека Б. Койперса, ISBN 0-691-10298-8,
  , страница 168.

  </details>

  **Реализация в заголовке:** [FusionMath.h:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-571) · [Адаптер LMX: sensor.lm2:296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-296)

  Источник: [FusionMath.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-562) · [Адаптер LMX: sensor.lm2:296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-296) · [FusionMath.h:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-571) · [Адаптер LMX: sensor.lm2:296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-296)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_03c4e193bdcaf6ff).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:571 (fusion: FusionQuaternionToEuler)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-571) · [Адаптер LMX: sensor.lm2:296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-296)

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

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_quaternion_heading.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_quaternion_heading.lm3&lang=ru&ref=main#line-1)

- [`sensor\FusionQuaternionToMatrix`](../../docs/core_catalog/bindings/sensor.lm2#L314)

  Преобразует кватернион в матрицу вращения.

  **Результат:** Матрица вращения.

  **Форма вызова [`FusionQuaternionToMatrix`](../../docs/core_catalog/bindings/sensor.lm2#L314):**

  ```lm2
  sensor\fusion\FusionQuaternionToMatrix(input_q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Кватернионы и последовательности вращения Джека Б. Койперса, ISBN 0-691-10298-8,
  , страница 168. Матрица представляет собой транспонирование той, что показана в книге.

  </details>

  **Реализация в заголовке:** [FusionMath.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-539) · [Адаптер LMX: sensor.lm2:307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-307)

  Источник: [FusionMath.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-530) · [Адаптер LMX: sensor.lm2:307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-307) · [FusionMath.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-539) · [Адаптер LMX: sensor.lm2:307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-307)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_e0e0ed3c0b0faf65).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:539 (fusion: FusionQuaternionToMatrix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-539) · [Адаптер LMX: sensor.lm2:307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-307)

- [`sensor\FusionQuaternionVectorProduct`](../../docs/core_catalog/bindings/sensor.lm2#L687)

  Возвращает произведение кватерниона на вектор: q * v. Вектор рассматривается как кватернион с w = 0.

  **Результат:** Кватернионно-векторное произведение.

  **Форма вызова [`FusionQuaternionVectorProduct`](../../docs/core_catalog/bindings/sensor.lm2#L687):**

  ```lm2
  sensor\fusion\FusionQuaternionVectorProduct(input_q input_v)
  ```

  **Реализация в заголовке:** [FusionMath.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-433) · [Адаптер LMX: sensor.lm2:678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-678)

  Источник: [FusionMath.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-426) · [Адаптер LMX: sensor.lm2:678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-678) · [FusionMath.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-433) · [Адаптер LMX: sensor.lm2:678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-678)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_be35048c3fefb59e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:433 (fusion: FusionQuaternionVectorProduct)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-433) · [Адаптер LMX: sensor.lm2:678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-678)

- [`sensor\FusionRadiansToDegrees`](../../docs/core_catalog/bindings/sensor.lm2#L493)

  Преобразует радианы в градусы.

  **Результат:** Степени.

  **Форма вызова [`FusionRadiansToDegrees`](../../docs/core_catalog/bindings/sensor.lm2#L493):**

  ```lm2
  sensor\fusion\FusionRadiansToDegrees(input_radians)
  ```

  **Реализация в заголовке:** [FusionMath.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-132) · [Адаптер LMX: sensor.lm2:486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-486)

  Источник: [FusionMath.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-127) · [Адаптер LMX: sensor.lm2:486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-486) · [FusionMath.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-132) · [Адаптер LMX: sensor.lm2:486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-486)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_35c7a1c25d1d4f6d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:132 (fusion: FusionRadiansToDegrees)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-132) · [Адаптер LMX: sensor.lm2:486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-486)

- [`sensor\FusionVectorAdd`](../../docs/core_catalog/bindings/sensor.lm2#L375)

  Возвращает сумму двух векторов.

  **Результат:** Сумма двух векторов.

  **Форма вызова [`FusionVectorAdd`](../../docs/core_catalog/bindings/sensor.lm2#L375):**

  ```lm2
  sensor\fusion\FusionVectorAdd(input_a input_b)
  ```

  **Реализация в заголовке:** [FusionMath.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-209) · [Адаптер LMX: sensor.lm2:367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-367)

  Источник: [FusionMath.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-203) · [Адаптер LMX: sensor.lm2:367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-367) · [FusionMath.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-209) · [Адаптер LMX: sensor.lm2:367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-367)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_c7ea014fad2437f9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:209 (fusion: FusionVectorAdd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-209) · [Адаптер LMX: sensor.lm2:367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-367)

- [`sensor\FusionVectorCross`](../../docs/core_catalog/bindings/sensor.lm2#L383)

  Возвращает векторное произведение: крест b.

  **Результат:** Перекрестное произведение.

  **Форма вызова [`FusionVectorCross`](../../docs/core_catalog/bindings/sensor.lm2#L383):**

  ```lm2
  sensor\fusion\FusionVectorCross(input_a input_b)
  ```

  **Реализация в заголовке:** [FusionMath.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-286) · [Адаптер LMX: sensor.lm2:367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-367)

  Источник: [FusionMath.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-280) · [Адаптер LMX: sensor.lm2:367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-367) · [FusionMath.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-286) · [Адаптер LMX: sensor.lm2:367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-367)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_7889087a92396a4d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:286 (fusion: FusionVectorCross)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-286) · [Адаптер LMX: sensor.lm2:367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-367)

- [`sensor\FusionVectorDot`](../../docs/core_catalog/bindings/sensor.lm2#L411)

  Возвращает скалярное произведение.

  **Результат:** Точечное произведение.

  **Форма вызова [`FusionVectorDot`](../../docs/core_catalog/bindings/sensor.lm2#L411):**

  ```lm2
  sensor\fusion\FusionVectorDot(input_a input_b)
  ```

  **Реализация в заголовке:** [FusionMath.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-303) · [Адаптер LMX: sensor.lm2:403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-403)

  Источник: [FusionMath.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-297) · [Адаптер LMX: sensor.lm2:403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-403) · [FusionMath.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-303) · [Адаптер LMX: sensor.lm2:403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-403)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_b6b28cbf2b9567e5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:303 (fusion: FusionVectorDot)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-303) · [Адаптер LMX: sensor.lm2:403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-403)

- [`sensor\FusionVectorEqual`](../../docs/core_catalog/bindings/sensor.lm2#L423)

  Возвращает true, если векторы равны.

  **Результат:** Верно, если векторы равны.

  **Форма вызова [`FusionVectorEqual`](../../docs/core_catalog/bindings/sensor.lm2#L423):**

  ```lm2
  sensor\fusion\FusionVectorEqual(input_a input_b)
  ```

  **Реализация в заголовке:** [FusionMath.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-197) · [Адаптер LMX: sensor.lm2:415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-415)

  Источник: [FusionMath.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-191) · [Адаптер LMX: sensor.lm2:415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-415) · [FusionMath.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-197) · [Адаптер LMX: sensor.lm2:415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-415)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_44f740c921eef6bc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:197 (fusion: FusionVectorEqual)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-197) · [Адаптер LMX: sensor.lm2:415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-415)

- [`sensor\FusionVectorHadamard`](../../docs/core_catalog/bindings/sensor.lm2#L391)

  Возвращает произведение Адамара (поэлементное).

  **Результат:** Произведение Адамара (поэлементное).

  **Форма вызова [`FusionVectorHadamard`](../../docs/core_catalog/bindings/sensor.lm2#L391):**

  ```lm2
  sensor\fusion\FusionVectorHadamard(input_a input_b)
  ```

  **Реализация в заголовке:** [FusionMath.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-269) · [Адаптер LMX: sensor.lm2:367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-367)

  Источник: [FusionMath.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-263) · [Адаптер LMX: sensor.lm2:367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-367) · [FusionMath.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-269) · [Адаптер LMX: sensor.lm2:367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-367)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_20d9d586701c5734).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:269 (fusion: FusionVectorHadamard)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-269) · [Адаптер LMX: sensor.lm2:367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-367)

- [`sensor\FusionVectorIsZero`](../../docs/core_catalog/bindings/sensor.lm2#L470)

  Возвращает true, если вектор равен нулю.

  **Результат:** Истинно, если вектор равен нулю.

  **Форма вызова [`FusionVectorIsZero`](../../docs/core_catalog/bindings/sensor.lm2#L470):**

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

  **Реализация в заголовке:** [FusionMath.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-187) · [Адаптер LMX: sensor.lm2:463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-463)

  Источник: [FusionMath.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-182) · [Адаптер LMX: sensor.lm2:463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-463) · [FusionMath.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-187) · [Адаптер LMX: sensor.lm2:463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-463)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_dae2363464d74ddf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:187 (fusion: FusionVectorIsZero)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-187) · [Адаптер LMX: sensor.lm2:463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-463)

- [`sensor\FusionVectorNorm`](../../docs/core_catalog/bindings/sensor.lm2#L445)

  Возвращает величину вектора.

  **Результат:** Величина вектора.

  **Форма вызова [`FusionVectorNorm`](../../docs/core_catalog/bindings/sensor.lm2#L445):**

  ```lm2
  sensor\fusion\FusionVectorNorm(input_v)
  ```

  **Реализация в заголовке:** [FusionMath.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-321) · [Адаптер LMX: sensor.lm2:438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-438)

  Источник: [FusionMath.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-316) · [Адаптер LMX: sensor.lm2:438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-438) · [FusionMath.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-321) · [Адаптер LMX: sensor.lm2:438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-438)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_a9bea39014c06d51).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:321 (fusion: FusionVectorNorm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-321) · [Адаптер LMX: sensor.lm2:438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-438)

- [`sensor\FusionVectorNormSquared`](../../docs/core_catalog/bindings/sensor.lm2#L452)

  Возвращает квадрат величины вектора.

  **Результат:** Величина вектора в квадрате.

  **Форма вызова [`FusionVectorNormSquared`](../../docs/core_catalog/bindings/sensor.lm2#L452):**

  ```lm2
  sensor\fusion\FusionVectorNormSquared(input_v)
  ```

  **Реализация в заголовке:** [FusionMath.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-312) · [Адаптер LMX: sensor.lm2:438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-438)

  Источник: [FusionMath.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-307) · [Адаптер LMX: sensor.lm2:438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-438) · [FusionMath.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-312) · [Адаптер LMX: sensor.lm2:438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-438)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_a94df8d27e4f179c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:312 (fusion: FusionVectorNormSquared)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-312) · [Адаптер LMX: sensor.lm2:438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-438)

- [`sensor\FusionVectorNormalise`](../../docs/core_catalog/bindings/sensor.lm2#L434)

  Возвращает нормализованный вектор.

  **Результат:** Нормализованный вектор.

  **Форма вызова [`FusionVectorNormalise`](../../docs/core_catalog/bindings/sensor.lm2#L434):**

  ```lm2
  sensor\fusion\FusionVectorNormalise(input_v)
  ```

  **Реализация в заголовке:** [FusionMath.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-330) · [Адаптер LMX: sensor.lm2:427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-427)

  Источник: [FusionMath.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-325) · [Адаптер LMX: sensor.lm2:427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-427) · [FusionMath.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-330) · [Адаптер LMX: sensor.lm2:427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-427)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_0b84d7006acb1d6e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:330 (fusion: FusionVectorNormalise)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-330) · [Адаптер LMX: sensor.lm2:427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-427)

- [`sensor\FusionVectorScale`](../../docs/core_catalog/bindings/sensor.lm2#L777)

  Возвращает масштабированный вектор.

  **Результат:** Масштабированный вектор.

  **Форма вызова [`FusionVectorScale`](../../docs/core_catalog/bindings/sensor.lm2#L777):**

  ```lm2
  sensor\fusion\FusionVectorScale(input_v input_s)
  ```

  **Реализация в заголовке:** [FusionMath.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-243) · [Адаптер LMX: sensor.lm2:768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-768)

  Источник: [FusionMath.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-237) · [Адаптер LMX: sensor.lm2:768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-768) · [FusionMath.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-243) · [Адаптер LMX: sensor.lm2:768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-768)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_be8af8241c0f719e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:243 (fusion: FusionVectorScale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-243) · [Адаптер LMX: sensor.lm2:768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-768)

- [`sensor\FusionVectorSubtract`](../../docs/core_catalog/bindings/sensor.lm2#L399)

  Возвращает вычитание двух векторов: a - b.

  **Результат:** Вычитание двух векторов.

  **Форма вызова [`FusionVectorSubtract`](../../docs/core_catalog/bindings/sensor.lm2#L399):**

  ```lm2
  sensor\fusion\FusionVectorSubtract(input_a input_b)
  ```

  **Реализация в заголовке:** [FusionMath.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-226) · [Адаптер LMX: sensor.lm2:367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-367)

  Источник: [FusionMath.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-220) · [Адаптер LMX: sensor.lm2:367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-367) · [FusionMath.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-226) · [Адаптер LMX: sensor.lm2:367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-367)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_76a3850b6af6b646).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:226 (fusion: FusionVectorSubtract)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-226) · [Адаптер LMX: sensor.lm2:367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-367)

- [`sensor\FusionVectorSum`](../../docs/core_catalog/bindings/sensor.lm2#L459)

  Возвращает сумму элементов.

  **Результат:** Сумма элементов.

  **Форма вызова [`FusionVectorSum`](../../docs/core_catalog/bindings/sensor.lm2#L459):**

  ```lm2
  sensor\fusion\FusionVectorSum(input_v)
  ```

  **Реализация в заголовке:** [FusionMath.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-259) · [Адаптер LMX: sensor.lm2:438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-438)

  Источник: [FusionMath.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-254) · [Адаптер LMX: sensor.lm2:438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-438) · [FusionMath.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-259) · [Адаптер LMX: sensor.lm2:438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-438)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_c46b4c0d52f40eed).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Исходник C: FusionMath.h:259 (fusion: FusionVectorSum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-259) · [Адаптер LMX: sensor.lm2:438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-438)

<a id="example-capi_dfee8ba25a523c7d"></a>
### Пример на LMX · `FusionDegreesToRadians`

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

[`FusionDegreesToRadians`](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_dfee8ba25a523c7d) · [Исходные данные](../../docs/core_catalog/bindings/control_extra_fusion.help.lm2#L46) · [Проверка вызова](../../docs/core_catalog/bindings/control_extra_fusion.help.lm2#L59)

**Практические примеры**

- [Курс из кватерниона ориентации](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#scenario-more_science_quaternion_heading)

<a id="purpose-configuration"></a>
## Параметры и события

| Аргументы | Назначение и использование |
| --- | --- |
| `alignment`, `convention` | Перестановка/направления осей датчика и координатное соглашение; функции `ToString` возвращают их названия. |
| `sensor` | Трёхкомпонентный вектор показаний Fusion; `FusionRemap` возвращает его с переставленными осями и выбранными знаками. |

- [`sensor\FusionConventionToString`](../../docs/core_catalog/bindings/sensor.lm2#L263)

  Возвращает строковое представление соглашения о земных осях.

  **Результат:** Строковое представление соглашения о земных осях.

  **Форма вызова [`FusionConventionToString`](../../docs/core_catalog/bindings/sensor.lm2#L263):**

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

  **Реализация C:** [FusionConvention.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionConvention.c&lang=ru#line-20)

  Источник: [FusionConvention.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionConvention.c&lang=ru#line-15) · [FusionConvention.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionConvention.h&lang=ru#line-26) · [Адаптер LMX: sensor.lm2:256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-256)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_05764c99e17b0f39).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion](https://github.com/xioTechnologies/Fusion)

- [`sensor\FusionRemap`](../../docs/core_catalog/bindings/sensor.lm2#L748)

  Переназначает оси датчика на каркас тела.

  **Результат:** Датчик переназначен на корпус кузова.

  **Форма вызова [`FusionRemap`](../../docs/core_catalog/bindings/sensor.lm2#L748):**

  ```lm2
  sensor\fusion\FusionRemap(input_sensor input_alignment)
  ```

  **Реализация в заголовке:** [FusionRemap.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionRemap.h&lang=ru#line-66) · [Адаптер LMX: sensor.lm2:739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-739)

  Источник: [FusionRemap.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionRemap.h&lang=ru#line-60) · [Адаптер LMX: sensor.lm2:739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-739) · [FusionRemap.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionRemap.h&lang=ru#line-66) · [Адаптер LMX: sensor.lm2:739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-739)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_2f13d24f58d1e3fa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion](https://github.com/xioTechnologies/Fusion)

- [`sensor\FusionRemapAlignmentToString`](../../docs/core_catalog/bindings/sensor.lm2#L362)

  Возвращает строковое представление alignment.

  **Результат:** Строковое представление alignment.

  **Форма вызова [`FusionRemapAlignmentToString`](../../docs/core_catalog/bindings/sensor.lm2#L362):**

  ```lm2
  sensor\fusion\FusionRemapAlignmentToString(input_alignment)
  ```

  **Реализация C:** [FusionRemap.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionRemap.c&lang=ru#line-20)

  Источник: [FusionRemap.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionRemap.c&lang=ru#line-15) · [FusionRemap.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionRemap.h&lang=ru#line-55) · [Адаптер LMX: sensor.lm2:355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=ru#line-355)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_6b842cf432c65c1e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion](https://github.com/xioTechnologies/Fusion)

[Все группы операторов](../operators.ru.md)
