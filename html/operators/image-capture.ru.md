# Захват изображений

Захват изображений — библиотека SDL 3.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\capture`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L1472) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`image\capture\AcquireCameraFrame`](../../docs/core_catalog/bindings/image.lm2#L1654)

  Приобретите рамку.

  **Результат:** новый frame видео об успехе, NULL, если он в данный момент недоступен.

  **Форма вызова [`SDL_AcquireCameraFrame`](../../docs/core_catalog/bindings/image.lm2#L1654):**

  ```lm2
  image\capture\sdl\AcquireCameraFrame(input_camera input_timestampNS)
  ```

  <a id="worked-capi_9bcd0b3f8791c65b"></a>
  **Пример на LMX · `SDL_AcquireCameraFrame`**

  Сохраним адрес, возвращённый `AcquireCameraFrame`, и проверим его перед обращением к данным.

  ```lm2
  @image\capture\sdl\SDL_Surface: address := image\capture\sdl\AcquireCameraFrame(camera timestampNS)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Фрейм — это pointer memory на данные изображения, размер и format которого задаются спецификацией, запрашиваемой при открытии устройства.

  Это неблокирующий API. Если доступен frame, возвращается поверхность, отличная от NULL, а timestampNS будет заполнен ненулевым значением.

  Обратите внимание, что в случае ошибки также может возвращаться NULL, но NULL сам по себе является нормальным и просто означает, что новый frame еще не доступен. Обратите внимание, что даже если устройство камеры выходит из строя (камера USB отключена от сети во время использования и т. д.), SDL отправит событие отдельно, чтобы уведомить приложение, но продолжит предоставлять пустые frame с постоянными интервалами до тех пор, пока не будет вызван SDL_CloseCamera(), поэтому реальный сбой здесь почти всегда является состоянием нехватки memory.

  После использования frame следует освободить с помощью SDL_ReleaseCameraFrame(). Если вы этого не сделаете, система может перестать предоставлять больше видео!

  Не вызывайте SDL_DestroySurface() на возвращаемой поверхности! Его необходимо вернуть подсистеме камеры с SDL_ReleaseCameraFrame!

  Если система ожидает, пока пользователь подтвердит доступ к камере, как того требуют некоторые платформы, она вернет NULL (нет доступных frame); вам следует либо дождаться события SDL_EVENT_CAMERA_DEVICE_APPROVED (или SDL_EVENT_CAMERA_DEVICE_DENIED), либо время от времени опрашивать SDL_GetCameraPermissionState(), пока он не вернет ненулевое значение.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_ReleaseCameraFrame

  </details>

  **Реализация C:** [SDL_camera.c:1274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=ru#line-1274)

  Источник: [SDL_camera.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=ru#line-443) · [Адаптер LMX: image.lm2:1645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1645) · [SDL_camera.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=ru#line-484) · [Адаптер LMX: image.lm2:1645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1645)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9bcd0b3f8791c65b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_AcquireCameraFrame](https://wiki.libsdl.org/SDL3/SDL_AcquireCameraFrame) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\ReleaseCameraFrame`](../../docs/core_catalog/bindings/image.lm2#L1640)

  Выпустите frame видео, полученного с камеры.

  **Форма вызова [`SDL_ReleaseCameraFrame`](../../docs/core_catalog/bindings/image.lm2#L1640):**

  ```lm2
  image\capture\sdl\ReleaseCameraFrame(input_camera input_frame)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Позвольте серверной части повторно использовать внутренний buffer для камеры.

  Эту function _must_ можно вызывать только для поверхностных object, возвращаемых function SDL_AcquireCameraFrame(). Эту function следует вызывать как можно быстрее после получения, поскольку SDL сохраняет небольшую queue FIFO поверхностей для видеокадров; если поверхности не освобождаются своевременно, SDL может удалить предстоящие видеокадры с камеры.

  Если приложению необходимо сохранить поверхность в течение длительного времени, им следует сделать ее копию и выпустить оригинал.

  Приложение не должно снова использовать поверхность после вызова этой function; предположим, что поверхность освобождена и pointer недействителен.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_AcquireCameraFrame

  </details>

  **Реализация C:** [SDL_camera.c:1321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=ru#line-1321)

  Источник: [SDL_camera.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=ru#line-486) · [Адаптер LMX: image.lm2:1633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1633) · [SDL_camera.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=ru#line-512) · [Адаптер LMX: image.lm2:1633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1633)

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

- [`image\capture\CloseCamera`](../../docs/core_catalog/bindings/image.lm2#L1720)

  Используйте эту function, чтобы выключить обработку камеры и закрыть устройство камеры.

  **Форма вызова [`SDL_CloseCamera`](../../docs/core_catalog/bindings/image.lm2#L1720):**

  ```lm2
  image\capture\sdl\CloseCamera(input_camera)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  безопасность thread: эту function можно безопасно вызывать из любого thread, но ни один thread не может ссылаться на `device` после вызова этой function.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_OpenCamera

  </details>

  **Реализация C:** [SDL_camera.c:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=ru#line-663)

  Источник: [SDL_camera.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=ru#line-514) · [Адаптер LMX: image.lm2:1715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1715) · [SDL_camera.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=ru#line-527) · [Адаптер LMX: image.lm2:1715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1715)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_30b61ed041e7f448).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CloseCamera](https://wiki.libsdl.org/SDL3/SDL_CloseCamera) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\GetCameraDriver`](../../docs/core_catalog/bindings/image.lm2#L1585)

  Используйте эту function, чтобы получить имя встроенного драйвера камеры.

  **Результат:** имя драйвера камеры по запрошенному index или NULL, если указан неверный index.

  **Форма вызова [`SDL_GetCameraDriver`](../../docs/core_catalog/bindings/image.lm2#L1585):**

  ```lm2
  image\capture\sdl\GetCameraDriver(input_index)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Список драйверов камеры приведен в том порядке, в котором они обычно инициализируются по умолчанию; драйверы, которые кажется разумнее выбрать первыми (насколько считают разработчики SDL), находятся в списке раньше.

  Имена драйверов представляют собой простые идентификаторы с низким ASCII, например "v4l2",
  "coremedia"  или "android". Они никогда не содержат символов Юникода и не являются именами собственными.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetNumCameraDrivers

  </details>

  **Реализация C:** [SDL_camera.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=ru#line-70)

  Источник: [SDL_camera.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=ru#line-177) · [Адаптер LMX: image.lm2:1578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1578) · [SDL_camera.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=ru#line-199) · [Адаптер LMX: image.lm2:1578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1578)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8bfea0071e53dcef).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetCameraDriver](https://wiki.libsdl.org/SDL3/SDL_GetCameraDriver) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\GetCameraFormat`](../../docs/core_catalog/bindings/image.lm2#L1628)

  Получите спецификацию, которую камера использует при создании изображений.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetCameraFormat`](../../docs/core_catalog/bindings/image.lm2#L1628):**

  ```lm2
  image\capture\sdl\GetCameraFormat(input_camera input_spec)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что это может быть не собственный format оборудования, поскольку SDL может незаметно конвертироваться в этот format.

  Если система ожидает, пока пользователь одобрит доступ к камере, как того требуют некоторые платформы, она вернет false, но это не обязательно является фатальной ошибкой; вам следует либо дождаться события SDL_EVENT_CAMERA_DEVICE_APPROVED (или SDL_EVENT_CAMERA_DEVICE_DENIED), либо время от времени опрашивать SDL_GetCameraPermissionState(), пока он не вернет ненулевое значение.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_OpenCamera

  </details>

  **Реализация C:** [SDL_camera.c:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=ru#line-669)

  Источник: [SDL_camera.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=ru#line-417) · [Адаптер LMX: image.lm2:1619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1619) · [SDL_camera.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=ru#line-441) · [Адаптер LMX: image.lm2:1619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1619)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_34a04da49b26cb75).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetCameraFormat](https://wiki.libsdl.org/SDL3/SDL_GetCameraFormat) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\GetCameraID`](../../docs/core_catalog/bindings/image.lm2#L1688)

  Получите instance ID открытой камеры.

  **Результат:** instance ID указанной камеры в случае успеха или 0 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetCameraID`](../../docs/core_catalog/bindings/image.lm2#L1688):**

  ```lm2
  image\capture\sdl\GetCameraID(input_camera)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_OpenCamera

  </details>

  **Реализация C:** [SDL_camera.c:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=ru#line-1363)

  Источник: [SDL_camera.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=ru#line-389) · [Адаптер LMX: image.lm2:1680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1680) · [SDL_camera.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=ru#line-402) · [Адаптер LMX: image.lm2:1680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1680)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c5342cdf96d03741).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetCameraID](https://wiki.libsdl.org/SDL3/SDL_GetCameraID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\GetCameraName`](../../docs/core_catalog/bindings/image.lm2#L1513)

  Получите удобочитаемое имя устройства для камеры.

  **Результат:** удобочитаемое имя устройства или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetCameraName`](../../docs/core_catalog/bindings/image.lm2#L1513):**

  ```lm2
  image\capture\sdl\GetCameraName(input_instance_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetCameras

  </details>

  **Реализация C:** [SDL_camera.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=ru#line-694)

  Источник: [SDL_camera.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=ru#line-273) · [Адаптер LMX: image.lm2:1506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1506) · [SDL_camera.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=ru#line-286) · [Адаптер LMX: image.lm2:1506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1506)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d69a0dd7bddd2857).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetCameraName](https://wiki.libsdl.org/SDL3/SDL_GetCameraName) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\GetCameraPermissionState`](../../docs/core_catalog/bindings/image.lm2#L1700)

  Запросить, разрешен ли доступ к камере пользователем.

  **Результат:** значение SDL_CameraPermissionState, указывающее, предоставлен ли доступ, или `SDL_CAMERA_PERMISSION_STATE_PENDING`, если решение еще не принято.

  **Форма вызова [`SDL_GetCameraPermissionState`](../../docs/core_catalog/bindings/image.lm2#L1700):**

  ```lm2
  image\capture\sdl\GetCameraPermissionState(input_camera)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Камеры не будут работать между моментом открытия устройства приложением и моментом, когда пользователь разрешает доступ к оборудованию. На некоторых платформах это отображается в виде всплывающего диалогового окна, в котором пользователь должен явно одобрить доступ; в других случаях одобрение может быть неявным и вообще не предупреждать пользователя.

  Эту function можно использовать для проверки статуса этого утверждения. Он вернет SDL_CAMERA_PERMISSION_STATE_PENDING, если ожидает ответа пользователя, SDL_CAMERA_PERMISSION_STATE_APPROVED, если камера одобрена для использования, и SDL_CAMERA_PERMISSION_STATE_DENIED, если пользователь запретил доступ.

  Вместо опроса с помощью этой function вы можете дождаться события SDL_EVENT_CAMERA_DEVICE_APPROVED (или SDL_EVENT_CAMERA_DEVICE_DENIED) в стандартном event loop SDL, которое гарантированно будет отправлено один раз при принятии решения о разрешении на использование камеры.

  Если камера отклонена, ничего не остается, как вызвать SDL_CloseCamera(), чтобы избавиться от нее.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_OpenCamera
  са: SDL_CloseCamera

  </details>

  **Реализация C:** [SDL_camera.c:1400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=ru#line-1400)

  Источник: [SDL_camera.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=ru#line-354) · [Адаптер LMX: image.lm2:1692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1692) · [SDL_camera.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=ru#line-387) · [Адаптер LMX: image.lm2:1692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1692)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f384d518dfc1d80f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetCameraPermissionState](https://wiki.libsdl.org/SDL3/SDL_GetCameraPermissionState) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\GetCameraPosition`](../../docs/core_catalog/bindings/image.lm2#L1502)

  Получите положение камеры относительно системы.

  **Результат:** положение камеры на аппаратном обеспечении системы.

  **Форма вызова [`SDL_GetCameraPosition`](../../docs/core_catalog/bindings/image.lm2#L1502):**

  ```lm2
  image\capture\sdl\GetCameraPosition(input_instance_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Большинство платформ сообщают UNKNOWN, но мобильные устройства, такие как телефоны, часто могут различать камеры на передней панели устройства (которая направлена на пользователя, для съемки "selfies") и камеры на задней панели (для съемки в направлении, в котором смотрит пользователь).

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetCameras

  </details>

  **Реализация C:** [SDL_camera.c:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=ru#line-705)

  Источник: [SDL_camera.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=ru#line-288) · [Адаптер LMX: image.lm2:1495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1495) · [SDL_camera.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=ru#line-305) · [Адаптер LMX: image.lm2:1495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1495)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_31594885ba8bebe8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetCameraPosition](https://wiki.libsdl.org/SDL3/SDL_GetCameraPosition) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\GetCameraProperties`](../../docs/core_catalog/bindings/image.lm2#L1711)

  Получите свойства, связанные с открытой камерой.

  **Результат:** допустимое свойство ID в случае успеха или 0 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetCameraProperties`](../../docs/core_catalog/bindings/image.lm2#L1711):**

  ```lm2
  image\capture\sdl\GetCameraProperties(input_camera)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_camera.c:1380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=ru#line-1380)

  Источник: [SDL_camera.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=ru#line-404) · [Адаптер LMX: image.lm2:1704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1704) · [SDL_camera.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=ru#line-415) · [Адаптер LMX: image.lm2:1704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1704)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c36804611d811084).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetCameraProperties](https://wiki.libsdl.org/SDL3/SDL_GetCameraProperties) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\GetCameraSupportedFormats`](../../docs/core_catalog/bindings/image.lm2#L1614)

  Получите список собственных format/размеров, которые поддерживает камера.

  **Результат:** завершающийся array pointer NULL на SDL_CameraSpec или NULL в случае сбоя; вызовите SDL_GetError() для получения дополнительной информации. Это единственное выделение, которое следует освободить с помощью SDL_free(), когда оно больше не нужно.

  **Форма вызова [`SDL_GetCameraSupportedFormats`](../../docs/core_catalog/bindings/image.lm2#L1614):**

  ```lm2
  image\capture\sdl\GetCameraSupportedFormats(input_instance_id input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращается список всех format и размеров frame, которые может предложить конкретная камера. Это полезно, если ваше приложение может принимать различные format и размеры изображений и поэтому необходимо найти оптимальную спецификацию, не требующую преобразования.

  Эта function не является строго обязательной; если вы вызываете SDL_OpenCamera со спецификацией NULL, SDL выберет для вас собственный format, и если вместо этого вы укажете желаемый format, он прозрачно преобразуется в запрошенный format от вашего имени.

  Если `count` не NULL, он будет заполнен количеством элементов в возвращаемом array.

  Обратите внимание, что камера имеет право предоставлять пустой список. Именно это и произойдет в сборках Emscripten, поскольку эта платформа не сообщит _anything_ о доступных камерах, пока вы не откроете одну из них, и даже не скажет, есть ли в _is_ камера, пока пользователь не даст вам разрешение на проверку через пугающее всплывающее окно с предупреждением.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetCameras
  са: SDL_OpenCamera

  </details>

  **Реализация C:** [SDL_camera.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=ru#line-763)

  Источник: [SDL_camera.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=ru#line-234) · [Адаптер LMX: image.lm2:1604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1604) · [SDL_camera.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=ru#line-271) · [Адаптер LMX: image.lm2:1604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1604)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8978671d92507780).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetCameraSupportedFormats](https://wiki.libsdl.org/SDL3/SDL_GetCameraSupportedFormats) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\GetCameras`](../../docs/core_catalog/bindings/image.lm2#L1733)

  Получите список подключенных в данный момент устройств камер.

  **Результат:** Array ID camera instance, завершающийся 0, либо NULL при ошибке; для подробностей вызовите SDL_GetError(). Когда array больше не нужен, освободите его с помощью SDL_free().

  **Форма вызова [`SDL_GetCameras`](../../docs/core_catalog/bindings/image.lm2#L1733):**

  ```lm2
  image\capture\sdl\GetCameras(input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_OpenCamera

  </details>

  **Реализация C:** [SDL_camera.c:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=ru#line-730)

  Источник: [SDL_camera.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=ru#line-217) · [Адаптер LMX: image.lm2:1725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1725) · [SDL_camera.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=ru#line-232) · [Адаптер LMX: image.lm2:1725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1725)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ee89de84fe64548e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetCameras](https://wiki.libsdl.org/SDL3/SDL_GetCameras) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\GetCurrentCameraDriver`](../../docs/core_catalog/bindings/image.lm2#L1665)

  Получите имя текущего драйвера камеры.

  **Результат:** имя текущего драйвера камеры или NULL, если драйвер не был инициализирован.

  **Форма вызова [`SDL_GetCurrentCameraDriver`](../../docs/core_catalog/bindings/image.lm2#L1665):**

  ```lm2
  image\capture\sdl\GetCurrentCameraDriver()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Имена драйверов — это простые идентификаторы с низким ASCII, например "v4l2",
  "coremedia"  или "android". Они никогда не содержат символов Юникода и не являются именами собственными.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_camera.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=ru#line-79)

  Источник: [SDL_camera.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=ru#line-201) · [Адаптер LMX: image.lm2:1658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1658) · [SDL_camera.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=ru#line-215) · [Адаптер LMX: image.lm2:1658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1658)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4f96e13cd3f95bdc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetCurrentCameraDriver](https://wiki.libsdl.org/SDL3/SDL_GetCurrentCameraDriver) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\GetNumCameraDrivers`](../../docs/core_catalog/bindings/image.lm2#L1675)

  Используйте эту function, чтобы получить количество встроенных драйверов камеры.

  **Результат:** количество встроенных драйверов камеры.

  **Форма вызова [`SDL_GetNumCameraDrivers`](../../docs/core_catalog/bindings/image.lm2#L1675):**

  ```lm2
  image\capture\sdl\GetNumCameraDrivers()
  ```

  <a id="worked-capi_0f15ddd576f7c122"></a>
  **Пример на LMX · `SDL_GetNumCameraDrivers`**

  Сравним результат `GetNumCameraDrivers` с порогом 16, включая саму границу.

  ```lm2
  int: measured := image\capture\sdl\GetNumCameraDrivers()
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function возвращает жестко запрограммированное число. Это никогда не возвращает отрицательное значение; если в эту сборку SDL нет драйверов, эта function возвращает ноль. Наличие драйвера в этом списке не означает, что он будет работать, это просто означает, что SDL способен взаимодействовать с этим интерфейсом. Например, сборка SDL может иметь поддержку v4l2, но если поддержка ядра отсутствует, драйвер v4l2 SDL не будет работать при использовании.

  По умолчанию SDL пробует все драйверы в предпочтительном порядке, пока один из них не окажется пригодным для использования.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetCameraDriver

  </details>

  **Реализация C:** [SDL_camera.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=ru#line-65)

  Источник: [SDL_camera.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=ru#line-154) · [Адаптер LMX: image.lm2:1668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1668) · [SDL_camera.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=ru#line-175) · [Адаптер LMX: image.lm2:1668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1668)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0f15ddd576f7c122).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetNumCameraDrivers](https://wiki.libsdl.org/SDL3/SDL_GetNumCameraDrivers) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\OpenCamera`](../../docs/core_catalog/bindings/image.lm2#L1599)

  Откройте устройство видеозаписи ("camera").

  **Результат:** object SDL_Camera или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_OpenCamera`](../../docs/core_catalog/bindings/image.lm2#L1599):**

  ```lm2
  image\capture\sdl\OpenCamera(input_instance_id input_spec)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вы можете открыть устройство с любыми разумными характеристиками, и, если оборудование не может напрямую его поддерживать, оно легко преобразует данные в запрошенный format. Это может повлечь за собой накладные расходы, включая масштабирование данных изображения.

  Если вы предпочитаете принять любой format, предлагаемый устройством, вы можете передать здесь спецификацию NULL, и он выберет ее для вас (и вы можете напрямую использовать function преобразования/масштабирования SDL_Surface, если это необходимо).

  Вы можете вызвать SDL_GetCameraFormat(), чтобы получить фактический format данных, если передадите здесь спецификацию NULL. Вы можете увидеть точные характеристики, которые устройство может поддерживать без преобразования, с помощью SDL_GetCameraSupportedFormats().

  SDL  не будет пытаться эмулировать частоту frame; он попытается установить для оборудования скорость, наиболее близкую к запрошенной скорости, но не будет пытаться искусственно ограничивать или дублировать frame; вызовите SDL_GetCameraFormat(), чтобы узнать фактическую частоту frame открытого устройства, и проверьте свои timestamp, если это важно для вашего приложения!

  Обратите внимание, что камерой нельзя пользоваться, пока пользователь не одобрит ее использование! На некоторых платформах операционная система предложит пользователю разрешить доступ к камере, и на этом этапе он может выбрать «Да» или «Нет». Пока они этого не сделают, камерой невозможно будет пользоваться.

  Приложение должно либо дождаться события SDL_EVENT_CAMERA_DEVICE_APPROVED (или SDL_EVENT_CAMERA_DEVICE_DENIED), либо время от времени опрашивать SDL_GetCameraPermissionState(), пока оно не вернет ненулевое значение. На платформах, которые не требуют явного одобрения пользователя (и, возможно, в местах, где пользователь ранее разрешил доступ), событие утверждения может произойти немедленно, но оно может произойти через секунды, минуты или часы!

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetCameras
  са: SDL_GetCameraFormat

  </details>

  **Реализация C:** [SDL_camera.c:1202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=ru#line-1202)

  Источник: [SDL_camera.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=ru#line-307) · [Адаптер LMX: image.lm2:1590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1590) · [SDL_camera.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=ru#line-352) · [Адаптер LMX: image.lm2:1590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1590)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ba6d0446f4450605).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_OpenCamera](https://wiki.libsdl.org/SDL3/SDL_OpenCamera) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

[Все группы операторов](../operators.ru.md)
