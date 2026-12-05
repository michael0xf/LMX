# Устройства и потоки

Устройства и потоки — библиотеки miniaudio и SDL 3.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio`.

Устройство связывает PCM-поток с воспроизведением или записью. Выберите направление и формат, подготовьте конфигурацию, инициализируйте устройство и запустите его. После остановки освободите устройство и принадлежащие приложению контексты.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_miniaudio.lm3) | Создание аудиоустройств и обработка PCM с явным владением. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-devices"></a>
## Устройства и потоки


<a id="family-audio-device"></a>
### Устройство

| Аргументы | Назначение и использование |
| --- | --- |
| `pDevice`, `devid` | Состояние устройства miniaudio либо идентификатор устройства SDL. |
| `stream`, `streams`, `num_streams` | Аудиопоток SDL или массив из `num_streams` потоков для привязки к устройству. |
| `spec`, `src_spec`, `dst_spec`, `pConfig` | Формат, число каналов, частота и настройки устройства/сторон потока. |
| `buf`, `len` | Буфер аудиоданных и его размер в байтах для SDL-потока. |
| `callback`, `userdata` | Callback обработки потока и передаваемые ему пользовательские данные. |
| `chmap`, `count`, `gain` | `chmap` задаёт соответствие каналов, `count` — число записей карты; `gain` — линейное усиление потока. |

- [`audio\SDL_AudioDevicePaused`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43611) — Проверить, приостановлено ли аудиоустройство.
- [`audio\SDL_AudioStreamDevicePaused`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43623) — Проверить, приостановлено ли устройство, связанное с аудиопотоком.
- [`audio\SDL_BindAudioStream`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43678) — Связать один аудиопоток с аудиоустройством.
- [`audio\SDL_BindAudioStreams`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43691) — Связать несколько аудиопотоков с аудиоустройством.
- [`audio\SDL_ClearAudioStream`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44087) — Удалить ожидающие обработки данные потока.
- [`audio\SDL_CloseAudioDevice`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44189) — Закрыть ранее открытое аудиоустройство.
- [`audio\SDL_CreateAudioStream`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44545) — Создать аудиопоток.
- [`audio\SDL_DestroyAudioStream`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45234) — Освободить аудиопоток.
- [`audio\SDL_FlushAudioStream`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45878) — Завершить подачу данных и немедленно преобразовать накопленные данные аудиопотока.
- [`audio\SDL_GetAudioDeviceChannelMap`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46450) — Получить текущую карту каналов аудиоустройства.
- [`audio\SDL_GetAudioDeviceFormat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46463) — Получить текущий аудиоформат указанного устройства.
- [`audio\SDL_GetAudioDeviceGain`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46477) — Получить усиление аудиоустройства.
- [`audio\SDL_GetAudioDeviceName`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46489) — Получить читаемое имя указанного аудиоустройства.
- [`audio\SDL_GetAudioStreamAvailable`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46549) — Получить число доступных байтов после преобразования и ресемплинга.
- [`audio\SDL_GetAudioStreamData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46561) — Получить преобразованные данные аудиопотока после ресемплинга.
- [`audio\SDL_GetAudioStreamDevice`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46575) — Получить устройство, с которым сейчас связан аудиопоток.
- [`audio\SDL_GetAudioStreamFormat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46587) — Получить текущий формат аудиопотока.
- [`audio\SDL_GetAudioStreamFrequencyRatio`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46601) — Получить отношение частот аудиопотока.
- [`audio\SDL_GetAudioStreamGain`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46613) — Получить усиление аудиопотока.
- [`audio\SDL_GetAudioStreamInputChannelMap`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46625) — Получить текущую карту входных каналов аудиопотока.
- [`audio\SDL_GetAudioStreamOutputChannelMap`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46638) — Получить текущую карту выходных каналов аудиопотока.
- [`audio\SDL_GetAudioStreamProperties`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46651) — Получить свойства аудиопотока.
- [`audio\SDL_GetAudioStreamQueued`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46663) — Получить число байтов в очереди.
- [`audio\SDL_LockAudioStream`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51631) — Заблокировать аудиопоток для последовательного доступа.
- [`audio\SDL_OpenAudioDevice`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52051) — Открыть указанное аудиоустройство.
- [`audio\SDL_OpenAudioDeviceStream`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52064) — Открыть аудиопоток с простой инициализацией для типичного случая.
- [`audio\SDL_PauseAudioDevice`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52251) — Приостановить воспроизведение на указанном аудиоустройстве.
- [`audio\SDL_PauseAudioStreamDevice`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52263) — Приостановить воспроизведение на устройстве, связанном с аудиопотоком.
- [`audio\SDL_PutAudioStreamData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52470) — Добавить данные в аудиопоток.
- [`audio\SDL_PutAudioStreamDataNoCopy`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52484) — Добавить внешние данные в аудиопоток без копирования.
- [`audio\SDL_PutAudioStreamPlanarData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52500) — Добавить аудиоданные, разместив каждый канал в отдельном массиве.
- [`audio\SDL_ResumeAudioDevice`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53625) — Возобновить воспроизведение на указанном аудиоустройстве.
- [`audio\SDL_ResumeAudioStreamDevice`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53637) — Возобновить воспроизведение на устройстве, связанном с аудиопотоком.
- [`audio\SDL_SetAudioDeviceGain`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54048) — Изменить усиление аудиоустройства.
- [`audio\SDL_SetAudioStreamFormat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54075) — Изменить входной и выходной форматы аудиопотока.
- [`audio\SDL_SetAudioStreamFrequencyRatio`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54089) — Изменить отношение частот аудиопотока.
- [`audio\SDL_SetAudioStreamGain`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54102) — Изменить усиление аудиопотока.
- [`audio\SDL_SetAudioStreamGetCallback`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54115) — Задать callback при запросе данных из аудиопотока.
- [`audio\SDL_SetAudioStreamInputChannelMap`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54129) — Задать текущую карту входных каналов аудиопотока.
- [`audio\SDL_SetAudioStreamOutputChannelMap`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54143) — Задать текущую карту выходных каналов аудиопотока.
- [`audio\SDL_SetAudioStreamPutCallback`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54157) — Задать callback при добавлении данных в аудиопоток.
- [`audio\SDL_UnbindAudioStream`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56383) — Отвязать аудиопоток от устройства.
- [`audio\SDL_UnbindAudioStreams`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56395) — Отвязать несколько аудиопотоков от их устройств.
- [`audio\SDL_UnlockAudioStream`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56420) — Снять блокировку последовательного доступа к аудиопотоку.
- [`audio\ma_device_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11546)
- [`audio\ma_device_get_context`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11558)
- [`audio\ma_device_get_info`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11570)
- [`audio\ma_device_get_log`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11584)
- [`audio\ma_device_get_master_volume`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11596)
- [`audio\ma_device_get_master_volume_db`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11609)
- [`audio\ma_device_get_name`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11622)
- [`audio\ma_device_get_state`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11638)
- [`audio\ma_device_handle_backend_data_callback`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11650)
- [`audio\ma_device_id_equal`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11665)
- [`audio\ma_device_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11678)
- [`audio\ma_device_init_ex`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11692)
- [`audio\ma_device_is_started`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11708)
- [`audio\ma_device_job_thread_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11720)
- [`audio\ma_device_job_thread_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11731)
- [`audio\ma_device_job_thread_next`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11745)
- [`audio\ma_device_job_thread_post`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11758)
- [`audio\ma_device_job_thread_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11771)
- [`audio\ma_device_post_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11784)
- [`audio\ma_device_set_master_volume`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11799)
- [`audio\ma_device_set_master_volume_db`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11812)
- [`audio\ma_device_start`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11825)
- [`audio\ma_device_stop`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11837)
- [`audio\ma_device_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11849)


<a id="family-audio-context"></a>
### Контекст и выбор устройства

| Аргументы | Назначение и использование |
| --- | --- |
| `pContext`, `pConfig`, `backends`, `backendCount` | Контекст miniaudio и его настройки; `backends` перечисляет `backendCount` допустимых backend в порядке выбора. |
| `devid`, `pDeviceID`, `deviceType`, `index` | Идентификатор, тип либо индекс запрашиваемого устройства. |
| `pDeviceInfo`, `ppPlaybackDeviceInfos`, `pPlaybackDeviceCount`, `ppCaptureDeviceInfos`, `pCaptureDeviceCount` | Результаты перечисления: сведения об устройствах воспроизведения/записи и размеры соответствующих массивов. |
| `callback`, `pUserData` | Callback перечисления устройств и пользовательские данные. |

- [`audio\SDL_GetAudioDriver`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46501) — Получить имя встроенного аудиодрайвера.
- [`audio\SDL_GetAudioPlaybackDevices`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46525) — Получить список подключённых устройств воспроизведения звука.
- [`audio\SDL_GetAudioRecordingDevices`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46537) — Получить список подключённых устройств записи звука.
- [`audio\SDL_GetCurrentAudioDriver`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46863) — Получить имя текущего аудиодрайвера.
- [`audio\SDL_GetNumAudioDrivers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41701) — Получить число встроенных аудиодрайверов.
- [`audio\SDL_IsAudioDevicePhysical`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51297) — Проверить, является ли аудиоустройство физическим.
- [`audio\SDL_IsAudioDevicePlayback`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51309) — Проверить, предназначено ли аудиоустройство для воспроизведения.
- [`audio\ma_context_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9916)
- [`audio\ma_context_enumerate_devices`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9927)
- [`audio\ma_context_get_device_info`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9941)
- [`audio\ma_context_get_devices`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9956)
- [`audio\ma_context_get_log`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9972)
- [`audio\ma_context_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9984)
- [`audio\ma_context_is_loopback_supported`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9999)
- [`audio\ma_context_sizeof`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10011)
- [`audio\ma_context_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10022)
- [`audio\ma_get_backend_from_name`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12945)
- [`audio\ma_get_backend_name`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12958)
- [`audio\ma_get_enabled_backends`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12995)
- [`audio\ma_is_backend_enabled`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13590)
- [`audio\ma_is_loopback_supported`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13602)


[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
