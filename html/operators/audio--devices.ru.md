# Устройства и потоки

Устройства и потоки — библиотеки miniaudio и SDL 3.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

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

- `audio\SDL_AudioDevicePaused` — Проверить, приостановлено ли аудиоустройство.
- `audio\SDL_AudioStreamDevicePaused` — Проверить, приостановлено ли устройство, связанное с аудиопотоком.
- `audio\SDL_BindAudioStream` — Связать один аудиопоток с аудиоустройством.
- `audio\SDL_BindAudioStreams` — Связать несколько аудиопотоков с аудиоустройством.
- `audio\SDL_ClearAudioStream` — Удалить ожидающие обработки данные потока.
- `audio\SDL_CloseAudioDevice` — Закрыть ранее открытое аудиоустройство.
- `audio\SDL_CreateAudioStream` — Создать аудиопоток.
- `audio\SDL_DestroyAudioStream` — Освободить аудиопоток.
- `audio\SDL_FlushAudioStream` — Завершить подачу данных и немедленно преобразовать накопленные данные аудиопотока.
- `audio\SDL_GetAudioDeviceChannelMap` — Получить текущую карту каналов аудиоустройства.
- `audio\SDL_GetAudioDeviceFormat` — Получить текущий аудиоформат указанного устройства.
- `audio\SDL_GetAudioDeviceGain` — Получить усиление аудиоустройства.
- `audio\SDL_GetAudioDeviceName` — Получить читаемое имя указанного аудиоустройства.
- `audio\SDL_GetAudioStreamAvailable` — Получить число доступных байтов после преобразования и ресемплинга.
- `audio\SDL_GetAudioStreamData` — Получить преобразованные данные аудиопотока после ресемплинга.
- `audio\SDL_GetAudioStreamDevice` — Получить устройство, с которым сейчас связан аудиопоток.
- `audio\SDL_GetAudioStreamFormat` — Получить текущий формат аудиопотока.
- `audio\SDL_GetAudioStreamFrequencyRatio` — Получить отношение частот аудиопотока.
- `audio\SDL_GetAudioStreamGain` — Получить усиление аудиопотока.
- `audio\SDL_GetAudioStreamInputChannelMap` — Получить текущую карту входных каналов аудиопотока.
- `audio\SDL_GetAudioStreamOutputChannelMap` — Получить текущую карту выходных каналов аудиопотока.
- `audio\SDL_GetAudioStreamProperties` — Получить свойства аудиопотока.
- `audio\SDL_GetAudioStreamQueued` — Получить число байтов в очереди.
- `audio\SDL_LockAudioStream` — Заблокировать аудиопоток для последовательного доступа.
- `audio\SDL_OpenAudioDevice` — Открыть указанное аудиоустройство.
- `audio\SDL_OpenAudioDeviceStream` — Открыть аудиопоток с простой инициализацией для типичного случая.
- `audio\SDL_PauseAudioDevice` — Приостановить воспроизведение на указанном аудиоустройстве.
- `audio\SDL_PauseAudioStreamDevice` — Приостановить воспроизведение на устройстве, связанном с аудиопотоком.
- `audio\SDL_PutAudioStreamData` — Добавить данные в аудиопоток.
- `audio\SDL_PutAudioStreamDataNoCopy` — Добавить внешние данные в аудиопоток без копирования.
- `audio\SDL_PutAudioStreamPlanarData` — Добавить аудиоданные, разместив каждый канал в отдельном массиве.
- `audio\SDL_ResumeAudioDevice` — Возобновить воспроизведение на указанном аудиоустройстве.
- `audio\SDL_ResumeAudioStreamDevice` — Возобновить воспроизведение на устройстве, связанном с аудиопотоком.
- `audio\SDL_SetAudioDeviceGain` — Изменить усиление аудиоустройства.
- `audio\SDL_SetAudioStreamFormat` — Изменить входной и выходной форматы аудиопотока.
- `audio\SDL_SetAudioStreamFrequencyRatio` — Изменить отношение частот аудиопотока.
- `audio\SDL_SetAudioStreamGain` — Изменить усиление аудиопотока.
- `audio\SDL_SetAudioStreamGetCallback` — Задать callback при запросе данных из аудиопотока.
- `audio\SDL_SetAudioStreamInputChannelMap` — Задать текущую карту входных каналов аудиопотока.
- `audio\SDL_SetAudioStreamOutputChannelMap` — Задать текущую карту выходных каналов аудиопотока.
- `audio\SDL_SetAudioStreamPutCallback` — Задать callback при добавлении данных в аудиопоток.
- `audio\SDL_UnbindAudioStream` — Отвязать аудиопоток от устройства.
- `audio\SDL_UnbindAudioStreams` — Отвязать несколько аудиопотоков от их устройств.
- `audio\SDL_UnlockAudioStream` — Снять блокировку последовательного доступа к аудиопотоку.
- `audio\ma_device_config_init`
- `audio\ma_device_get_context`
- `audio\ma_device_get_info`
- `audio\ma_device_get_log`
- `audio\ma_device_get_master_volume`
- `audio\ma_device_get_master_volume_db`
- `audio\ma_device_get_name`
- `audio\ma_device_get_state`
- `audio\ma_device_handle_backend_data_callback`
- `audio\ma_device_id_equal`
- `audio\ma_device_init`
- `audio\ma_device_init_ex`
- `audio\ma_device_is_started`
- `audio\ma_device_job_thread_config_init`
- `audio\ma_device_job_thread_init`
- `audio\ma_device_job_thread_next`
- `audio\ma_device_job_thread_post`
- `audio\ma_device_job_thread_uninit`
- `audio\ma_device_post_init`
- `audio\ma_device_set_master_volume`
- `audio\ma_device_set_master_volume_db`
- `audio\ma_device_start`
- `audio\ma_device_stop`
- `audio\ma_device_uninit`


<a id="family-audio-context"></a>
### Контекст и выбор устройства

- `audio\SDL_GetAudioDriver` — Получить имя встроенного аудиодрайвера.
- `audio\SDL_GetAudioPlaybackDevices` — Получить список подключённых устройств воспроизведения звука.
- `audio\SDL_GetAudioRecordingDevices` — Получить список подключённых устройств записи звука.
- `audio\SDL_GetCurrentAudioDriver` — Получить имя текущего аудиодрайвера.
- `audio\SDL_GetNumAudioDrivers` — Получить число встроенных аудиодрайверов.
- `audio\SDL_IsAudioDevicePhysical` — Проверить, является ли аудиоустройство физическим.
- `audio\SDL_IsAudioDevicePlayback` — Проверить, предназначено ли аудиоустройство для воспроизведения.
- `audio\ma_context_config_init`
- `audio\ma_context_enumerate_devices`
- `audio\ma_context_get_device_info`
- `audio\ma_context_get_devices`
- `audio\ma_context_get_log`
- `audio\ma_context_init`
- `audio\ma_context_is_loopback_supported`
- `audio\ma_context_sizeof`
- `audio\ma_context_uninit`
- `audio\ma_get_backend_from_name`
- `audio\ma_get_backend_name`
- `audio\ma_get_enabled_backends`
- `audio\ma_is_backend_enabled`
- `audio\ma_is_loopback_supported`


[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
