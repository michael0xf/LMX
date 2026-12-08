# Захват изображений

Захват изображений — библиотека SDL 3.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\capture`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L1488) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

## Содержание

- [Получение кадров](#purpose-capture)
- [Камеры и режимы](#purpose-devices)

<a id="purpose-capture"></a>
## Получение кадров

Полученный кадр предоставляется камерой во временное пользование. Обработайте его и верните через SDL_ReleaseCameraFrame; время получения кадра можно использовать для синхронизации с другими потоками данных.

Например, для обработки одного кадра получите его через SDL_AcquireCameraFrame, прочитайте пиксели и верните тот же кадр через SDL_ReleaseCameraFrame. Следующий кадр получают отдельным вызовом.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `camera` | Открытая камера. Полученный от неё кадр возвращается той же камере после использования. |
| `timestampNS` | Выходная временная метка кадра в наносекундах. |
| `frame` | Поверхность кадра, полученная через AcquireCameraFrame. |

- [`image\capture\AcquireCameraFrame`](../../docs/core_catalog/bindings/image.lm2#L1680)

  Приобретите рамку.

  **Результат:** новый frame видео об успехе, NULL, если он в данный момент недоступен.

  **Форма вызова [`SDL_AcquireCameraFrame`](../../docs/core_catalog/bindings/image.lm2#L1680):**

  ```lm2
  image\capture\sdl\AcquireCameraFrame(input_camera input_timestampNS)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_camera.c:1274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=ru#line-1274)

  Источник: [SDL_camera.h:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L443) · [SDL_camera.h:484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L484)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9bcd0b3f8791c65b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_AcquireCameraFrame](https://wiki.libsdl.org/SDL3/SDL_AcquireCameraFrame) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\ReleaseCameraFrame`](../../docs/core_catalog/bindings/image.lm2#L1666)

  Выпустите frame видео, полученного с камеры.

  **Форма вызова [`SDL_ReleaseCameraFrame`](../../docs/core_catalog/bindings/image.lm2#L1666):**

  ```lm2
  image\capture\sdl\ReleaseCameraFrame(input_camera input_frame)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_camera.c:1321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=ru#line-1321)

  Источник: [SDL_camera.h:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L486) · [SDL_camera.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L512)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_69de6077883963b4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ReleaseCameraFrame](https://wiki.libsdl.org/SDL3/SDL_ReleaseCameraFrame) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="purpose-devices"></a>
## Камеры и режимы

Сначала перечислите камеры и поддерживаемые форматы, затем откройте выбранную камеру. После разрешения доступа получайте кадры; завершив захват, закройте устройство.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `instance_id`, `camera` | Идентификатор найденной камеры или уже открытая камера. |
| `spec` | Желаемый режим при открытии или выходное описание фактически выбранного режима. |
| `count` | Место для количества найденных устройств или режимов. |
| `index` | Индекс драйвера в перечисляемом списке. |

- [`image\capture\CloseCamera`](../../docs/core_catalog/bindings/image.lm2#L1746)

  Используйте эту function, чтобы выключить обработку камеры и закрыть устройство камеры.

  **Форма вызова [`SDL_CloseCamera`](../../docs/core_catalog/bindings/image.lm2#L1746):**

  ```lm2
  image\capture\sdl\CloseCamera(input_camera)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_camera.c:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=ru#line-663)

  Источник: [SDL_camera.h:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L514) · [SDL_camera.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L527)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_30b61ed041e7f448).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CloseCamera](https://wiki.libsdl.org/SDL3/SDL_CloseCamera) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\GetCameraDriver`](../../docs/core_catalog/bindings/image.lm2#L1611)

  Используйте эту function, чтобы получить имя встроенного драйвера камеры.

  **Результат:** имя драйвера камеры по запрошенному index или NULL, если указан неверный index.

  **Форма вызова [`SDL_GetCameraDriver`](../../docs/core_catalog/bindings/image.lm2#L1611):**

  ```lm2
  image\capture\sdl\GetCameraDriver(input_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_camera.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=ru#line-70)

  Источник: [SDL_camera.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L177) · [SDL_camera.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L199)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8bfea0071e53dcef).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetCameraDriver](https://wiki.libsdl.org/SDL3/SDL_GetCameraDriver) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\GetCameraFormat`](../../docs/core_catalog/bindings/image.lm2#L1654)

  Получите спецификацию, которую камера использует при создании изображений.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetCameraFormat`](../../docs/core_catalog/bindings/image.lm2#L1654):**

  ```lm2
  image\capture\sdl\GetCameraFormat(input_camera input_spec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_camera.c:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=ru#line-669)

  Источник: [SDL_camera.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L417) · [SDL_camera.h:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L441)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_34a04da49b26cb75).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetCameraFormat](https://wiki.libsdl.org/SDL3/SDL_GetCameraFormat) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\GetCameraID`](../../docs/core_catalog/bindings/image.lm2#L1714)

  Получите instance ID открытой камеры.

  **Результат:** instance ID указанной камеры в случае успеха или 0 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetCameraID`](../../docs/core_catalog/bindings/image.lm2#L1714):**

  ```lm2
  image\capture\sdl\GetCameraID(input_camera)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_camera.c:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=ru#line-1363)

  Источник: [SDL_camera.h:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L389) · [SDL_camera.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L402)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c5342cdf96d03741).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetCameraID](https://wiki.libsdl.org/SDL3/SDL_GetCameraID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\GetCameraName`](../../docs/core_catalog/bindings/image.lm2#L1529)

  Получите удобочитаемое имя устройства для камеры.

  **Результат:** удобочитаемое имя устройства или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetCameraName`](../../docs/core_catalog/bindings/image.lm2#L1529):**

  ```lm2
  image\capture\sdl\GetCameraName(input_instance_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_camera.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=ru#line-694)

  Источник: [SDL_camera.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L273) · [SDL_camera.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L286)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d69a0dd7bddd2857).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetCameraName](https://wiki.libsdl.org/SDL3/SDL_GetCameraName) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\GetCameraPermissionState`](../../docs/core_catalog/bindings/image.lm2#L1726)

  Запросить, разрешен ли доступ к камере пользователем.

  **Результат:** значение SDL_CameraPermissionState, указывающее, предоставлен ли доступ, или `SDL_CAMERA_PERMISSION_STATE_PENDING`, если решение еще не принято.

  **Форма вызова [`SDL_GetCameraPermissionState`](../../docs/core_catalog/bindings/image.lm2#L1726):**

  ```lm2
  image\capture\sdl\GetCameraPermissionState(input_camera)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_camera.c:1400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=ru#line-1400)

  Источник: [SDL_camera.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L354) · [SDL_camera.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L387)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f384d518dfc1d80f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetCameraPermissionState](https://wiki.libsdl.org/SDL3/SDL_GetCameraPermissionState) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\GetCameraPosition`](../../docs/core_catalog/bindings/image.lm2#L1518)

  Получите положение камеры относительно системы.

  **Результат:** положение камеры на аппаратном обеспечении системы.

  **Форма вызова [`SDL_GetCameraPosition`](../../docs/core_catalog/bindings/image.lm2#L1518):**

  ```lm2
  image\capture\sdl\GetCameraPosition(input_instance_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_camera.c:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=ru#line-705)

  Источник: [SDL_camera.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L288) · [SDL_camera.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L305)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_31594885ba8bebe8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetCameraPosition](https://wiki.libsdl.org/SDL3/SDL_GetCameraPosition) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\GetCameraProperties`](../../docs/core_catalog/bindings/image.lm2#L1737)

  Получите свойства, связанные с открытой камерой.

  **Результат:** допустимое свойство ID в случае успеха или 0 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetCameraProperties`](../../docs/core_catalog/bindings/image.lm2#L1737):**

  ```lm2
  image\capture\sdl\GetCameraProperties(input_camera)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_camera.c:1380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=ru#line-1380)

  Источник: [SDL_camera.h:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L404) · [SDL_camera.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L415)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c36804611d811084).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetCameraProperties](https://wiki.libsdl.org/SDL3/SDL_GetCameraProperties) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\GetCameraSupportedFormats`](../../docs/core_catalog/bindings/image.lm2#L1640)

  Получите список собственных format/размеров, которые поддерживает камера.

  **Результат:** завершающийся array pointer NULL на SDL_CameraSpec или NULL в случае сбоя; вызовите SDL_GetError() для получения дополнительной информации. Это единственное выделение, которое следует освободить с помощью SDL_free(), когда оно больше не нужно.

  **Форма вызова [`SDL_GetCameraSupportedFormats`](../../docs/core_catalog/bindings/image.lm2#L1640):**

  ```lm2
  image\capture\sdl\GetCameraSupportedFormats(input_instance_id input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_camera.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=ru#line-763)

  Источник: [SDL_camera.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L234) · [SDL_camera.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L271)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8978671d92507780).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetCameraSupportedFormats](https://wiki.libsdl.org/SDL3/SDL_GetCameraSupportedFormats) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\GetCameras`](../../docs/core_catalog/bindings/image.lm2#L1759)

  Получите список подключенных в данный момент устройств камер.

  **Результат:** Array ID camera instance, завершающийся 0, либо NULL при ошибке; для подробностей вызовите SDL_GetError(). Когда array больше не нужен, освободите его с помощью SDL_free().

  **Форма вызова [`SDL_GetCameras`](../../docs/core_catalog/bindings/image.lm2#L1759):**

  ```lm2
  image\capture\sdl\GetCameras(input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_camera.c:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=ru#line-730)

  Источник: [SDL_camera.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L217) · [SDL_camera.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L232)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ee89de84fe64548e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetCameras](https://wiki.libsdl.org/SDL3/SDL_GetCameras) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\GetCurrentCameraDriver`](../../docs/core_catalog/bindings/image.lm2#L1691)

  Получите имя текущего драйвера камеры.

  **Результат:** имя текущего драйвера камеры или NULL, если драйвер не был инициализирован.

  **Форма вызова [`SDL_GetCurrentCameraDriver`](../../docs/core_catalog/bindings/image.lm2#L1691):**

  ```lm2
  image\capture\sdl\GetCurrentCameraDriver()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [SDL_camera.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=ru#line-79)

  Источник: [SDL_camera.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L201) · [SDL_camera.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L215)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4f96e13cd3f95bdc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetCurrentCameraDriver](https://wiki.libsdl.org/SDL3/SDL_GetCurrentCameraDriver) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\GetNumCameraDrivers`](../../docs/core_catalog/bindings/image.lm2#L1701)

  Используйте эту function, чтобы получить количество встроенных драйверов камеры.

  **Результат:** количество встроенных драйверов камеры.

  **Форма вызова [`SDL_GetNumCameraDrivers`](../../docs/core_catalog/bindings/image.lm2#L1701):**

  ```lm2
  image\capture\sdl\GetNumCameraDrivers()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [SDL_camera.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=ru#line-65)

  Источник: [SDL_camera.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L154) · [SDL_camera.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0f15ddd576f7c122).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetNumCameraDrivers](https://wiki.libsdl.org/SDL3/SDL_GetNumCameraDrivers) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\OpenCamera`](../../docs/core_catalog/bindings/image.lm2#L1625)

  Откройте устройство видеозаписи ("camera").

  **Результат:** object SDL_Camera или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_OpenCamera`](../../docs/core_catalog/bindings/image.lm2#L1625):**

  ```lm2
  image\capture\sdl\OpenCamera(input_instance_id input_spec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_camera.c:1202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=ru#line-1202)

  Источник: [SDL_camera.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L307) · [SDL_camera.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L352)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ba6d0446f4450605).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_OpenCamera](https://wiki.libsdl.org/SDL3/SDL_OpenCamera) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

[Все группы операторов](../operators.ru.md)
