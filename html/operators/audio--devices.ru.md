# Устройства и потоки

Устройства и потоки — библиотеки miniaudio и SDL 3.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio`.

Устройство связывает PCM-поток с воспроизведением или записью. Выберите направление и формат, подготовьте конфигурацию, инициализируйте устройство и запустите его. После остановки освободите устройство и принадлежащие приложению контексты.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L43170) | Создание аудиоустройств и обработка PCM с явным владением. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L61224) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`audio\AudioDevicePaused`](../../docs/core_catalog/bindings/audio.lm2#L61513) — Проверить, приостановлено ли аудиоустройство.
- [`audio\AudioStreamDevicePaused`](../../docs/core_catalog/bindings/audio.lm2#L61613) — Проверить, приостановлено ли устройство, связанное с аудиопотоком.
- [`audio\BindAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L61289) — Связать один аудиопоток с аудиоустройством.
- [`audio\BindAudioStreams`](../../docs/core_catalog/bindings/audio.lm2#L61302) — Связать несколько аудиопотоков с аудиоустройством.
- [`audio\ClearAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L61618) — Удалить ожидающие обработки данные потока.
- [`audio\CloseAudioDevice`](../../docs/core_catalog/bindings/audio.lm2#L61518) — Закрыть ранее открытое аудиоустройство.
- [`audio\CreateAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L61603) — Создать аудиопоток.
- [`audio\DestroyAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L61623) — Освободить аудиопоток.
- [`audio\FlushAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L61628) — Завершить подачу данных и немедленно преобразовать накопленные данные аудиопотока.
- [`audio\GetAudioDeviceChannelMap`](../../docs/core_catalog/bindings/audio.lm2#L61267) — Получить текущую карту каналов аудиоустройства.
- [`audio\GetAudioDeviceFormat`](../../docs/core_catalog/bindings/audio.lm2#L61329) — Получить текущий аудиоформат указанного устройства.
- [`audio\GetAudioDeviceGain`](../../docs/core_catalog/bindings/audio.lm2#L61523) — Получить усиление аудиоустройства.
- [`audio\GetAudioDeviceName`](../../docs/core_catalog/bindings/audio.lm2#L61528) — Получить читаемое имя указанного аудиоустройства.
- [`audio\GetAudioStreamAvailable`](../../docs/core_catalog/bindings/audio.lm2#L61633) — Получить число доступных байтов после преобразования и ресемплинга.
- [`audio\GetAudioStreamData`](../../docs/core_catalog/bindings/audio.lm2#L61410) — Получить преобразованные данные аудиопотока после ресемплинга.
- [`audio\GetAudioStreamDevice`](../../docs/core_catalog/bindings/audio.lm2#L61638) — Получить устройство, с которым сейчас связан аудиопоток.
- [`audio\GetAudioStreamFormat`](../../docs/core_catalog/bindings/audio.lm2#L61711) — Получить текущий формат аудиопотока.
- [`audio\GetAudioStreamFrequencyRatio`](../../docs/core_catalog/bindings/audio.lm2#L61643) — Получить отношение частот аудиопотока.
- [`audio\GetAudioStreamGain`](../../docs/core_catalog/bindings/audio.lm2#L61648) — Получить усиление аудиопотока.
- [`audio\GetAudioStreamInputChannelMap`](../../docs/core_catalog/bindings/audio.lm2#L61694) — Получить текущую карту входных каналов аудиопотока.
- [`audio\GetAudioStreamOutputChannelMap`](../../docs/core_catalog/bindings/audio.lm2#L61699) — Получить текущую карту выходных каналов аудиопотока.
- [`audio\GetAudioStreamProperties`](../../docs/core_catalog/bindings/audio.lm2#L61653) — Получить свойства аудиопотока.
- [`audio\GetAudioStreamQueued`](../../docs/core_catalog/bindings/audio.lm2#L61658) — Получить число байтов в очереди.
- [`audio\LockAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L61663) — Заблокировать аудиопоток для последовательного доступа.
- [`audio\OpenAudioDevice`](../../docs/core_catalog/bindings/audio.lm2#L61278) — Открыть указанное аудиоустройство.
- [`audio\OpenAudioDeviceStream`](../../docs/core_catalog/bindings/audio.lm2#L61316) — Открыть аудиопоток с простой инициализацией для типичного случая.
- [`audio\PauseAudioDevice`](../../docs/core_catalog/bindings/audio.lm2#L61543) — Приостановить воспроизведение на указанном аудиоустройстве.
- [`audio\PauseAudioStreamDevice`](../../docs/core_catalog/bindings/audio.lm2#L61668) — Приостановить воспроизведение на устройстве, связанном с аудиопотоком.
- [`audio\PutAudioStreamData`](../../docs/core_catalog/bindings/audio.lm2#L61415) — Добавить данные в аудиопоток.
- [`audio\PutAudioStreamDataNoCopy`](../../docs/core_catalog/bindings/audio.lm2#L61477) — Добавить внешние данные в аудиопоток без копирования.
- [`audio\PutAudioStreamPlanarData`](../../docs/core_catalog/bindings/audio.lm2#L61446) — Добавить аудиоданные, разместив каждый канал в отдельном массиве.
- [`audio\ResumeAudioDevice`](../../docs/core_catalog/bindings/audio.lm2#L61548) — Возобновить воспроизведение на указанном аудиоустройстве.
- [`audio\ResumeAudioStreamDevice`](../../docs/core_catalog/bindings/audio.lm2#L61673) — Возобновить воспроизведение на устройстве, связанном с аудиопотоком.
- [`audio\SetAudioDeviceGain`](../../docs/core_catalog/bindings/audio.lm2#L61242) — Изменить усиление аудиоустройства.
- [`audio\SetAudioStreamFormat`](../../docs/core_catalog/bindings/audio.lm2#L61716) — Изменить входной и выходной форматы аудиопотока.
- [`audio\SetAudioStreamFrequencyRatio`](../../docs/core_catalog/bindings/audio.lm2#L61367) — Изменить отношение частот аудиопотока.
- [`audio\SetAudioStreamGain`](../../docs/core_catalog/bindings/audio.lm2#L61356) — Изменить усиление аудиопотока.
- [`audio\SetAudioStreamGetCallback`](../../docs/core_catalog/bindings/audio.lm2#L61392) — Задать callback при запросе данных из аудиопотока.
- [`audio\SetAudioStreamInputChannelMap`](../../docs/core_catalog/bindings/audio.lm2#L61427) — Задать текущую карту входных каналов аудиопотока.
- [`audio\SetAudioStreamOutputChannelMap`](../../docs/core_catalog/bindings/audio.lm2#L61432) — Задать текущую карту выходных каналов аудиопотока.
- [`audio\SetAudioStreamPutCallback`](../../docs/core_catalog/bindings/audio.lm2#L61397) — Задать callback при добавлении данных в аудиопоток.
- [`audio\UnbindAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L61678) — Отвязать аудиопоток от устройства.
- [`audio\UnbindAudioStreams`](../../docs/core_catalog/bindings/audio.lm2#L61379) — Отвязать несколько аудиопотоков от их устройств.
- [`audio\UnlockAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L61683) — Снять блокировку последовательного доступа к аудиопотоку.
- [`audio\ma_device_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47495)
- [`audio\ma_device_get_context`](../../docs/core_catalog/bindings/audio.lm2#L49285)
- [`audio\ma_device_get_info`](../../docs/core_catalog/bindings/audio.lm2#L45969)
- [`audio\ma_device_get_log`](../../docs/core_catalog/bindings/audio.lm2#L49290)
- [`audio\ma_device_get_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L49337)
- [`audio\ma_device_get_master_volume_db`](../../docs/core_catalog/bindings/audio.lm2#L49326)
- [`audio\ma_device_get_name`](../../docs/core_catalog/bindings/audio.lm2#L45569)
- [`audio\ma_device_get_state`](../../docs/core_catalog/bindings/audio.lm2#L49295)
- [`audio\ma_device_handle_backend_data_callback`](../../docs/core_catalog/bindings/audio.lm2#L46227)
- [`audio\ma_device_id_equal`](../../docs/core_catalog/bindings/audio.lm2#L47659)
- [`audio\ma_device_init`](../../docs/core_catalog/bindings/audio.lm2#L48765)
- [`audio\ma_device_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L43268)
- [`audio\ma_device_is_started`](../../docs/core_catalog/bindings/audio.lm2#L49300)
- [`audio\ma_device_job_thread_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47325)
- [`audio\ma_device_job_thread_init`](../../docs/core_catalog/bindings/audio.lm2#L48040)
- [`audio\ma_device_job_thread_next`](../../docs/core_catalog/bindings/audio.lm2#L49924)
- [`audio\ma_device_job_thread_post`](../../docs/core_catalog/bindings/audio.lm2#L49929)
- [`audio\ma_device_job_thread_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49913)
- [`audio\ma_device_post_init`](../../docs/core_catalog/bindings/audio.lm2#L45465)
- [`audio\ma_device_set_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L43871)
- [`audio\ma_device_set_master_volume_db`](../../docs/core_catalog/bindings/audio.lm2#L43860)
- [`audio\ma_device_start`](../../docs/core_catalog/bindings/audio.lm2#L49305)
- [`audio\ma_device_stop`](../../docs/core_catalog/bindings/audio.lm2#L49310)
- [`audio\ma_device_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49315)


<a id="family-audio-context"></a>
### Контекст и выбор устройства

| Аргументы | Назначение и использование |
| --- | --- |
| `pContext`, `pConfig`, `backends`, `backendCount` | Контекст miniaudio и его настройки; `backends` перечисляет `backendCount` допустимых backend в порядке выбора. |
| `devid`, `pDeviceID`, `deviceType`, `index` | Идентификатор, тип либо индекс запрашиваемого устройства. |
| `pDeviceInfo`, `ppPlaybackDeviceInfos`, `pPlaybackDeviceCount`, `ppCaptureDeviceInfos`, `pCaptureDeviceCount` | Результаты перечисления: сведения об устройствах воспроизведения/записи и размеры соответствующих массивов. |
| `callback`, `pUserData` | Callback перечисления устройств и пользовательские данные. |

- [`audio\GetAudioDriver`](../../docs/core_catalog/bindings/audio.lm2#L61230) — Получить имя встроенного аудиодрайвера.
- [`audio\GetAudioPlaybackDevices`](../../docs/core_catalog/bindings/audio.lm2#L61574) — Получить список подключённых устройств воспроизведения звука.
- [`audio\GetAudioRecordingDevices`](../../docs/core_catalog/bindings/audio.lm2#L61579) — Получить список подключённых устройств записи звука.
- [`audio\GetCurrentAudioDriver`](../../docs/core_catalog/bindings/audio.lm2#L61502) — Получить имя текущего аудиодрайвера.
- [`audio\GetNumAudioDrivers`](../../docs/core_catalog/bindings/audio.lm2#L61725) — Получить число встроенных аудиодрайверов.
- [`audio\IsAudioDevicePhysical`](../../docs/core_catalog/bindings/audio.lm2#L61533) — Проверить, является ли аудиоустройство физическим.
- [`audio\IsAudioDevicePlayback`](../../docs/core_catalog/bindings/audio.lm2#L61538) — Проверить, предназначено ли аудиоустройство для воспроизведения.
- [`audio\ma_context_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47300)
- [`audio\ma_context_enumerate_devices`](../../docs/core_catalog/bindings/audio.lm2#L44588)
- [`audio\ma_context_get_device_info`](../../docs/core_catalog/bindings/audio.lm2#L45439)
- [`audio\ma_context_get_devices`](../../docs/core_catalog/bindings/audio.lm2#L48779)
- [`audio\ma_context_get_log`](../../docs/core_catalog/bindings/audio.lm2#L48743)
- [`audio\ma_context_init`](../../docs/core_catalog/bindings/audio.lm2#L43253)
- [`audio\ma_context_is_loopback_supported`](../../docs/core_catalog/bindings/audio.lm2#L48748)
- [`audio\ma_context_sizeof`](../../docs/core_catalog/bindings/audio.lm2#L47305)
- [`audio\ma_context_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48753)
- [`audio\ma_get_backend_from_name`](../../docs/core_catalog/bindings/audio.lm2#L47885)
- [`audio\ma_get_backend_name`](../../docs/core_catalog/bindings/audio.lm2#L47376)
- [`audio\ma_get_enabled_backends`](../../docs/core_catalog/bindings/audio.lm2#L47163)
- [`audio\ma_is_backend_enabled`](../../docs/core_catalog/bindings/audio.lm2#L47381)
- [`audio\ma_is_loopback_supported`](../../docs/core_catalog/bindings/audio.lm2#L47386)


[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
