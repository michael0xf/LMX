# Устройства и потоки

Устройства и потоки — библиотеки miniaudio и SDL 3.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Группа: `audio`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_miniaudio.lm3) | [Каталог](../../docs/core_catalog/catalog/media_miniaudio.lmx) |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |

<a id="purpose-devices"></a>
## Устройства и потоки

- [`audio\SDL_AudioDevicePaused`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4681) — Проверить, приостановлено ли аудиоустройство.
- [`audio\SDL_AudioStreamDevicePaused`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4687) — Проверить, приостановлено ли устройство, связанное с аудиопотоком.
- [`audio\SDL_BindAudioStream`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4697) — Связать один аудиопоток с аудиоустройством.
- [`audio\SDL_BindAudioStreams`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4698) — Связать несколько аудиопотоков с аудиоустройством.
- [`audio\SDL_ClearAudioStream`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4739) — Удалить ожидающие обработки данные потока.
- [`audio\SDL_CloseAudioDevice`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4749) — Закрыть ранее открытое аудиоустройство.
- [`audio\SDL_CreateAudioStream`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4783) — Создать аудиопоток.
- [`audio\SDL_DestroyAudioStream`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4858) — Освободить аудиопоток.
- [`audio\SDL_FlushAudioStream`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4928) — Завершить подачу данных и немедленно преобразовать накопленные данные аудиопотока.
- [`audio\SDL_GetAudioDeviceChannelMap`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5035) — Получить текущую карту каналов аудиоустройства.
- [`audio\SDL_GetAudioDeviceFormat`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5036) — Получить текущий аудиоформат указанного устройства.
- [`audio\SDL_GetAudioDeviceGain`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5037) — Получить усиление аудиоустройства.
- [`audio\SDL_GetAudioDeviceName`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5038) — Получить читаемое имя указанного аудиоустройства.
- [`audio\SDL_GetAudioDriver`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5039) — Получить имя встроенного аудиодрайвера.
- [`audio\SDL_GetAudioPlaybackDevices`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5041) — Получить список подключённых устройств воспроизведения звука.
- [`audio\SDL_GetAudioRecordingDevices`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5042) — Получить список подключённых устройств записи звука.
- [`audio\SDL_GetAudioStreamAvailable`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5043) — Получить число доступных байтов после преобразования и ресемплинга.
- [`audio\SDL_GetAudioStreamData`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5044) — Получить преобразованные данные аудиопотока после ресемплинга.
- [`audio\SDL_GetAudioStreamDevice`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5045) — Получить устройство, с которым сейчас связан аудиопоток.
- [`audio\SDL_GetAudioStreamFormat`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5046) — Получить текущий формат аудиопотока.
- [`audio\SDL_GetAudioStreamFrequencyRatio`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5047) — Получить отношение частот аудиопотока.
- [`audio\SDL_GetAudioStreamGain`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5048) — Получить усиление аудиопотока.
- [`audio\SDL_GetAudioStreamInputChannelMap`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5049) — Получить текущую карту входных каналов аудиопотока.
- [`audio\SDL_GetAudioStreamOutputChannelMap`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5050) — Получить текущую карту выходных каналов аудиопотока.
- [`audio\SDL_GetAudioStreamProperties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5051) — Получить свойства аудиопотока.
- [`audio\SDL_GetAudioStreamQueued`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5052) — Получить число байтов в очереди.
- [`audio\SDL_GetCurrentAudioDriver`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5073) — Получить имя текущего аудиодрайвера.
- [`audio\SDL_GetNumAudioDrivers`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5233) — Получить число встроенных аудиодрайверов.
- [`audio\SDL_IsAudioDevicePhysical`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5500) — Проверить, является ли аудиоустройство физическим.
- [`audio\SDL_IsAudioDevicePlayback`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5501) — Проверить, предназначено ли аудиоустройство для воспроизведения.
- [`audio\SDL_LockAudioStream`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5575) — Заблокировать аудиопоток для последовательного доступа.
- [`audio\SDL_OpenAudioDevice`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5645) — Открыть указанное аудиоустройство.
- [`audio\SDL_OpenAudioDeviceStream`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5646) — Открыть аудиопоток с простой инициализацией для типичного случая.
- [`audio\SDL_PauseAudioDevice`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5669) — Приостановить воспроизведение на указанном аудиоустройстве.
- [`audio\SDL_PauseAudioStreamDevice`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5670) — Приостановить воспроизведение на устройстве, связанном с аудиопотоком.
- [`audio\SDL_PutAudioStreamData`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5688) — Добавить данные в аудиопоток.
- [`audio\SDL_PutAudioStreamDataNoCopy`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5689) — Добавить внешние данные в аудиопоток без копирования.
- [`audio\SDL_PutAudioStreamPlanarData`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5690) — Добавить аудиоданные, разместив каждый канал в отдельном массиве.
- [`audio\SDL_ResumeAudioDevice`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5833) — Возобновить воспроизведение на указанном аудиоустройстве.
- [`audio\SDL_ResumeAudioStreamDevice`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5834) — Возобновить воспроизведение на устройстве, связанном с аудиопотоком.
- [`audio\SDL_SetAudioDeviceGain`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5887) — Изменить усиление аудиоустройства.
- [`audio\SDL_SetAudioStreamFormat`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5889) — Изменить входной и выходной форматы аудиопотока.
- [`audio\SDL_SetAudioStreamFrequencyRatio`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5890) — Изменить отношение частот аудиопотока.
- [`audio\SDL_SetAudioStreamGain`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5891) — Изменить усиление аудиопотока.
- [`audio\SDL_SetAudioStreamGetCallback`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5892) — Задать callback при запросе данных из аудиопотока.
- [`audio\SDL_SetAudioStreamInputChannelMap`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5893) — Задать текущую карту входных каналов аудиопотока.
- [`audio\SDL_SetAudioStreamOutputChannelMap`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5894) — Задать текущую карту выходных каналов аудиопотока.
- [`audio\SDL_SetAudioStreamPutCallback`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5895) — Задать callback при добавлении данных в аудиопоток.
- [`audio\SDL_UnbindAudioStream`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6093) — Отвязать аудиопоток от устройства.
- [`audio\SDL_UnbindAudioStreams`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6094) — Отвязать несколько аудиопотоков от их устройств.
- [`audio\SDL_UnlockAudioStream`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6098) — Снять блокировку последовательного доступа к аудиопотоку.
- [`audio\ma_context_config_init`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1363)
- [`audio\ma_context_enumerate_devices`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1367)
- [`audio\ma_context_get_device_info`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1394)
- [`audio\ma_context_get_devices`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1419)
- [`audio\ma_context_get_log`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1422)
- [`audio\ma_context_init`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1425)
- [`audio\ma_context_is_loopback_supported`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1446)
- [`audio\ma_context_sizeof`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1453)
- [`audio\ma_context_uninit`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1455)
- [`audio\ma_decoding_backend_config_init`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1643)
- [`audio\ma_device_config_init`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1742)
- [`audio\ma_device_get_context`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1754)
- [`audio\ma_device_get_info`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1755)
- [`audio\ma_device_get_log`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1757)
- [`audio\ma_device_get_master_volume`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1758)
- [`audio\ma_device_get_master_volume_db`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1759)
- [`audio\ma_device_get_name`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1760)
- [`audio\ma_device_get_state`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1761)
- [`audio\ma_device_handle_backend_data_callback`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1763)
- [`audio\ma_device_id_equal`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1764)
- [`audio\ma_device_init`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1766)
- [`audio\ma_device_init_ex`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1783)
- [`audio\ma_device_is_started`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1790)
- [`audio\ma_device_job_thread_config_init`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1792)
- [`audio\ma_device_job_thread_init`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1794)
- [`audio\ma_device_job_thread_next`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1795)
- [`audio\ma_device_job_thread_post`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1796)
- [`audio\ma_device_job_thread_uninit`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1797)
- [`audio\ma_device_post_init`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1804)
- [`audio\ma_device_set_master_volume`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1821)
- [`audio\ma_device_set_master_volume_db`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1822)
- [`audio\ma_device_start`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1827)
- [`audio\ma_device_stop`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1843)
- [`audio\ma_device_uninit`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1862)
- [`audio\ma_get_backend_from_name`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2713)
- [`audio\ma_get_backend_name`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2714)
- [`audio\ma_get_enabled_backends`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2725)
- [`audio\ma_is_backend_enabled`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2796)
- [`audio\ma_is_loopback_supported`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2807)

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
