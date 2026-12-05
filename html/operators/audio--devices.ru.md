# Устройства и потоки

Устройства и потоки — библиотеки miniaudio и SDL 3.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio`.

Устройство связывает PCM-поток с воспроизведением или записью. Выберите направление и формат, подготовьте конфигурацию, инициализируйте устройство и запустите его. После остановки освободите устройство и принадлежащие приложению контексты.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L48473) | Создание аудиоустройств и обработка PCM с явным владением. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L68605) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`audio\AudioDevicePaused`](../../docs/core_catalog/bindings/audio.lm2#L69715) — Проверить, приостановлено ли аудиоустройство.
- [`audio\AudioStreamDevicePaused`](../../docs/core_catalog/bindings/audio.lm2#L69716) — Проверить, приостановлено ли устройство, связанное с аудиопотоком.
- [`audio\BindAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L69717) — Связать один аудиопоток с аудиоустройством.
- [`audio\BindAudioStreams`](../../docs/core_catalog/bindings/audio.lm2#L69718) — Связать несколько аудиопотоков с аудиоустройством.
- [`audio\ClearAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L69719) — Удалить ожидающие обработки данные потока.
- [`audio\CloseAudioDevice`](../../docs/core_catalog/bindings/audio.lm2#L69720) — Закрыть ранее открытое аудиоустройство.
- [`audio\CreateAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L69722) — Создать аудиопоток.
- [`audio\DestroyAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L69723) — Освободить аудиопоток.
- [`audio\FlushAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L69724) — Завершить подачу данных и немедленно преобразовать накопленные данные аудиопотока.
- [`audio\GetAudioDeviceChannelMap`](../../docs/core_catalog/bindings/audio.lm2#L69725) — Получить текущую карту каналов аудиоустройства.
- [`audio\GetAudioDeviceFormat`](../../docs/core_catalog/bindings/audio.lm2#L69726) — Получить текущий аудиоформат указанного устройства.
- [`audio\GetAudioDeviceGain`](../../docs/core_catalog/bindings/audio.lm2#L69727) — Получить усиление аудиоустройства.
- [`audio\GetAudioDeviceName`](../../docs/core_catalog/bindings/audio.lm2#L69728) — Получить читаемое имя указанного аудиоустройства.
- [`audio\GetAudioStreamAvailable`](../../docs/core_catalog/bindings/audio.lm2#L69733) — Получить число доступных байтов после преобразования и ресемплинга.
- [`audio\GetAudioStreamData`](../../docs/core_catalog/bindings/audio.lm2#L69734) — Получить преобразованные данные аудиопотока после ресемплинга.
- [`audio\GetAudioStreamDevice`](../../docs/core_catalog/bindings/audio.lm2#L69735) — Получить устройство, с которым сейчас связан аудиопоток.
- [`audio\GetAudioStreamFormat`](../../docs/core_catalog/bindings/audio.lm2#L69736) — Получить текущий формат аудиопотока.
- [`audio\GetAudioStreamFrequencyRatio`](../../docs/core_catalog/bindings/audio.lm2#L69737) — Получить отношение частот аудиопотока.
- [`audio\GetAudioStreamGain`](../../docs/core_catalog/bindings/audio.lm2#L69738) — Получить усиление аудиопотока.
- [`audio\GetAudioStreamInputChannelMap`](../../docs/core_catalog/bindings/audio.lm2#L69739) — Получить текущую карту входных каналов аудиопотока.
- [`audio\GetAudioStreamOutputChannelMap`](../../docs/core_catalog/bindings/audio.lm2#L69740) — Получить текущую карту выходных каналов аудиопотока.
- [`audio\GetAudioStreamProperties`](../../docs/core_catalog/bindings/audio.lm2#L69741) — Получить свойства аудиопотока.
- [`audio\GetAudioStreamQueued`](../../docs/core_catalog/bindings/audio.lm2#L69742) — Получить число байтов в очереди.
- [`audio\LockAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L69750) — Заблокировать аудиопоток для последовательного доступа.
- [`audio\OpenAudioDevice`](../../docs/core_catalog/bindings/audio.lm2#L69752) — Открыть указанное аудиоустройство.
- [`audio\OpenAudioDeviceStream`](../../docs/core_catalog/bindings/audio.lm2#L69753) — Открыть аудиопоток с простой инициализацией для типичного случая.
- [`audio\PauseAudioDevice`](../../docs/core_catalog/bindings/audio.lm2#L69754) — Приостановить воспроизведение на указанном аудиоустройстве.
- [`audio\PauseAudioStreamDevice`](../../docs/core_catalog/bindings/audio.lm2#L69755) — Приостановить воспроизведение на устройстве, связанном с аудиопотоком.
- [`audio\PutAudioStreamData`](../../docs/core_catalog/bindings/audio.lm2#L69756) — Добавить данные в аудиопоток.
- [`audio\PutAudioStreamDataNoCopy`](../../docs/core_catalog/bindings/audio.lm2#L69757) — Добавить внешние данные в аудиопоток без копирования.
- [`audio\PutAudioStreamPlanarData`](../../docs/core_catalog/bindings/audio.lm2#L69758) — Добавить аудиоданные, разместив каждый канал в отдельном массиве.
- [`audio\ResumeAudioDevice`](../../docs/core_catalog/bindings/audio.lm2#L69759) — Возобновить воспроизведение на указанном аудиоустройстве.
- [`audio\ResumeAudioStreamDevice`](../../docs/core_catalog/bindings/audio.lm2#L69760) — Возобновить воспроизведение на устройстве, связанном с аудиопотоком.
- [`audio\SetAudioDeviceGain`](../../docs/core_catalog/bindings/audio.lm2#L69761) — Изменить усиление аудиоустройства.
- [`audio\SetAudioStreamFormat`](../../docs/core_catalog/bindings/audio.lm2#L69763) — Изменить входной и выходной форматы аудиопотока.
- [`audio\SetAudioStreamFrequencyRatio`](../../docs/core_catalog/bindings/audio.lm2#L69764) — Изменить отношение частот аудиопотока.
- [`audio\SetAudioStreamGain`](../../docs/core_catalog/bindings/audio.lm2#L69765) — Изменить усиление аудиопотока.
- [`audio\SetAudioStreamGetCallback`](../../docs/core_catalog/bindings/audio.lm2#L69766) — Задать callback при запросе данных из аудиопотока.
- [`audio\SetAudioStreamInputChannelMap`](../../docs/core_catalog/bindings/audio.lm2#L69767) — Задать текущую карту входных каналов аудиопотока.
- [`audio\SetAudioStreamOutputChannelMap`](../../docs/core_catalog/bindings/audio.lm2#L69768) — Задать текущую карту выходных каналов аудиопотока.
- [`audio\SetAudioStreamPutCallback`](../../docs/core_catalog/bindings/audio.lm2#L69769) — Задать callback при добавлении данных в аудиопоток.
- [`audio\UnbindAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L69770) — Отвязать аудиопоток от устройства.
- [`audio\UnbindAudioStreams`](../../docs/core_catalog/bindings/audio.lm2#L69771) — Отвязать несколько аудиопотоков от их устройств.
- [`audio\UnlockAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L69772) — Снять блокировку последовательного доступа к аудиопотоку.
- [`audio\ma_device_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70208)
- [`audio\ma_device_get_context`](../../docs/core_catalog/bindings/audio.lm2#L70209)
- [`audio\ma_device_get_info`](../../docs/core_catalog/bindings/audio.lm2#L70210)
- [`audio\ma_device_get_log`](../../docs/core_catalog/bindings/audio.lm2#L70211)
- [`audio\ma_device_get_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L70212)
- [`audio\ma_device_get_master_volume_db`](../../docs/core_catalog/bindings/audio.lm2#L70213)
- [`audio\ma_device_get_name`](../../docs/core_catalog/bindings/audio.lm2#L70214)
- [`audio\ma_device_get_state`](../../docs/core_catalog/bindings/audio.lm2#L70215)
- [`audio\ma_device_handle_backend_data_callback`](../../docs/core_catalog/bindings/audio.lm2#L70216)
- [`audio\ma_device_id_equal`](../../docs/core_catalog/bindings/audio.lm2#L70217)
- [`audio\ma_device_init`](../../docs/core_catalog/bindings/audio.lm2#L70218)
- [`audio\ma_device_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L70219)
- [`audio\ma_device_is_started`](../../docs/core_catalog/bindings/audio.lm2#L70220)
- [`audio\ma_device_job_thread_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70221)
- [`audio\ma_device_job_thread_init`](../../docs/core_catalog/bindings/audio.lm2#L70222)
- [`audio\ma_device_job_thread_next`](../../docs/core_catalog/bindings/audio.lm2#L70223)
- [`audio\ma_device_job_thread_post`](../../docs/core_catalog/bindings/audio.lm2#L70224)
- [`audio\ma_device_job_thread_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70225)
- [`audio\ma_device_post_init`](../../docs/core_catalog/bindings/audio.lm2#L70226)
- [`audio\ma_device_set_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L70227)
- [`audio\ma_device_set_master_volume_db`](../../docs/core_catalog/bindings/audio.lm2#L70228)
- [`audio\ma_device_start`](../../docs/core_catalog/bindings/audio.lm2#L70229)
- [`audio\ma_device_stop`](../../docs/core_catalog/bindings/audio.lm2#L70230)
- [`audio\ma_device_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70231)


<a id="family-audio-context"></a>
### Контекст и выбор устройства

| Аргументы | Назначение и использование |
| --- | --- |
| `pContext`, `pConfig`, `backends`, `backendCount` | Контекст miniaudio и его настройки; `backends` перечисляет `backendCount` допустимых backend в порядке выбора. |
| `devid`, `pDeviceID`, `deviceType`, `index` | Идентификатор, тип либо индекс запрашиваемого устройства. |
| `pDeviceInfo`, `ppPlaybackDeviceInfos`, `pPlaybackDeviceCount`, `ppCaptureDeviceInfos`, `pCaptureDeviceCount` | Результаты перечисления: сведения об устройствах воспроизведения/записи и размеры соответствующих массивов. |
| `callback`, `pUserData` | Callback перечисления устройств и пользовательские данные. |

- [`audio\GetAudioDriver`](../../docs/core_catalog/bindings/audio.lm2#L69729) — Получить имя встроенного аудиодрайвера.
- [`audio\GetAudioPlaybackDevices`](../../docs/core_catalog/bindings/audio.lm2#L69731) — Получить список подключённых устройств воспроизведения звука.
- [`audio\GetAudioRecordingDevices`](../../docs/core_catalog/bindings/audio.lm2#L69732) — Получить список подключённых устройств записи звука.
- [`audio\GetCurrentAudioDriver`](../../docs/core_catalog/bindings/audio.lm2#L69743) — Получить имя текущего аудиодрайвера.
- [`audio\GetNumAudioDrivers`](../../docs/core_catalog/bindings/audio.lm2#L69744) — Получить число встроенных аудиодрайверов.
- [`audio\IsAudioDevicePhysical`](../../docs/core_catalog/bindings/audio.lm2#L69746) — Проверить, является ли аудиоустройство физическим.
- [`audio\IsAudioDevicePlayback`](../../docs/core_catalog/bindings/audio.lm2#L69747) — Проверить, предназначено ли аудиоустройство для воспроизведения.
- [`audio\ma_context_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70091)
- [`audio\ma_context_enumerate_devices`](../../docs/core_catalog/bindings/audio.lm2#L70092)
- [`audio\ma_context_get_device_info`](../../docs/core_catalog/bindings/audio.lm2#L70093)
- [`audio\ma_context_get_devices`](../../docs/core_catalog/bindings/audio.lm2#L70094)
- [`audio\ma_context_get_log`](../../docs/core_catalog/bindings/audio.lm2#L70095)
- [`audio\ma_context_init`](../../docs/core_catalog/bindings/audio.lm2#L70096)
- [`audio\ma_context_is_loopback_supported`](../../docs/core_catalog/bindings/audio.lm2#L70097)
- [`audio\ma_context_sizeof`](../../docs/core_catalog/bindings/audio.lm2#L70098)
- [`audio\ma_context_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70099)
- [`audio\ma_get_backend_from_name`](../../docs/core_catalog/bindings/audio.lm2#L70313)
- [`audio\ma_get_backend_name`](../../docs/core_catalog/bindings/audio.lm2#L70314)
- [`audio\ma_get_enabled_backends`](../../docs/core_catalog/bindings/audio.lm2#L70317)
- [`audio\ma_is_backend_enabled`](../../docs/core_catalog/bindings/audio.lm2#L70360)
- [`audio\ma_is_loopback_supported`](../../docs/core_catalog/bindings/audio.lm2#L70361)


[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
