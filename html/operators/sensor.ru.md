# Датчики

Датчики — библиотеки Fusion и SDL 3.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `sensor`.

Сначала откройте датчик и получите измерения, затем передайте их оценивателю ориентации с временным шагом. Fusion использует угловую скорость в градусах в секунду и ускорение в `g`; выбранная система координат задаётся настройками.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Fusion | [Справка](../../docs/core_catalog/bindings/control_extra_fusion.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/sensor.lm2#L5) | Оценка ориентации по инерциальным датчикам, операции с векторами и кватернионами. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/sensor.lm2#L915) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`sensor\CloseSensor`](../../docs/core_catalog/bindings/sensor.lm2#L1095)

  Закройте датчик, ранее открытый с помощью SDL_OpenSensor().

  **Форма вызова [`SDL_CloseSensor`](../../docs/core_catalog/bindings/sensor.lm2#L1095):**

  ```lm2
  sensor\sdl\CloseSensor(input_sensor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_sensor.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=ru#line-495)

  Источник: [SDL_sensor.c:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/sensor/SDL_sensor.c#L492) · [SDL_sensor.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L290)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6550226b781facf6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CloseSensor](https://wiki.libsdl.org/SDL3/SDL_CloseSensor) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`sensor\GetSensorData`](../../docs/core_catalog/bindings/sensor.lm2#L1021)

  Получить текущее состояние открытого датчика.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetSensorData`](../../docs/core_catalog/bindings/sensor.lm2#L1021):**

  ```lm2
  sensor\sdl\GetSensorData(input_sensor input_data input_num_values)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_sensor.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=ru#line-478)

  Источник: [SDL_sensor.c:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/sensor/SDL_sensor.c#L475) · [SDL_sensor.h:275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L275)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_35fbd87682928b01).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetSensorData](https://wiki.libsdl.org/SDL3/SDL_GetSensorData) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`sensor\GetSensorFromID`](../../docs/core_catalog/bindings/sensor.lm2#L988)

  Верните SDL_Sensor, связанный с instance ID.

  **Результат:** object SDL_Sensor или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetSensorFromID`](../../docs/core_catalog/bindings/sensor.lm2#L988):**

  ```lm2
  sensor\sdl\GetSensorFromID(input_instance_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_sensor.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=ru#line-368)

  Источник: [SDL_sensor.c:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/sensor/SDL_sensor.c#L365) · [SDL_sensor.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L210)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_950165937fc50292).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetSensorFromID](https://wiki.libsdl.org/SDL3/SDL_GetSensorFromID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`sensor\GetSensorID`](../../docs/core_catalog/bindings/sensor.lm2#L1053)

  Получите instance ID датчика.

  **Результат:** instance датчика ID или 0 в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetSensorID`](../../docs/core_catalog/bindings/sensor.lm2#L1053):**

  ```lm2
  sensor\sdl\GetSensorID(input_sensor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_sensor.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=ru#line-460)

  Источник: [SDL_sensor.c:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/sensor/SDL_sensor.c#L457) · [SDL_sensor.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L264)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a17c09194c9795fe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetSensorID](https://wiki.libsdl.org/SDL3/SDL_GetSensorID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`sensor\GetSensorName`](../../docs/core_catalog/bindings/sensor.lm2#L1075)

  Получите имя датчика, зависящее от реализации.

  **Результат:** название датчика или NULL в случае неисправности; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetSensorName`](../../docs/core_catalog/bindings/sensor.lm2#L1075):**

  ```lm2
  sensor\sdl\GetSensorName(input_sensor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_sensor.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=ru#line-406)

  Источник: [SDL_sensor.c:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/sensor/SDL_sensor.c#L403) · [SDL_sensor.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L232)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4a8f8ae1dc5b9b3f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetSensorName](https://wiki.libsdl.org/SDL3/SDL_GetSensorName) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`sensor\GetSensorNameForID`](../../docs/core_catalog/bindings/sensor.lm2#L966)

  Получите имя датчика, зависящее от реализации.

  **Результат:** имя датчика или NULL, если `instance_id` недействителен.

  **Форма вызова [`SDL_GetSensorNameForID`](../../docs/core_catalog/bindings/sensor.lm2#L966):**

  ```lm2
  sensor\sdl\GetSensorNameForID(input_instance_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_sensor.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=ru#line-245)

  Источник: [SDL_sensor.c:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/sensor/SDL_sensor.c#L242) · [SDL_sensor.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8966b99c8352ffa6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetSensorNameForID](https://wiki.libsdl.org/SDL3/SDL_GetSensorNameForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`sensor\GetSensorNonPortableType`](../../docs/core_catalog/bindings/sensor.lm2#L1086)

  Получите type датчика, зависящий от платформы.

  **Результат:** type, зависящий от платформы датчика, или -1, если `sensor` — NULL.

  **Форма вызова [`SDL_GetSensorNonPortableType`](../../docs/core_catalog/bindings/sensor.lm2#L1086):**

  ```lm2
  sensor\sdl\GetSensorNonPortableType(input_sensor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_sensor.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=ru#line-442)

  Источник: [SDL_sensor.c:439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/sensor/SDL_sensor.c#L439) · [SDL_sensor.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L254)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7b5a7a1707768e01).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetSensorNonPortableType](https://wiki.libsdl.org/SDL3/SDL_GetSensorNonPortableType) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`sensor\GetSensorNonPortableTypeForID`](../../docs/core_catalog/bindings/sensor.lm2#L977)

  Получите type датчика, зависящий от платформы.

  **Результат:** type, зависящий от платформы датчика, или -1, если `instance_id` недействителен.

  **Форма вызова [`SDL_GetSensorNonPortableTypeForID`](../../docs/core_catalog/bindings/sensor.lm2#L977):**

  ```lm2
  sensor\sdl\GetSensorNonPortableTypeForID(input_instance_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_sensor.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=ru#line-275)

  Источник: [SDL_sensor.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L186) · [SDL_sensor.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L197)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_79f4dfc052322398).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetSensorNonPortableTypeForID](https://wiki.libsdl.org/SDL3/SDL_GetSensorNonPortableTypeForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`sensor\GetSensorProperties`](../../docs/core_catalog/bindings/sensor.lm2#L1042)

  Получите свойства, связанные с датчиком.

  **Результат:** допустимое свойство ID в случае успеха или 0 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetSensorProperties`](../../docs/core_catalog/bindings/sensor.lm2#L1042):**

  ```lm2
  sensor\sdl\GetSensorProperties(input_sensor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_sensor.c:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=ru#line-385)

  Источник: [SDL_sensor.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L221) · [SDL_sensor.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L230)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f36eeb82a091742d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetSensorProperties](https://wiki.libsdl.org/SDL3/SDL_GetSensorProperties) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`sensor\GetSensorType`](../../docs/core_catalog/bindings/sensor.lm2#L1064)

  Получите type датчика.

  **Результат:** type SDL_SensorType или `SDL_SENSOR_INVALID`, если `sensor` равен NULL.

  **Форма вызова [`SDL_GetSensorType`](../../docs/core_catalog/bindings/sensor.lm2#L1064):**

  ```lm2
  sensor\sdl\GetSensorType(input_sensor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_sensor.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=ru#line-424)

  Источник: [SDL_sensor.c:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/sensor/SDL_sensor.c#L421) · [SDL_sensor.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L243)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cc37b95b3eb3c10d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetSensorType](https://wiki.libsdl.org/SDL3/SDL_GetSensorType) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`sensor\GetSensorTypeForID`](../../docs/core_catalog/bindings/sensor.lm2#L955)

  Получите type датчика.

  **Результат:** SDL_SensorType или `SDL_SENSOR_INVALID`, если `instance_id` недействителен.

  **Форма вызова [`SDL_GetSensorTypeForID`](../../docs/core_catalog/bindings/sensor.lm2#L955):**

  ```lm2
  sensor\sdl\GetSensorTypeForID(input_instance_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_sensor.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=ru#line-260)

  Источник: [SDL_sensor.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L173) · [SDL_sensor.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L184)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_00f401ece934abd5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetSensorTypeForID](https://wiki.libsdl.org/SDL3/SDL_GetSensorTypeForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`sensor\GetSensors`](../../docs/core_catalog/bindings/sensor.lm2#L1108)

  Получите список подключенных в данный момент датчиков.

  **Результат:** array ID instance sensors, завершающийся 0, либо NULL при ошибке; дополнительные сведения можно получить вызовом SDL_GetError(). Когда array больше не нужен, его следует освободить через SDL_free().

  **Форма вызова [`SDL_GetSensors`](../../docs/core_catalog/bindings/sensor.lm2#L1108):**

  ```lm2
  sensor\sdl\GetSensors(input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_sensor.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=ru#line-177)

  Источник: [SDL_sensor.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L148) · [SDL_sensor.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L159)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b052d524ffee5cf5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetSensors](https://wiki.libsdl.org/SDL3/SDL_GetSensors) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`sensor\OpenSensor`](../../docs/core_catalog/bindings/sensor.lm2#L995)

  Откройте датчик для использования.

  **Результат:** object SDL_Sensor или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_OpenSensor`](../../docs/core_catalog/bindings/sensor.lm2#L995):**

  ```lm2
  sensor\sdl\OpenSensor(input_instance_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_sensor.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=ru#line-297)

  Источник: [SDL_sensor.c:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/sensor/SDL_sensor.c#L290) · [SDL_sensor.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L199)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e1136487c5b20fe1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_OpenSensor](https://wiki.libsdl.org/SDL3/SDL_OpenSensor) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`sensor\UpdateSensors`](../../docs/core_catalog/bindings/sensor.lm2#L1030)

  Обновите текущее состояние открытых датчиков.

  **Форма вызова [`SDL_UpdateSensors`](../../docs/core_catalog/bindings/sensor.lm2#L1030):**

  ```lm2
  sensor\sdl\UpdateSensors()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [SDL_sensor.c:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=ru#line-602)

  Источник: [SDL_sensor.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L299) · [SDL_sensor.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L310)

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

- [`sensor\FusionAhrsGetEarthAcceleration`](../../docs/core_catalog/bindings/sensor.lm2#L181)

  Возвращает ускорение земли.

  **Результат:** Ускорение Земли в g.

  **Форма вызова [`FusionAhrsGetEarthAcceleration`](../../docs/core_catalog/bindings/sensor.lm2#L181):**

  ```lm2
  sensor\fusion\FusionAhrsGetEarthAcceleration(input_ahrs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [FusionAhrs.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-511)

  Источник: [FusionAhrs.c:506](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L506) · [FusionAhrs.h:127](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_42ea576fdd179681).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionAhrsGetEarthAcceleration](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L127)

- [`sensor\FusionAhrsGetFlags`](../../docs/core_catalog/bindings/sensor.lm2#L148)

  Возвращает flag.

  **Результат:** flag.

  **Форма вызова [`FusionAhrsGetFlags`](../../docs/core_catalog/bindings/sensor.lm2#L148):**

  ```lm2
  sensor\fusion\FusionAhrsGetFlags(input_ahrs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [FusionAhrs.c:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-558)

  Источник: [FusionAhrs.c:553](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L553) · [FusionAhrs.h:131](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_8e43735e0344f0a3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionAhrsGetFlags](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L131)

- [`sensor\FusionAhrsGetGravity`](../../docs/core_catalog/bindings/sensor.lm2#L188)

  Возвращает направление силы тяжести.

  **Результат:** Направление силы тяжести как единичный вектор.

  **Форма вызова [`FusionAhrsGetGravity`](../../docs/core_catalog/bindings/sensor.lm2#L188):**

  ```lm2
  sensor\fusion\FusionAhrsGetGravity(input_ahrs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [FusionAhrs.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-493)

  Источник: [FusionAhrs.c:488](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L488) · [FusionAhrs.h:123](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L123)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_be1318cb7cc1a833).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionAhrsGetGravity](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L123)

- [`sensor\FusionAhrsGetInternalStates`](../../docs/core_catalog/bindings/sensor.lm2#L159)

  Возвращает внутренние состояния.

  **Результат:** Внутренние состояния.

  **Форма вызова [`FusionAhrsGetInternalStates`](../../docs/core_catalog/bindings/sensor.lm2#L159):**

  ```lm2
  sensor\fusion\FusionAhrsGetInternalStates(input_ahrs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [FusionAhrs.c:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-541)

  Источник: [FusionAhrs.c:536](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L536) · [FusionAhrs.h:129](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L129)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_31623832b395a578).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionAhrsGetInternalStates](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L129)

- [`sensor\FusionAhrsGetLinearAcceleration`](../../docs/core_catalog/bindings/sensor.lm2#L195)

  Возвращает линейное ускорение.

  **Результат:** Линейное ускорение в g.

  **Форма вызова [`FusionAhrsGetLinearAcceleration`](../../docs/core_catalog/bindings/sensor.lm2#L195):**

  ```lm2
  sensor\fusion\FusionAhrsGetLinearAcceleration(input_ahrs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [FusionAhrs.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-502)

  Источник: [FusionAhrs.c:497](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L497) · [FusionAhrs.h:125](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L125)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_3271a64aea65db7a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionAhrsGetLinearAcceleration](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L125)

- [`sensor\FusionAhrsGetQuaternion`](../../docs/core_catalog/bindings/sensor.lm2#L170)

  Возвращает кватернион.

  **Результат:** Кватернион.

  **Форма вызова [`FusionAhrsGetQuaternion`](../../docs/core_catalog/bindings/sensor.lm2#L170):**

  ```lm2
  sensor\fusion\FusionAhrsGetQuaternion(input_ahrs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [FusionAhrs.c:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-475)

  Источник: [FusionAhrs.c:470](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L470) · [FusionAhrs.h:119](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_5e37f6e3b0ff843b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionAhrsGetQuaternion](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L119)

- [`sensor\FusionAhrsInitialise`](../../docs/core_catalog/bindings/sensor.lm2#L43)

  Инициализирует structure AHRS.

  **Форма вызова [`FusionAhrsInitialise`](../../docs/core_catalog/bindings/sensor.lm2#L43):**

  ```lm2
  sensor\fusion\FusionAhrsInitialise(input_ahrs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [FusionAhrs.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-69)

  Источник: [FusionAhrs.c:65](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L65) · [FusionAhrs.h:103](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_c67c71481b79fcca).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionAhrsInitialise](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L103)

- [`sensor\FusionAhrsRestart`](../../docs/core_catalog/bindings/sensor.lm2#L49)

  Перезапускает алгоритм AHRS.

  **Форма вызова [`FusionAhrsRestart`](../../docs/core_catalog/bindings/sensor.lm2#L49):**

  ```lm2
  sensor\fusion\FusionAhrsRestart(input_ahrs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [FusionAhrs.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-117)

  Источник: [FusionAhrs.c:113](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L113) · [FusionAhrs.h:109](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_7ff3f79cec07aebb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionAhrsRestart](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L109)

- [`sensor\FusionAhrsSetHeading`](../../docs/core_catalog/bindings/sensor.lm2#L628)

  Устанавливает заголовок.

  **Форма вызова [`FusionAhrsSetHeading`](../../docs/core_catalog/bindings/sensor.lm2#L628):**

  ```lm2
  sensor\fusion\FusionAhrsSetHeading(input_ahrs input_heading)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [FusionAhrs.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-573)

  Источник: [FusionAhrs.c:568](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L568) · [FusionAhrs.h:133](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L133)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_f5c7bea81bbc53e6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionAhrsSetHeading](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L133)

- [`sensor\FusionAhrsSetQuaternion`](../../docs/core_catalog/bindings/sensor.lm2#L570)

  Устанавливает кватернион.

  **Форма вызова [`FusionAhrsSetQuaternion`](../../docs/core_catalog/bindings/sensor.lm2#L570):**

  ```lm2
  sensor\fusion\FusionAhrsSetQuaternion(input_ahrs input_quaternion)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [FusionAhrs.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-484)

  Источник: [FusionAhrs.c:479](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L479) · [FusionAhrs.h:121](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_9fa27daae68e38bf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionAhrsSetQuaternion](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L121)

- [`sensor\FusionAhrsSetSamplePeriod`](../../docs/core_catalog/bindings/sensor.lm2#L640)

  Устанавливает период выборки. Период выборки должен быть примерно равен текущим настройкам. Эта function предназначена для вызова перед каждым обновлением алгоритма для компенсации ошибок тактовой частоты выборки гироскопа.

  **Форма вызова [`FusionAhrsSetSamplePeriod`](../../docs/core_catalog/bindings/sensor.lm2#L640):**

  ```lm2
  sensor\fusion\FusionAhrsSetSamplePeriod(input_ahrs input_samplePeriod)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [FusionAhrs.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-109)

  Источник: [FusionAhrs.c:102](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L102) · [FusionAhrs.h:107](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_e44944b8c962200d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionAhrsSetSamplePeriod](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L107)

- [`sensor\FusionAhrsSetSettings`](../../docs/core_catalog/bindings/sensor.lm2#L558)

  Устанавливает настройки.

  **Форма вызова [`FusionAhrsSetSettings`](../../docs/core_catalog/bindings/sensor.lm2#L558):**

  ```lm2
  sensor\fusion\FusionAhrsSetSettings(input_ahrs input_settings)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [FusionAhrs.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-79)

  Источник: [FusionAhrs.c:74](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L74) · [FusionAhrs.h:105](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_59fca9fc6c8a3e2f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionAhrsSetSettings](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L105)

- [`sensor\FusionAhrsSkipStartup`](../../docs/core_catalog/bindings/sensor.lm2#L56)

  Пропускает запуск. Эта function предназначена для вызова перед первым обновлением алгоритма, когда начальная ориентация уже известна.

  **Форма вызова [`FusionAhrsSkipStartup`](../../docs/core_catalog/bindings/sensor.lm2#L56):**

  ```lm2
  sensor\fusion\FusionAhrsSkipStartup(input_ahrs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [FusionAhrs.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-142)

  Источник: [FusionAhrs.c:137](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L137) · [FusionAhrs.h:111](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_78a42c12935d4572).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionAhrsSkipStartup](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L111)

- [`sensor\FusionAhrsUpdate`](../../docs/core_catalog/bindings/sensor.lm2#L600)

  Обновляет алгоритм AHRS с использованием гироскопа, акселерометра и магнитометра.

  **Форма вызова [`FusionAhrsUpdate`](../../docs/core_catalog/bindings/sensor.lm2#L600):**

  ```lm2
  sensor\fusion\FusionAhrsUpdate(input_ahrs input_gyroscope input_accelerometer input_magnetometer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [FusionAhrs.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-155)

  Источник: [FusionAhrs.c:147](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L147) · [FusionAhrs.h:113](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L113)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_1cd9124b3ec908f2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionAhrsUpdate](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L113)

- [`sensor\FusionAhrsUpdateExternalHeading`](../../docs/core_catalog/bindings/sensor.lm2#L616)

  Обновляет алгоритм AHRS с использованием гироскопа, акселерометра и внешнего измерения курса.

  **Форма вызова [`FusionAhrsUpdateExternalHeading`](../../docs/core_catalog/bindings/sensor.lm2#L616):**

  ```lm2
  sensor\fusion\FusionAhrsUpdateExternalHeading(input_ahrs input_gyroscope input_accelerometer input_heading)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [FusionAhrs.c:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-450)

  Источник: [FusionAhrs.c:442](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L442) · [FusionAhrs.h:117](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_8c2330c4add6a873).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionAhrsUpdateExternalHeading](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L117)

- [`sensor\FusionAhrsUpdateNoMagnetometer`](../../docs/core_catalog/bindings/sensor.lm2#L584)

  Обновляет алгоритм AHRS с использованием гироскопа и акселерометра.

  **Форма вызова [`FusionAhrsUpdateNoMagnetometer`](../../docs/core_catalog/bindings/sensor.lm2#L584):**

  ```lm2
  sensor\fusion\FusionAhrsUpdateNoMagnetometer(input_ahrs input_gyroscope input_accelerometer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [FusionAhrs.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=ru#line-433)

  Источник: [FusionAhrs.c:427](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L427) · [FusionAhrs.h:115](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_54055d5cdb39db85).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionAhrsUpdateNoMagnetometer](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L115)

- [`sensor\FusionBiasGetOffset`](../../docs/core_catalog/bindings/sensor.lm2#L227)

  Возвращает offset гироскопа.

  **Результат:** offset гироскопа в градусах в секунду.

  **Форма вызова [`FusionBiasGetOffset`](../../docs/core_catalog/bindings/sensor.lm2#L227):**

  ```lm2
  sensor\fusion\FusionBiasGetOffset(input_bias)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [FusionBias.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=ru#line-90)

  Источник: [FusionBias.c:85](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.c#L85) · [FusionBias.h:53](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_be0112f7c0cc6633).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionBiasGetOffset](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L53)

- [`sensor\FusionBiasInitialise`](../../docs/core_catalog/bindings/sensor.lm2#L76)

  Инициализирует structure смещения.

  **Форма вызова [`FusionBiasInitialise`](../../docs/core_catalog/bindings/sensor.lm2#L76):**

  ```lm2
  sensor\fusion\FusionBiasInitialise(input_bias)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [FusionBias.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=ru#line-37)

  Источник: [FusionBias.c:33](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.c#L33) · [FusionBias.h:47](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_34fbc5f6932b6c23).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionBiasInitialise](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L47)

- [`sensor\FusionBiasSetOffset`](../../docs/core_catalog/bindings/sensor.lm2#L679)

  Устанавливает offset гироскопа.

  **Форма вызова [`FusionBiasSetOffset`](../../docs/core_catalog/bindings/sensor.lm2#L679):**

  ```lm2
  sensor\fusion\FusionBiasSetOffset(input_bias input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [FusionBias.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=ru#line-99)

  Источник: [FusionBias.c:94](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.c#L94) · [FusionBias.h:55](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_9162f777b693ce80).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionBiasSetOffset](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L55)

- [`sensor\FusionBiasSetSettings`](../../docs/core_catalog/bindings/sensor.lm2#L667)

  Устанавливает настройки.

  **Форма вызова [`FusionBiasSetSettings`](../../docs/core_catalog/bindings/sensor.lm2#L667):**

  ```lm2
  sensor\fusion\FusionBiasSetSettings(input_bias input_settings)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [FusionBias.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=ru#line-48)

  Источник: [FusionBias.c:43](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.c#L43) · [FusionBias.h:49](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_dbfb7945985828c5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionBiasSetSettings](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L49)

- [`sensor\FusionBiasUpdate`](../../docs/core_catalog/bindings/sensor.lm2#L655)

  Обновляет алгоритм offset и возвращает гироскоп с коррекцией offset. Эту function необходимо вызывать для каждой выборки гироскопа с настроенной частотой выборки.

  **Результат:** Гироскоп с поправкой на offset в градусах в секунду.

  **Форма вызова [`FusionBiasUpdate`](../../docs/core_catalog/bindings/sensor.lm2#L655):**

  ```lm2
  sensor\fusion\FusionBiasUpdate(input_bias input_gyroscope)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [FusionBias.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=ru#line-62)

  Источник: [FusionBias.c:54](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.c#L54) · [FusionBias.h:51](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_59c9f5d3e31cdfd0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionBiasUpdate](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L51)

- [`sensor\FusionCompass`](../../docs/core_catalog/bindings/sensor.lm2#L799)

  Вычисляет магнитный курс.

  **Результат:** Магнитный курс в градусах.

  **Форма вызова [`FusionCompass`](../../docs/core_catalog/bindings/sensor.lm2#L799):**

  ```lm2
  sensor\fusion\FusionCompass(input_accelerometer input_magnetometer input_convention)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [FusionCompass.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionCompass.c&lang=ru#line-23)

  Источник: [FusionCompass.c:16](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionCompass.c#L16) · [FusionCompass.h:19](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionCompass.h#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_6a728d8d6d52e9bc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion](https://github.com/xioTechnologies/Fusion)

- [`sensor\FusionModelInertial`](../../docs/core_catalog/bindings/sensor.lm2#L769)

  Модель датчика гироскопа и акселерометра.

  **Результат:** Калиброванный гироскоп или акселерометр.

  **Форма вызова [`FusionModelInertial`](../../docs/core_catalog/bindings/sensor.lm2#L769):**

  ```lm2
  sensor\fusion\FusionModelInertial(input_uncalibrated input_misalignment input_sensitivity input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [FusionModel.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionModel.h&lang=ru#line-27)

  Источник: [FusionModel.h:19](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionModel.h#L19) · [FusionModel.h:27](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionModel.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_aa61c5d1e387690f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion](https://github.com/xioTechnologies/Fusion)

- [`sensor\FusionModelMagnetic`](../../docs/core_catalog/bindings/sensor.lm2#L751)

  Модель датчика магнитометра.

  **Результат:** Калиброванный магнитометр.

  **Форма вызова [`FusionModelMagnetic`](../../docs/core_catalog/bindings/sensor.lm2#L751):**

  ```lm2
  sensor\fusion\FusionModelMagnetic(input_uncalibrated input_softIronMatrix input_hardIronOffset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [FusionModel.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionModel.h&lang=ru#line-38)

  Источник: [FusionModel.h:31](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionModel.h#L31) · [FusionModel.h:38](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionModel.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_4771c47c4edbc4f7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion](https://github.com/xioTechnologies/Fusion)

<a id="purpose-math"></a>
## Векторы, матрицы и кватернионы

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `q`, `m` | Векторы из трёх компонентов, кватернионы и матрицы 3 × 3 в типах Fusion. |
| `s`, `value`, `x` | Скалярный множитель или аргумент числовой операции. |
| `degrees`, `radians` | Угол в градусах/радианах для явного преобразования единиц. |

- [`sensor\FusionArcSin`](../../docs/core_catalog/bindings/sensor.lm2#L534)

  Возвращает арксинус значения. Значения, выходящие за пределы диапазона, фиксируются, чтобы избежать результата NaN.

  **Результат:** Арксинус значения.

  **Форма вызова [`FusionArcSin`](../../docs/core_catalog/bindings/sensor.lm2#L534):**

  ```lm2
  sensor\fusion\FusionArcSin(input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [FusionMath.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-145)

  Источник: [FusionMath.h:139](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L139) · [FusionMath.h:145](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L145)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_b18000eeb1985988).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionArcSin](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L145)

- [`sensor\FusionDegreesToRadians`](../../docs/core_catalog/bindings/sensor.lm2#L512)

  Преобразует градусы в радианы.

  **Результат:** Радиан.

  **Пример LMX:**

  ```lm2
  sensor\fusion\FusionDegreesToRadians(180.0)
  ```

  Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 3.141592653589793. Пример не запускался (NOT_RUN).

  **Форма вызова [`FusionDegreesToRadians`](../../docs/core_catalog/bindings/sensor.lm2#L512):**

  ```lm2
  sensor\fusion\FusionDegreesToRadians(input_degrees)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [FusionMath.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-123)

  Источник: [FusionMath.h:118](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L118) · [FusionMath.h:123](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L123)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_dfee8ba25a523c7d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionDegreesToRadians](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L123)

- [`sensor\FusionFastInverseSqrt`](../../docs/core_catalog/bindings/sensor.lm2#L546)

  Вычисляет обратную величину квадратного корня. См. https://pizer.wordpress.com/2008/10/12/fast-inverse-square-root/.

  **Результат:** Обратная величина квадратному корню из x.

  **Форма вызова [`FusionFastInverseSqrt`](../../docs/core_catalog/bindings/sensor.lm2#L546):**

  ```lm2
  sensor\fusion\FusionFastInverseSqrt(input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [FusionMath.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-166)

  Источник: [FusionMath.h:160](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L160) · [FusionMath.h:166](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L166)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_ec8de1bb8135359f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionFastInverseSqrt](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L166)

- [`sensor\FusionMatrixMultiply`](../../docs/core_catalog/bindings/sensor.lm2#L693)

  Возвращает произведение матрицы и вектора: M * v.

  **Результат:** Умножение матрицы и вектора.

  **Форма вызова [`FusionMatrixMultiply`](../../docs/core_catalog/bindings/sensor.lm2#L693):**

  ```lm2
  sensor\fusion\FusionMatrixMultiply(input_m input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [FusionMath.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-512)

  Источник: [FusionMath.h:506](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L506) · [FusionMath.h:512](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L512)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_759132bf635fd23f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionMatrixMultiply](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L512)

- [`sensor\FusionMatrixScale`](../../docs/core_catalog/bindings/sensor.lm2#L707)

  Возвращает масштабированную матрицу.

  **Результат:** Масштабированная матрица.

  **Форма вызова [`FusionMatrixScale`](../../docs/core_catalog/bindings/sensor.lm2#L707):**

  ```lm2
  sensor\fusion\FusionMatrixScale(input_m input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [FusionMath.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-489)

  Источник: [FusionMath.h:483](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L483) · [FusionMath.h:489](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L489)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_4d7830d7412f265f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionMatrixScale](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L489)

- [`sensor\FusionQuaternionAdd`](../../docs/core_catalog/bindings/sensor.lm2#L283)

  Возвращает сумму двух кватернионов.

  **Результат:** Сумма двух кватернионов.

  **Форма вызова [`FusionQuaternionAdd`](../../docs/core_catalog/bindings/sensor.lm2#L283):**

  ```lm2
  sensor\fusion\FusionQuaternionAdd(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [FusionMath.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-347)

  Источник: [FusionMath.h:341](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L341) · [FusionMath.h:347](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L347)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_b4c472f1e46a1b36).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionQuaternionAdd](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L347)

- [`sensor\FusionQuaternionHadamard`](../../docs/core_catalog/bindings/sensor.lm2#L291)

  Возвращает произведение Адамара (поэлементное).

  **Результат:** Произведение Адамара (поэлементное).

  **Форма вызова [`FusionQuaternionHadamard`](../../docs/core_catalog/bindings/sensor.lm2#L291):**

  ```lm2
  sensor\fusion\FusionQuaternionHadamard(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [FusionMath.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-392)

  Источник: [FusionMath.h:386](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L386) · [FusionMath.h:392](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L392)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_72c8501d62a919ac).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionQuaternionHadamard](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L392)

- [`sensor\FusionQuaternionNorm`](../../docs/core_catalog/bindings/sensor.lm2#L343)

  Возвращает норму кватерниона.

  **Результат:** Кватернионная норма.

  **Форма вызова [`FusionQuaternionNorm`](../../docs/core_catalog/bindings/sensor.lm2#L343):**

  ```lm2
  sensor\fusion\FusionQuaternionNorm(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [FusionMath.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-463)

  Источник: [FusionMath.h:458](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L458) · [FusionMath.h:463](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L463)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_201b67b38aa81548).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionQuaternionNorm](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L463)

- [`sensor\FusionQuaternionNormSquared`](../../docs/core_catalog/bindings/sensor.lm2#L350)

  Возвращает квадрат нормы кватерниона.

  **Результат:** Норма кватерниона в квадрате.

  **Форма вызова [`FusionQuaternionNormSquared`](../../docs/core_catalog/bindings/sensor.lm2#L350):**

  ```lm2
  sensor\fusion\FusionQuaternionNormSquared(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [FusionMath.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-454)

  Источник: [FusionMath.h:449](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L449) · [FusionMath.h:454](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L454)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_75befd6da64c69ed).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionQuaternionNormSquared](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L454)

- [`sensor\FusionQuaternionNormalise`](../../docs/core_catalog/bindings/sensor.lm2#L332)

  Возвращает нормализованный кватернион.

  **Результат:** Нормализованный кватернион.

  **Форма вызова [`FusionQuaternionNormalise`](../../docs/core_catalog/bindings/sensor.lm2#L332):**

  ```lm2
  sensor\fusion\FusionQuaternionNormalise(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [FusionMath.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-472)

  Источник: [FusionMath.h:467](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L467) · [FusionMath.h:472](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L472)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_57cacfb8e74f78b1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionQuaternionNormalise](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L472)

- [`sensor\FusionQuaternionProduct`](../../docs/core_catalog/bindings/sensor.lm2#L299)

  Возвращает произведение кватернионов: a * b.

  **Результат:** Кватернионное произведение.

  **Форма вызова [`FusionQuaternionProduct`](../../docs/core_catalog/bindings/sensor.lm2#L299):**

  ```lm2
  sensor\fusion\FusionQuaternionProduct(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [FusionMath.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-410)

  Источник: [FusionMath.h:404](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L404) · [FusionMath.h:410](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L410)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_6ae9c3e734513099).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionQuaternionProduct](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L410)

- [`sensor\FusionQuaternionScale`](../../docs/core_catalog/bindings/sensor.lm2#L735)

  Возвращает масштабированный кватернион.

  **Результат:** Масштабированный кватернион.

  **Форма вызова [`FusionQuaternionScale`](../../docs/core_catalog/bindings/sensor.lm2#L735):**

  ```lm2
  sensor\fusion\FusionQuaternionScale(input_q input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [FusionMath.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-365)

  Источник: [FusionMath.h:359](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L359) · [FusionMath.h:365](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L365)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_9555842eeb11ffbf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionQuaternionScale](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L365)

- [`sensor\FusionQuaternionSum`](../../docs/core_catalog/bindings/sensor.lm2#L357)

  Возвращает сумму элементов.

  **Результат:** Сумма элементов.

  **Форма вызова [`FusionQuaternionSum`](../../docs/core_catalog/bindings/sensor.lm2#L357):**

  ```lm2
  sensor\fusion\FusionQuaternionSum(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [FusionMath.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-382)

  Источник: [FusionMath.h:377](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L377) · [FusionMath.h:382](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L382)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_2cf6f6c42310e9ac).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionQuaternionSum](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L382)

- [`sensor\FusionQuaternionToEuler`](../../docs/core_catalog/bindings/sensor.lm2#L310)

  Преобразует кватернион в углы Эйлера.

  **Результат:** Углы Эйлера.

  **Форма вызова [`FusionQuaternionToEuler`](../../docs/core_catalog/bindings/sensor.lm2#L310):**

  ```lm2
  sensor\fusion\FusionQuaternionToEuler(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [FusionMath.h:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-571)

  Источник: [FusionMath.h:562](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L562) · [FusionMath.h:571](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L571)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_03c4e193bdcaf6ff).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionQuaternionToEuler](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L571)

- [`sensor\FusionQuaternionToMatrix`](../../docs/core_catalog/bindings/sensor.lm2#L321)

  Преобразует кватернион в матрицу вращения.

  **Результат:** Матрица вращения.

  **Форма вызова [`FusionQuaternionToMatrix`](../../docs/core_catalog/bindings/sensor.lm2#L321):**

  ```lm2
  sensor\fusion\FusionQuaternionToMatrix(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [FusionMath.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-539)

  Источник: [FusionMath.h:530](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L530) · [FusionMath.h:539](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L539)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_e0e0ed3c0b0faf65).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionQuaternionToMatrix](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L539)

- [`sensor\FusionQuaternionVectorProduct`](../../docs/core_catalog/bindings/sensor.lm2#L721)

  Возвращает произведение кватерниона на вектор: q * v. Вектор рассматривается как кватернион с w = 0.

  **Результат:** Кватернионно-векторное произведение.

  **Форма вызова [`FusionQuaternionVectorProduct`](../../docs/core_catalog/bindings/sensor.lm2#L721):**

  ```lm2
  sensor\fusion\FusionQuaternionVectorProduct(input_q input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [FusionMath.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-433)

  Источник: [FusionMath.h:426](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L426) · [FusionMath.h:433](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L433)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_be35048c3fefb59e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionQuaternionVectorProduct](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L433)

- [`sensor\FusionRadiansToDegrees`](../../docs/core_catalog/bindings/sensor.lm2#L523)

  Преобразует радианы в градусы.

  **Результат:** Степени.

  **Форма вызова [`FusionRadiansToDegrees`](../../docs/core_catalog/bindings/sensor.lm2#L523):**

  ```lm2
  sensor\fusion\FusionRadiansToDegrees(input_radians)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [FusionMath.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-132)

  Источник: [FusionMath.h:127](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L127) · [FusionMath.h:132](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L132)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_35c7a1c25d1d4f6d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionRadiansToDegrees](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L132)

- [`sensor\FusionVectorAdd`](../../docs/core_catalog/bindings/sensor.lm2#L403)

  Возвращает сумму двух векторов.

  **Результат:** Сумма двух векторов.

  **Форма вызова [`FusionVectorAdd`](../../docs/core_catalog/bindings/sensor.lm2#L403):**

  ```lm2
  sensor\fusion\FusionVectorAdd(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [FusionMath.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-209)

  Источник: [FusionMath.h:203](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L203) · [FusionMath.h:209](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L209)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_c7ea014fad2437f9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionVectorAdd](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L209)

- [`sensor\FusionVectorCross`](../../docs/core_catalog/bindings/sensor.lm2#L411)

  Возвращает векторное произведение: крест b.

  **Результат:** Перекрестное произведение.

  **Форма вызова [`FusionVectorCross`](../../docs/core_catalog/bindings/sensor.lm2#L411):**

  ```lm2
  sensor\fusion\FusionVectorCross(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [FusionMath.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-286)

  Источник: [FusionMath.h:280](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L280) · [FusionMath.h:286](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L286)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_7889087a92396a4d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionVectorCross](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L286)

- [`sensor\FusionVectorDot`](../../docs/core_catalog/bindings/sensor.lm2#L440)

  Возвращает скалярное произведение.

  **Результат:** Точечное произведение.

  **Форма вызова [`FusionVectorDot`](../../docs/core_catalog/bindings/sensor.lm2#L440):**

  ```lm2
  sensor\fusion\FusionVectorDot(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [FusionMath.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-303)

  Источник: [FusionMath.h:297](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L297) · [FusionMath.h:303](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L303)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_b6b28cbf2b9567e5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionVectorDot](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L303)

- [`sensor\FusionVectorEqual`](../../docs/core_catalog/bindings/sensor.lm2#L453)

  Возвращает true, если векторы равны.

  **Результат:** Верно, если векторы равны.

  **Форма вызова [`FusionVectorEqual`](../../docs/core_catalog/bindings/sensor.lm2#L453):**

  ```lm2
  sensor\fusion\FusionVectorEqual(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [FusionMath.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-197)

  Источник: [FusionMath.h:191](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L191) · [FusionMath.h:197](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L197)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_44f740c921eef6bc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionVectorEqual](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L197)

- [`sensor\FusionVectorHadamard`](../../docs/core_catalog/bindings/sensor.lm2#L419)

  Возвращает произведение Адамара (поэлементное).

  **Результат:** Произведение Адамара (поэлементное).

  **Форма вызова [`FusionVectorHadamard`](../../docs/core_catalog/bindings/sensor.lm2#L419):**

  ```lm2
  sensor\fusion\FusionVectorHadamard(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [FusionMath.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-269)

  Источник: [FusionMath.h:263](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L263) · [FusionMath.h:269](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L269)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_20d9d586701c5734).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionVectorHadamard](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L269)

- [`sensor\FusionVectorIsZero`](../../docs/core_catalog/bindings/sensor.lm2#L500)

  Возвращает true, если вектор равен нулю.

  **Результат:** Истинно, если вектор равен нулю.

  **Форма вызова [`FusionVectorIsZero`](../../docs/core_catalog/bindings/sensor.lm2#L500):**

  ```lm2
  sensor\fusion\FusionVectorIsZero(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [FusionMath.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-187)

  Источник: [FusionMath.h:182](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L182) · [FusionMath.h:187](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L187)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_dae2363464d74ddf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionVectorIsZero](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L187)

- [`sensor\FusionVectorNorm`](../../docs/core_catalog/bindings/sensor.lm2#L475)

  Возвращает величину вектора.

  **Результат:** Величина вектора.

  **Форма вызова [`FusionVectorNorm`](../../docs/core_catalog/bindings/sensor.lm2#L475):**

  ```lm2
  sensor\fusion\FusionVectorNorm(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [FusionMath.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-321)

  Источник: [FusionMath.h:316](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L316) · [FusionMath.h:321](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L321)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_a9bea39014c06d51).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionVectorNorm](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L321)

- [`sensor\FusionVectorNormSquared`](../../docs/core_catalog/bindings/sensor.lm2#L482)

  Возвращает квадрат величины вектора.

  **Результат:** Величина вектора в квадрате.

  **Форма вызова [`FusionVectorNormSquared`](../../docs/core_catalog/bindings/sensor.lm2#L482):**

  ```lm2
  sensor\fusion\FusionVectorNormSquared(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [FusionMath.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-312)

  Источник: [FusionMath.h:307](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L307) · [FusionMath.h:312](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L312)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_a94df8d27e4f179c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionVectorNormSquared](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L312)

- [`sensor\FusionVectorNormalise`](../../docs/core_catalog/bindings/sensor.lm2#L464)

  Возвращает нормализованный вектор.

  **Результат:** Нормализованный вектор.

  **Форма вызова [`FusionVectorNormalise`](../../docs/core_catalog/bindings/sensor.lm2#L464):**

  ```lm2
  sensor\fusion\FusionVectorNormalise(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [FusionMath.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-330)

  Источник: [FusionMath.h:325](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L325) · [FusionMath.h:330](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L330)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_0b84d7006acb1d6e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionVectorNormalise](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L330)

- [`sensor\FusionVectorScale`](../../docs/core_catalog/bindings/sensor.lm2#L813)

  Возвращает масштабированный вектор.

  **Результат:** Масштабированный вектор.

  **Форма вызова [`FusionVectorScale`](../../docs/core_catalog/bindings/sensor.lm2#L813):**

  ```lm2
  sensor\fusion\FusionVectorScale(input_v input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [FusionMath.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-243)

  Источник: [FusionMath.h:237](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L237) · [FusionMath.h:243](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L243)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_be8af8241c0f719e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionVectorScale](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L243)

- [`sensor\FusionVectorSubtract`](../../docs/core_catalog/bindings/sensor.lm2#L427)

  Возвращает вычитание двух векторов: a - b.

  **Результат:** Вычитание двух векторов.

  **Форма вызова [`FusionVectorSubtract`](../../docs/core_catalog/bindings/sensor.lm2#L427):**

  ```lm2
  sensor\fusion\FusionVectorSubtract(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [FusionMath.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-226)

  Источник: [FusionMath.h:220](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L220) · [FusionMath.h:226](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L226)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_76a3850b6af6b646).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionVectorSubtract](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L226)

- [`sensor\FusionVectorSum`](../../docs/core_catalog/bindings/sensor.lm2#L489)

  Возвращает сумму элементов.

  **Результат:** Сумма элементов.

  **Форма вызова [`FusionVectorSum`](../../docs/core_catalog/bindings/sensor.lm2#L489):**

  ```lm2
  sensor\fusion\FusionVectorSum(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [FusionMath.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=ru#line-259)

  Источник: [FusionMath.h:254](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L254) · [FusionMath.h:259](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L259)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_c46b4c0d52f40eed).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion: FusionVectorSum](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L259)

<a id="example-capi_dfee8ba25a523c7d"></a>
### Пример: `sensor\FusionDegreesToRadians`

Перевод 180 градусов в радианы.

```lm2
Examples:
    usage:
        const_float: degrees 180.0
        return: float
        run:
            return: sensor\FusionDegreesToRadians(degrees)
```

С этими начальными значениями вызов в CODE:

```lm2
C99Help_control_extra_fusion\Examples\usage\run()
```

Проверка ожидает нативный результат: `3.141592653589793 ± 0.000001`.

[Пример LMX](../../docs/core_catalog/bindings/control_extra_fusion.help.lm2#L42) · [Проверка LMX](../../docs/core_catalog/bindings/control_extra_fusion.help.lm2#L54)

Статус исполнения проверок: `NOT_RUN`.

<a id="purpose-configuration"></a>
## Параметры и события

| Аргументы | Назначение и использование |
| --- | --- |
| `alignment`, `convention` | Перестановка/направления осей датчика и координатное соглашение; функции `ToString` возвращают их названия. |
| `sensor` | Трёхкомпонентный вектор показаний Fusion; `FusionRemap` возвращает его с переставленными осями и выбранными знаками. |

- [`sensor\FusionConventionToString`](../../docs/core_catalog/bindings/sensor.lm2#L249)

  Возвращает строковое представление соглашения о земных осях.

  **Результат:** Строковое представление соглашения о земных осях.

  **Форма вызова [`FusionConventionToString`](../../docs/core_catalog/bindings/sensor.lm2#L249):**

  ```lm2
  sensor\fusion\FusionConventionToString(input_convention)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [FusionConvention.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionConvention.c&lang=ru#line-20)

  Источник: [FusionConvention.c:15](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionConvention.c#L15) · [FusionConvention.h:26](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionConvention.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_05764c99e17b0f39).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion](https://github.com/xioTechnologies/Fusion)

- [`sensor\FusionRemap`](../../docs/core_catalog/bindings/sensor.lm2#L783)

  Переназначает оси датчика на каркас тела.

  **Результат:** Датчик переназначен на корпус кузова.

  **Форма вызова [`FusionRemap`](../../docs/core_catalog/bindings/sensor.lm2#L783):**

  ```lm2
  sensor\fusion\FusionRemap(input_sensor input_alignment)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [FusionRemap.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionRemap.h&lang=ru#line-66)

  Источник: [FusionRemap.h:60](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionRemap.h#L60) · [FusionRemap.h:66](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionRemap.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_2f13d24f58d1e3fa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion](https://github.com/xioTechnologies/Fusion)

- [`sensor\FusionRemapAlignmentToString`](../../docs/core_catalog/bindings/sensor.lm2#L379)

  Возвращает строковое представление alignment.

  **Результат:** Строковое представление alignment.

  **Форма вызова [`FusionRemapAlignmentToString`](../../docs/core_catalog/bindings/sensor.lm2#L379):**

  ```lm2
  sensor\fusion\FusionRemapAlignmentToString(input_alignment)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [FusionRemap.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionRemap.c&lang=ru#line-20)

  Источник: [FusionRemap.c:15](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionRemap.c#L15) · [FusionRemap.h:55](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionRemap.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#method-capi_6b842cf432c65c1e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sensor fusion (англ.)](https://en.wikipedia.org/wiki/Sensor_fusion) · [Википедия: Датчик](https://ru.wikipedia.org/wiki/%D0%94%D0%B0%D1%82%D1%87%D0%B8%D0%BA) · [Репозиторий: fusion](https://github.com/xioTechnologies/Fusion)

[Все группы операторов](../operators.ru.md)
