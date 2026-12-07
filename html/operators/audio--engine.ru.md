# Звуковой движок и граф обработки

Звуковой движок и граф обработки — библиотеки cute_sound и miniaudio.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio`.

Звуковой движок объединяет источники, граф обработки и выход. Узлы соединяются выходными и входными шинами; чтение выходного узла протягивает обработку через граф. Параметры движка и узлов задаются при подготовке их конфигураций.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_sound | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L735) | Загрузка звуковых источников, воспроизведение и микширование через объекты движка. |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L37149) | Создание аудиоустройств и обработка PCM с явным владением. |

<a id="purpose-engine"></a>
## Звуковой движок и граф обработки


<a id="family-audio-engine"></a>
### Движок

| Аргументы | Назначение и использование |
| --- | --- |
| `pEngine`, `pEngineNode` | Состояние движка и узла, принадлежащего его графу обработки. |
| `dt`, `globalTime` | `cs_update` получает прошедшее время `dt` в секундах. `globalTime` задаётся в PCM-кадрах либо миллисекундах согласно имени метода. |
| `pFilePath`, `pGroup`, `pNode`, `nodeInputBusIndex` | Звуковой файл, группа или узел назначения; `nodeInputBusIndex` выбирает входную шину. |
| `pFramesOut` | Входные и выходные PCM-данные; буферы готовят под формат, число каналов и запрошенное число кадров или отсчётов. |
| `frameCount`, `pFramesRead` | Число PCM-кадров: один кадр содержит по отсчёту каждого канала. `pFramesRead` получает фактически прочитанное число кадров. |
| `gainDB`, `volume` | Усиление в dB либо линейная громкость. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio\cs_update`](../../docs/core_catalog/bindings/audio.lm2#L856)

  Вызовите эту function один раз за игровой такт.

  **Форма вызова [`cs_update`](../../docs/core_catalog/bindings/audio.lm2#L856):**

  ```lm2
  audio\cute_sound\cs_update(input_dt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_sound.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L207) · [cute_sound.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L210)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_55d0ac352aafe132).

- [`audio\ma_engine_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47212)

  **Форма вызова [`ma_engine_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47212):**

  ```lm2
  audio\miniaudio\ma_engine_config_init()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [miniaudio.h:11330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11330)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9787b3d79c4b5692).

- [`audio\ma_engine_get_channels`](../../docs/core_catalog/bindings/audio.lm2#L37338)

  **Форма вызова [`ma_engine_get_channels`](../../docs/core_catalog/bindings/audio.lm2#L37338):**

  ```lm2
  audio\miniaudio\ma_engine_get_channels(input_pEngine)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11376)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_02d3cceefb2e8775).

- [`audio\ma_engine_get_device`](../../docs/core_catalog/bindings/audio.lm2#L47574)

  **Форма вызова [`ma_engine_get_device`](../../docs/core_catalog/bindings/audio.lm2#L47574):**

  ```lm2
  audio\miniaudio\ma_engine_get_device(input_pEngine)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11367)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ac907b91c7a09a25).

- [`audio\ma_engine_get_endpoint`](../../docs/core_catalog/bindings/audio.lm2#L47592)

  **Форма вызова [`ma_engine_get_endpoint`](../../docs/core_catalog/bindings/audio.lm2#L47592):**

  ```lm2
  audio\miniaudio\ma_engine_get_endpoint(input_pEngine)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11369)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_3a2be6c3c8104f13).

- [`audio\ma_engine_get_gain_db`](../../docs/core_catalog/bindings/audio.lm2#L47560)

  **Форма вызова [`ma_engine_get_gain_db`](../../docs/core_catalog/bindings/audio.lm2#L47560):**

  ```lm2
  audio\miniaudio\ma_engine_get_gain_db(input_pEngine)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11384)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2da181cf1ed8689e).

- [`audio\ma_engine_get_log`](../../docs/core_catalog/bindings/audio.lm2#L47583)

  **Форма вызова [`ma_engine_get_log`](../../docs/core_catalog/bindings/audio.lm2#L47583):**

  ```lm2
  audio\miniaudio\ma_engine_get_log(input_pEngine)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11368)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7f2df14b5825c11f).

- [`audio\ma_engine_get_node_graph`](../../docs/core_catalog/bindings/audio.lm2#L47601)

  **Форма вызова [`ma_engine_get_node_graph`](../../docs/core_catalog/bindings/audio.lm2#L47601):**

  ```lm2
  audio\miniaudio\ma_engine_get_node_graph(input_pEngine)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11363)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a807224648320ead).

- [`audio\ma_engine_get_resource_manager`](../../docs/core_catalog/bindings/audio.lm2#L47610)

  **Форма вызова [`ma_engine_get_resource_manager`](../../docs/core_catalog/bindings/audio.lm2#L47610):**

  ```lm2
  audio\miniaudio\ma_engine_get_resource_manager(input_pEngine)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11365)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2a11342ccf67b69c).

- [`audio\ma_engine_get_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L37348)

  **Форма вызова [`ma_engine_get_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L37348):**

  ```lm2
  audio\miniaudio\ma_engine_get_sample_rate(input_pEngine)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11377)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a75e67638e298ec9).

- [`audio\ma_engine_get_time`](../../docs/core_catalog/bindings/audio.lm2#L37358)

  Устарело. Используйте ma_engine_get_time_in_pcm_frames(). Будет удалено в версии 0.12.

  **Форма вызова [`ma_engine_get_time`](../../docs/core_catalog/bindings/audio.lm2#L37358):**

  ```lm2
  audio\miniaudio\ma_engine_get_time(input_pEngine)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11374) · [miniaudio.h:11374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11374)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_cf9f0245cbacb3c3).

- [`audio\ma_engine_get_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L37363)

  **Форма вызова [`ma_engine_get_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L37363):**

  ```lm2
  audio\miniaudio\ma_engine_get_time_in_milliseconds(input_pEngine)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11371)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_204cd355d69bd3bc).

- [`audio\ma_engine_get_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L37368)

  **Форма вызова [`ma_engine_get_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L37368):**

  ```lm2
  audio\miniaudio\ma_engine_get_time_in_pcm_frames(input_pEngine)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11370)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b7944904f0eb46f0).

- [`audio\ma_engine_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L47565)

  **Форма вызова [`ma_engine_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L47565):**

  ```lm2
  audio\miniaudio\ma_engine_get_volume(input_pEngine)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11382)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5bf06335f5fd0c4f).

- [`audio\ma_engine_init`](../../docs/core_catalog/bindings/audio.lm2#L39164)

  **Фрагмент исходного примера:**

  ```c
  if (argc < 2) {
      printf("No input file.");
      return -1;
  }

  result = ma_engine_init(NULL, &engine);
  if (result != MA_SUCCESS) {
      printf("Failed to initialize audio engine.");
      return -1;
  }

  ma_engine_play_sound(&engine, argv[1], NULL);

  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Unlicense OR MIT-0. Пример не запускался (NOT_RUN). Условия запуска: Аудиофайл пользователя и аудиоустройство воспроизведения. Запуск интерактивный; аудиоустройства при отборе примеров не открывались.

  **Форма вызова [`ma_engine_init`](../../docs/core_catalog/bindings/audio.lm2#L39164):**

  ```lm2
  audio\miniaudio\ma_engine_init(input_pConfig input_pEngine)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11360) · [engine_hello_world.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/engine_hello_world.c#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6de7f70cafaee2e5).

- [`audio\ma_engine_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43062)

  **Форма вызова [`ma_engine_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43062):**

  ```lm2
  audio\miniaudio\ma_engine_node_config_init(input_pEngine input_type input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11177)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_01ec5d9cc6a46e8a).

- [`audio\ma_engine_node_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L39176)

  **Форма вызова [`ma_engine_node_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L39176):**

  ```lm2
  audio\miniaudio\ma_engine_node_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11216)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9a7e602ceb4592d9).

- [`audio\ma_engine_node_init`](../../docs/core_catalog/bindings/audio.lm2#L39204)

  **Форма вызова [`ma_engine_node_init`](../../docs/core_catalog/bindings/audio.lm2#L39204):**

  ```lm2
  audio\miniaudio\ma_engine_node_init(input_pConfig input_pAllocationCallbacks input_pEngineNode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11218)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_25de12b35e642c68).

- [`audio\ma_engine_node_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L39190)

  **Форма вызова [`ma_engine_node_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L39190):**

  ```lm2
  audio\miniaudio\ma_engine_node_init_preallocated(input_pConfig input_pHeap input_pEngineNode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11217)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a0b07604bf4ec396).

- [`audio\ma_engine_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43210)

  **Форма вызова [`ma_engine_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43210):**

  ```lm2
  audio\miniaudio\ma_engine_node_uninit(input_pEngineNode input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11219)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_42ef92a0676187fa).

- [`audio\ma_engine_play_sound`](../../docs/core_catalog/bindings/audio.lm2#L42982)

  Выстрели и забудь.

  **Фрагмент исходного примера:**

  ```c
  if (result != MA_SUCCESS) {
      printf("Failed to initialize audio engine.");
      return -1;
  }

  ma_engine_play_sound(&engine, argv[1], NULL);

  printf("Press Enter to quit...");
  getchar();

  ma_engine_uninit(&engine);

  return 0;
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Unlicense OR MIT-0. Пример не запускался (NOT_RUN). Условия запуска: Аудиофайл пользователя и аудиоустройство воспроизведения. Запуск интерактивный; аудиоустройства при отборе примеров не открывались.

  **Форма вызова [`ma_engine_play_sound`](../../docs/core_catalog/bindings/audio.lm2#L42982):**

  ```lm2
  audio\miniaudio\ma_engine_play_sound(input_pEngine input_pFilePath input_pGroup)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11403) · [miniaudio.h:11403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11403)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_919a857add33e6e8).

- [`audio\ma_engine_play_sound_ex`](../../docs/core_catalog/bindings/audio.lm2#L42967)

  **Форма вызова [`ma_engine_play_sound_ex`](../../docs/core_catalog/bindings/audio.lm2#L42967):**

  ```lm2
  audio\miniaudio\ma_engine_play_sound_ex(input_pEngine input_pFilePath input_pNode input_nodeInputBusIndex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11402)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9d3beee4737b0b77).

- [`audio\ma_engine_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43226)

  **Форма вызова [`ma_engine_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43226):**

  ```lm2
  audio\miniaudio\ma_engine_read_pcm_frames(input_pEngine input_pFramesOut input_frameCount input_pFramesRead)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11362)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_53cdbb444a50cefb).

- [`audio\ma_engine_set_gain_db`](../../docs/core_catalog/bindings/audio.lm2#L43188)

  **Форма вызова [`ma_engine_set_gain_db`](../../docs/core_catalog/bindings/audio.lm2#L43188):**

  ```lm2
  audio\miniaudio\ma_engine_set_gain_db(input_pEngine input_gainDB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11383)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_eae2c05d26e79ff2).

- [`audio\ma_engine_set_time`](../../docs/core_catalog/bindings/audio.lm2#L43164)

  Устарело. Используйте ma_engine_set_time_in_pcm_frames(). Будет удалено в версии 0.12.

  **Форма вызова [`ma_engine_set_time`](../../docs/core_catalog/bindings/audio.lm2#L43164):**

  ```lm2
  audio\miniaudio\ma_engine_set_time(input_pEngine input_globalTime)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11375) · [miniaudio.h:11375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11375)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a03bdb621a14d71d).

- [`audio\ma_engine_set_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L43170)

  **Форма вызова [`ma_engine_set_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L43170):**

  ```lm2
  audio\miniaudio\ma_engine_set_time_in_milliseconds(input_pEngine input_globalTime)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11373)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7ba0d6dfa296d605).

- [`audio\ma_engine_set_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43176)

  **Форма вызова [`ma_engine_set_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43176):**

  ```lm2
  audio\miniaudio\ma_engine_set_time_in_pcm_frames(input_pEngine input_globalTime)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11372)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_edc30f7f5cf26c80).

- [`audio\ma_engine_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L43199)

  **Форма вызова [`ma_engine_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L43199):**

  ```lm2
  audio\miniaudio\ma_engine_set_volume(input_pEngine input_volume)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11381)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_fb54a38901680d58).

- [`audio\ma_engine_start`](../../docs/core_catalog/bindings/audio.lm2#L47526)

  **Форма вызова [`ma_engine_start`](../../docs/core_catalog/bindings/audio.lm2#L47526):**

  ```lm2
  audio\miniaudio\ma_engine_start(input_pEngine)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11379)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_c5a06c30e9fa237b).

- [`audio\ma_engine_stop`](../../docs/core_catalog/bindings/audio.lm2#L47531)

  **Форма вызова [`ma_engine_stop`](../../docs/core_catalog/bindings/audio.lm2#L47531):**

  ```lm2
  audio\miniaudio\ma_engine_stop(input_pEngine)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11380)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b553552c33f56b5c).

- [`audio\ma_engine_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47618)

  **Фрагмент исходного примера:**

  ```c
      ma_engine_play_sound(&engine, argv[1], NULL);

      printf("Press Enter to quit...");
      getchar();

      ma_engine_uninit(&engine);

      return 0;
  }
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Unlicense OR MIT-0. Пример не запускался (NOT_RUN). Условия запуска: Аудиофайл пользователя и аудиоустройство воспроизведения. Запуск интерактивный; аудиоустройства при отборе примеров не открывались.

  **Форма вызова [`ma_engine_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47618):**

  ```lm2
  audio\miniaudio\ma_engine_uninit(input_pEngine)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11361) · [engine_hello_world.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/engine_hello_world.c#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_46422ae207f8687c).

<a id="family-audio-gain"></a>
### Громкость и панорама

| Аргументы | Назначение и использование |
| --- | --- |
| `pGainer`, `pFader` | Состояние усилителя или плавного изменения громкости. |
| `pFramesIn`, `pFramesOut` | Входные и выходные PCM-данные; буферы готовят под формат, число каналов и запрошенное число кадров или отсчётов. |
| `format`, `channels`, `sampleRate` | Формат одного отсчёта, число каналов и частота дискретизации в Hz; варианты In/Out задают стороны преобразования. |
| `frameCount`, `lengthInFrames`, `startOffsetInFrames`, `smoothTimeInFrames` | Размер блока, длительность перехода, начальное смещение и время сглаживания в PCM-кадрах. |
| `volumeBeg`, `volumeEnd`, `pVolume` | Начальная/конечная линейная громкость; `pVolume` получает текущее общее усиление `gainer`. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio\ma_fader_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40768)

  **Форма вызова [`ma_fader_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40768):**

  ```lm2
  audio\miniaudio\ma_fader_config_init(input_format input_channels input_sampleRate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5118)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ee12363e797ff2ad).

- [`audio\ma_fader_get_current_volume`](../../docs/core_catalog/bindings/audio.lm2#L37378)

  **Форма вызова [`ma_fader_get_current_volume`](../../docs/core_catalog/bindings/audio.lm2#L37378):**

  ```lm2
  audio\miniaudio\ma_fader_get_current_volume(input_pFader)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5134)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_1430f79dda70e46b).

- [`audio\ma_fader_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L39231)

  **Форма вызова [`ma_fader_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L39231):**

  ```lm2
  audio\miniaudio\ma_fader_get_data_format(input_pFader input_pFormat input_pChannels input_pSampleRate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5131)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2e85c27985fc128f).

- [`audio\ma_fader_init`](../../docs/core_catalog/bindings/audio.lm2#L39216)

  **Форма вызова [`ma_fader_init`](../../docs/core_catalog/bindings/audio.lm2#L39216):**

  ```lm2
  audio\miniaudio\ma_fader_init(input_pConfig input_pFader)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5129)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_0db1b849762f55ba).

- [`audio\ma_fader_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43292)

  **Форма вызова [`ma_fader_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43292):**

  ```lm2
  audio\miniaudio\ma_fader_process_pcm_frames(input_pFader input_pFramesOut input_pFramesIn input_frameCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5130)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8f06fdf10677f8c3).

- [`audio\ma_fader_set_fade`](../../docs/core_catalog/bindings/audio.lm2#L43259)

  **Форма вызова [`ma_fader_set_fade`](../../docs/core_catalog/bindings/audio.lm2#L43259):**

  ```lm2
  audio\miniaudio\ma_fader_set_fade(input_pFader input_volumeBeg input_volumeEnd input_lengthInFrames)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5132)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9ae25c16ecda077e).

- [`audio\ma_fader_set_fade_ex`](../../docs/core_catalog/bindings/audio.lm2#L43276)

  **Форма вызова [`ma_fader_set_fade_ex`](../../docs/core_catalog/bindings/audio.lm2#L43276):**

  ```lm2
  audio\miniaudio\ma_fader_set_fade_ex(input_pFader input_volumeBeg input_volumeEnd input_lengthInFrames input_startOffsetInFrames)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5133)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_c8da51edf1ebc658).

- [`audio\ma_gainer_config_init`](../../docs/core_catalog/bindings/audio.lm2#L38322)

  **Форма вызова [`ma_gainer_config_init`](../../docs/core_catalog/bindings/audio.lm2#L38322):**

  ```lm2
  audio\miniaudio\ma_gainer_config_init(input_channels input_smoothTimeInFrames)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5047)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b934b723ad87ad0f).

- [`audio\ma_gainer_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L39283)

  **Форма вызова [`ma_gainer_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L39283):**

  ```lm2
  audio\miniaudio\ma_gainer_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5063](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5063)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_25c954cad7f5b8d5).

- [`audio\ma_gainer_get_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L39243)

  **Форма вызова [`ma_gainer_get_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L39243):**

  ```lm2
  audio\miniaudio\ma_gainer_get_master_volume(input_pGainer input_pVolume)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5071](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5071)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f839fa768b175c7b).

- [`audio\ma_gainer_init`](../../docs/core_catalog/bindings/audio.lm2#L39257)

  **Форма вызова [`ma_gainer_init`](../../docs/core_catalog/bindings/audio.lm2#L39257):**

  ```lm2
  audio\miniaudio\ma_gainer_init(input_pConfig input_pAllocationCallbacks input_pGainer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5065)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6d8af87c04dd646c).

- [`audio\ma_gainer_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L39271)

  **Форма вызова [`ma_gainer_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L39271):**

  ```lm2
  audio\miniaudio\ma_gainer_init_preallocated(input_pConfig input_pHeap input_pGainer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5064](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5064)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_502518392d0cab90).

- [`audio\ma_gainer_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43342)

  **Форма вызова [`ma_gainer_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43342):**

  ```lm2
  audio\miniaudio\ma_gainer_process_pcm_frames(input_pGainer input_pFramesOut input_pFramesIn input_frameCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5067)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ed8b6fd03a292b12).

- [`audio\ma_gainer_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L43315)

  **Форма вызова [`ma_gainer_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L43315):**

  ```lm2
  audio\miniaudio\ma_gainer_set_gain(input_pGainer input_newGain)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5068)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_0aa2dac42d18a64c).

- [`audio\ma_gainer_set_gains`](../../docs/core_catalog/bindings/audio.lm2#L43354)

  **Форма вызова [`ma_gainer_set_gains`](../../docs/core_catalog/bindings/audio.lm2#L43354):**

  ```lm2
  audio\miniaudio\ma_gainer_set_gains(input_pGainer input_pNewGains)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5069)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e0699f91bf7b94a6).

- [`audio\ma_gainer_set_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L43326)

  **Форма вызова [`ma_gainer_set_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L43326):**

  ```lm2
  audio\miniaudio\ma_gainer_set_master_volume(input_pGainer input_volume)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5070)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b24202a671bd12f3).

- [`audio\ma_gainer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43303)

  **Форма вызова [`ma_gainer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43303):**

  ```lm2
  audio\miniaudio\ma_gainer_uninit(input_pGainer input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5066)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_eba3c3c23be9a703).

<a id="family-audio-graph"></a>
### Граф и узлы обработки

| Аргументы | Назначение и использование |
| --- | --- |
| `pNode`, `pOtherNode`, `pNodeGraph`, `pSplitterNode` | Узел, подключаемый к нему узел и граф, которому они принадлежат; splitter разветвляет сигнал. |
| `outputBusIndex`, `inputBusIndex`, `otherNodeInputBusIndex` | Индексы выходной и входной шин соединения. |
| `globalTime`, `globalTimeBeg`, `globalTimeEnd`, `state` | Момент или интервал в PCM-кадрах и состояние узла на этой временной шкале. |
| `pFramesOut`, `frameCount`, `pFramesRead` | Выходной буфер, запрошенное число PCM-кадров и фактически полученное число. |
| `volume` | Линейная громкость выходной шины. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio\ma_node_attach_output_bus`](../../docs/core_catalog/bindings/audio.lm2#L44008)

  **Фрагмент исходного примера:**

  ```c
          printf("ERROR: Failed to initialize low pass filter node.");
          return -1;
      }

      /* Connect the output bus of the low pass filter node to the input bus of the endpoint. */
      ma_node_attach_output_bus(&g_lpfNode, 0, ma_node_graph_get_endpoint(&g_nodeGraph), 0);

      /* Set the volume of the low pass filter to make it more of less impactful. */
      ma_node_set_output_bus_volume(&g_lpfNode, 0, LPF_BIAS);
  }


  /* Echo / Delay. */
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Unlicense OR MIT-0. Пример не запускался (NOT_RUN). Условия запуска: Системное аудиоустройство; аргументы указаны в программе. Запуск интерактивный; аудиоустройства при отборе примеров не открывались.

  **Форма вызова [`ma_node_attach_output_bus`](../../docs/core_catalog/bindings/audio.lm2#L44008):**

  ```lm2
  audio\miniaudio\ma_node_attach_output_bus(input_pNode input_outputBusIndex input_pOtherNode input_otherNodeInputBusIndex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10818) · [node_graph.c:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/node_graph.c#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_c95c0a2f9db14e1b).

- [`audio\ma_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47220)

  **Форма вызова [`ma_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47220):**

  ```lm2
  audio\miniaudio\ma_node_config_init()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [miniaudio.h:10735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10735)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6f357d5926ab338c).

- [`audio\ma_node_detach_all_output_buses`](../../docs/core_catalog/bindings/audio.lm2#L47787)

  **Форма вызова [`ma_node_detach_all_output_buses`](../../docs/core_catalog/bindings/audio.lm2#L47787):**

  ```lm2
  audio\miniaudio\ma_node_detach_all_output_buses(input_pNode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10820](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10820)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_3ac06cd618d0b33f).

- [`audio\ma_node_detach_output_bus`](../../docs/core_catalog/bindings/audio.lm2#L43978)

  **Форма вызова [`ma_node_detach_output_bus`](../../docs/core_catalog/bindings/audio.lm2#L43978):**

  ```lm2
  audio\miniaudio\ma_node_detach_output_bus(input_pNode input_outputBusIndex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10819)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a71dedfe18716cef).

- [`audio\ma_node_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L44189)

  **Форма вызова [`ma_node_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L44189):**

  ```lm2
  audio\miniaudio\ma_node_get_heap_size(input_pNodeGraph input_pConfig input_pHeapSizeInBytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10809](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10809)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e2babac4e240f685).

- [`audio\ma_node_get_input_bus_count`](../../docs/core_catalog/bindings/audio.lm2#L37492)

  **Форма вызова [`ma_node_get_input_bus_count`](../../docs/core_catalog/bindings/audio.lm2#L37492):**

  ```lm2
  audio\miniaudio\ma_node_get_input_bus_count(input_pNode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10814)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_3f436d8149f193f4).

- [`audio\ma_node_get_input_channels`](../../docs/core_catalog/bindings/audio.lm2#L39878)

  **Форма вызова [`ma_node_get_input_channels`](../../docs/core_catalog/bindings/audio.lm2#L39878):**

  ```lm2
  audio\miniaudio\ma_node_get_input_channels(input_pNode input_inputBusIndex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10816](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10816)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d8745a146d393f0c).

- [`audio\ma_node_get_node_graph`](../../docs/core_catalog/bindings/audio.lm2#L37515)

  **Форма вызова [`ma_node_get_node_graph`](../../docs/core_catalog/bindings/audio.lm2#L37515):**

  ```lm2
  audio\miniaudio\ma_node_get_node_graph(input_pNode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10813)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5d8d03719b7f8016).

- [`audio\ma_node_get_output_bus_count`](../../docs/core_catalog/bindings/audio.lm2#L37497)

  **Форма вызова [`ma_node_get_output_bus_count`](../../docs/core_catalog/bindings/audio.lm2#L37497):**

  ```lm2
  audio\miniaudio\ma_node_get_output_bus_count(input_pNode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10815)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_363b70dc619c1132).

- [`audio\ma_node_get_output_bus_volume`](../../docs/core_catalog/bindings/audio.lm2#L39900)

  **Форма вызова [`ma_node_get_output_bus_volume`](../../docs/core_catalog/bindings/audio.lm2#L39900):**

  ```lm2
  audio\miniaudio\ma_node_get_output_bus_volume(input_pNode input_outputBusIndex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10822)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2bd8a2fffe8c7354).

- [`audio\ma_node_get_output_channels`](../../docs/core_catalog/bindings/audio.lm2#L39889)

  **Форма вызова [`ma_node_get_output_channels`](../../docs/core_catalog/bindings/audio.lm2#L39889):**

  ```lm2
  audio\miniaudio\ma_node_get_output_channels(input_pNode input_outputBusIndex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10817)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5b4b55a02ef04297).

- [`audio\ma_node_get_state`](../../docs/core_catalog/bindings/audio.lm2#L37483)

  **Форма вызова [`ma_node_get_state`](../../docs/core_catalog/bindings/audio.lm2#L37483):**

  ```lm2
  audio\miniaudio\ma_node_get_state(input_pNode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10824](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10824)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5b2078ee6e18c986).

- [`audio\ma_node_get_state_by_time`](../../docs/core_catalog/bindings/audio.lm2#L39912)

  **Форма вызова [`ma_node_get_state_by_time`](../../docs/core_catalog/bindings/audio.lm2#L39912):**

  ```lm2
  audio\miniaudio\ma_node_get_state_by_time(input_pNode input_globalTime)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10827)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_0a76bc1ba227b892).

- [`audio\ma_node_get_state_by_time_range`](../../docs/core_catalog/bindings/audio.lm2#L39926)

  **Форма вызова [`ma_node_get_state_by_time_range`](../../docs/core_catalog/bindings/audio.lm2#L39926):**

  ```lm2
  audio\miniaudio\ma_node_get_state_by_time_range(input_pNode input_globalTimeBeg input_globalTimeEnd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10828)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e9151160fe5b64ce).

- [`audio\ma_node_get_state_time`](../../docs/core_catalog/bindings/audio.lm2#L39866)

  **Форма вызова [`ma_node_get_state_time`](../../docs/core_catalog/bindings/audio.lm2#L39866):**

  ```lm2
  audio\miniaudio\ma_node_get_state_time(input_pNode input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10826](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10826)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_866a76334ad74f61).

- [`audio\ma_node_get_time`](../../docs/core_catalog/bindings/audio.lm2#L37506)

  **Форма вызова [`ma_node_get_time`](../../docs/core_catalog/bindings/audio.lm2#L37506):**

  ```lm2
  audio\miniaudio\ma_node_get_time(input_pNode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10829)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_fb7090328d100f10).

- [`audio\ma_node_graph_config_init`](../../docs/core_catalog/bindings/audio.lm2#L38331)

  **Фрагмент исходного примера:**

  ```c
  int iarg;
  ma_result result;

  /* We'll set up our nodes starting from the end and working our way back to the start. We'll need to set up the graph first. */
  {
      ma_node_graph_config nodeGraphConfig = ma_node_graph_config_init(CHANNELS);

      result = ma_node_graph_init(&nodeGraphConfig, NULL, &g_nodeGraph);
      if (result != MA_SUCCESS) {
          printf("ERROR: Failed to initialize node graph.");
          return -1;
      }
  }
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Unlicense OR MIT-0. Пример не запускался (NOT_RUN). Условия запуска: Системное аудиоустройство; аргументы указаны в программе. Запуск интерактивный; аудиоустройства при отборе примеров не открывались.

  **Форма вызова [`ma_node_graph_config_init`](../../docs/core_catalog/bindings/audio.lm2#L38331):**

  ```lm2
  audio\miniaudio\ma_node_graph_config_init(input_channels)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10840) · [node_graph.c:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/node_graph.c#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f408c22376022b49).

- [`audio\ma_node_graph_get_channels`](../../docs/core_catalog/bindings/audio.lm2#L37525)

  **Форма вызова [`ma_node_graph_get_channels`](../../docs/core_catalog/bindings/audio.lm2#L37525):**

  ```lm2
  audio\miniaudio\ma_node_graph_get_channels(input_pNodeGraph)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10863](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10863)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6270d641d818aa29).

- [`audio\ma_node_graph_get_endpoint`](../../docs/core_catalog/bindings/audio.lm2#L47797)

  **Фрагмент исходного примера:**

  ```c
          printf("ERROR: Failed to initialize low pass filter node.");
          return -1;
      }

      /* Connect the output bus of the low pass filter node to the input bus of the endpoint. */
      ma_node_attach_output_bus(&g_lpfNode, 0, ma_node_graph_get_endpoint(&g_nodeGraph), 0);

      /* Set the volume of the low pass filter to make it more of less impactful. */
      ma_node_set_output_bus_volume(&g_lpfNode, 0, LPF_BIAS);
  }


  /* Echo / Delay. */
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Unlicense OR MIT-0. Пример не запускался (NOT_RUN). Условия запуска: Системное аудиоустройство; аргументы указаны в программе. Запуск интерактивный; аудиоустройства при отборе примеров не открывались.

  **Форма вызова [`ma_node_graph_get_endpoint`](../../docs/core_catalog/bindings/audio.lm2#L47797):**

  ```lm2
  audio\miniaudio\ma_node_graph_get_endpoint(input_pNodeGraph)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10861](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10861) · [node_graph.c:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/node_graph.c#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_4cd34eb24a669938).

- [`audio\ma_node_graph_get_processing_size_in_frames`](../../docs/core_catalog/bindings/audio.lm2#L37530)

  **Форма вызова [`ma_node_graph_get_processing_size_in_frames`](../../docs/core_catalog/bindings/audio.lm2#L37530):**

  ```lm2
  audio\miniaudio\ma_node_graph_get_processing_size_in_frames(input_pNodeGraph)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10866](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10866)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8fd851221de879b4).

- [`audio\ma_node_graph_get_time`](../../docs/core_catalog/bindings/audio.lm2#L37539)

  **Форма вызова [`ma_node_graph_get_time`](../../docs/core_catalog/bindings/audio.lm2#L37539):**

  ```lm2
  audio\miniaudio\ma_node_graph_get_time(input_pNodeGraph)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10864](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10864)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f1417526079c1862).

- [`audio\ma_node_graph_init`](../../docs/core_catalog/bindings/audio.lm2#L39940)

  **Фрагмент исходного примера:**

  ```c

  /* We'll set up our nodes starting from the end and working our way back to the start. We'll need to set up the graph first. */
  {
      ma_node_graph_config nodeGraphConfig = ma_node_graph_config_init(CHANNELS);

      result = ma_node_graph_init(&nodeGraphConfig, NULL, &g_nodeGraph);
      if (result != MA_SUCCESS) {
          printf("ERROR: Failed to initialize node graph.");
          return -1;
      }
  }


  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Unlicense OR MIT-0. Пример не запускался (NOT_RUN). Условия запуска: Системное аудиоустройство; аргументы указаны в программе. Запуск интерактивный; аудиоустройства при отборе примеров не открывались.

  **Форма вызова [`ma_node_graph_init`](../../docs/core_catalog/bindings/audio.lm2#L39940):**

  ```lm2
  audio\miniaudio\ma_node_graph_init(input_pConfig input_pAllocationCallbacks input_pNodeGraph)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10859) · [node_graph.c:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/node_graph.c#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b36aeb7c90e2f926).

- [`audio\ma_node_graph_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44281)

  **Фрагмент исходного примера:**

  ```c
  {
      /*
      Hearing the output of the node graph is as easy as reading straight into the output buffer. You just need to
      make sure you use a consistent data format or else you'll need to do your own conversion.
      */
      ma_node_graph_read_pcm_frames(&g_nodeGraph, pOutput, frameCount, NULL);

      (void)pInput;   /* Unused. */
      (void)pDevice;  /* Unused. */
  }

  int main(int argc, char** argv)
  {
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Unlicense OR MIT-0. Пример не запускался (NOT_RUN). Условия запуска: Системное аудиоустройство; аргументы указаны в программе. Запуск интерактивный; аудиоустройства при отборе примеров не открывались.

  **Форма вызова [`ma_node_graph_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44281):**

  ```lm2
  audio\miniaudio\ma_node_graph_read_pcm_frames(input_pNodeGraph input_pFramesOut input_frameCount input_pFramesRead)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10862) · [node_graph.c:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/node_graph.c#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_1f80946359537442).

- [`audio\ma_node_graph_set_time`](../../docs/core_catalog/bindings/audio.lm2#L44265)

  **Форма вызова [`ma_node_graph_set_time`](../../docs/core_catalog/bindings/audio.lm2#L44265):**

  ```lm2
  audio\miniaudio\ma_node_graph_set_time(input_pNodeGraph input_globalTime)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10865](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10865)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d9e990423c61539a).

- [`audio\ma_node_graph_uninit`](../../docs/core_catalog/bindings/audio.lm2#L44031)

  **Фрагмент исходного примера:**

  ```c

          /* Low Pass Filter */
          ma_lpf_node_uninit(&g_lpfNode, NULL);

          /* Node Graph */
          ma_node_graph_uninit(&g_nodeGraph, NULL);
      }

      return 0;
  }
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Unlicense OR MIT-0. Пример не запускался (NOT_RUN). Условия запуска: Системное аудиоустройство; аргументы указаны в программе. Запуск интерактивный; аудиоустройства при отборе примеров не открывались.

  **Форма вызова [`ma_node_graph_uninit`](../../docs/core_catalog/bindings/audio.lm2#L44031):**

  ```lm2
  audio\miniaudio\ma_node_graph_uninit(input_pNodeGraph input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10860) · [node_graph.c:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/node_graph.c#L244)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_3273860907c25166).

- [`audio\ma_node_init`](../../docs/core_catalog/bindings/audio.lm2#L44205)

  **Форма вызова [`ma_node_init`](../../docs/core_catalog/bindings/audio.lm2#L44205):**

  ```lm2
  audio\miniaudio\ma_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pNode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10811)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2a95ad48febfccea).

- [`audio\ma_node_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L44175)

  **Форма вызова [`ma_node_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L44175):**

  ```lm2
  audio\miniaudio\ma_node_init_preallocated(input_pNodeGraph input_pConfig input_pHeap input_pNode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10810](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10810)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6817930cdbac5535).

- [`audio\ma_node_set_output_bus_volume`](../../docs/core_catalog/bindings/audio.lm2#L43992)

  **Фрагмент исходного примера:**

  ```c

      /* Connect the output bus of the low pass filter node to the input bus of the endpoint. */
      ma_node_attach_output_bus(&g_lpfNode, 0, ma_node_graph_get_endpoint(&g_nodeGraph), 0);

      /* Set the volume of the low pass filter to make it more of less impactful. */
      ma_node_set_output_bus_volume(&g_lpfNode, 0, LPF_BIAS);
  }


  /* Echo / Delay. */
  {
      ma_delay_node_config delayNodeConfig = ma_delay_node_config_init(CHANNELS, SAMPLE_RATE, (ma_uint32)(SAMPLE_RATE * DELAY_IN_SECONDS), DECAY);

  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Unlicense OR MIT-0. Пример не запускался (NOT_RUN). Условия запуска: Системное аудиоустройство; аргументы указаны в программе. Запуск интерактивный; аудиоустройства при отборе примеров не открывались.

  **Форма вызова [`ma_node_set_output_bus_volume`](../../docs/core_catalog/bindings/audio.lm2#L43992):**

  ```lm2
  audio\miniaudio\ma_node_set_output_bus_volume(input_pNode input_outputBusIndex input_volume)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10821](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10821) · [node_graph.c:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/node_graph.c#L124)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2179fd0711d30020).

- [`audio\ma_node_set_state`](../../docs/core_catalog/bindings/audio.lm2#L43952)

  **Форма вызова [`ma_node_set_state`](../../docs/core_catalog/bindings/audio.lm2#L43952):**

  ```lm2
  audio\miniaudio\ma_node_set_state(input_pNode input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10823](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10823)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_67f9d7db42facdaf).

- [`audio\ma_node_set_state_time`](../../docs/core_catalog/bindings/audio.lm2#L43966)

  **Форма вызова [`ma_node_set_state_time`](../../docs/core_catalog/bindings/audio.lm2#L43966):**

  ```lm2
  audio\miniaudio\ma_node_set_state_time(input_pNode input_state input_globalTime)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10825)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_24e7152a21f387b9).

- [`audio\ma_node_set_time`](../../docs/core_catalog/bindings/audio.lm2#L44020)

  **Форма вызова [`ma_node_set_time`](../../docs/core_catalog/bindings/audio.lm2#L44020):**

  ```lm2
  audio\miniaudio\ma_node_set_time(input_pNode input_localTime)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10830](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10830)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_14b48ac2e6e1ecbb).

- [`audio\ma_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43940)

  **Форма вызова [`ma_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43940):**

  ```lm2
  audio\miniaudio\ma_node_uninit(input_pNode input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10812](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10812)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_312025ca1d768c34).

- [`audio\ma_splitter_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L38340)

  **Фрагмент исходного примера:**

  ```c
  }


  /* Splitter. */
  {
      ma_splitter_node_config splitterNodeConfig = ma_splitter_node_config_init(CHANNELS);

      result = ma_splitter_node_init(&g_nodeGraph, &splitterNodeConfig, NULL, &g_splitterNode);
      if (result != MA_SUCCESS) {
          printf("ERROR: Failed to initialize splitter node.");
          return -1;
      }

  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Unlicense OR MIT-0. Пример не запускался (NOT_RUN). Условия запуска: Системное аудиоустройство; аргументы указаны в программе. Запуск интерактивный; аудиоустройства при отборе примеров не открывались.

  **Форма вызова [`ma_splitter_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L38340):**

  ```lm2
  audio\miniaudio\ma_splitter_node_config_init(input_channels)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10900) · [node_graph.c:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/node_graph.c#L148)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_40a46d3c5f3b79c0).

- [`audio\ma_splitter_node_init`](../../docs/core_catalog/bindings/audio.lm2#L44253)

  **Фрагмент исходного примера:**

  ```c

  /* Splitter. */
  {
      ma_splitter_node_config splitterNodeConfig = ma_splitter_node_config_init(CHANNELS);

      result = ma_splitter_node_init(&g_nodeGraph, &splitterNodeConfig, NULL, &g_splitterNode);
      if (result != MA_SUCCESS) {
          printf("ERROR: Failed to initialize splitter node.");
          return -1;
      }

      /* Connect output bus 0 to the input bus of the low pass filter node, and output bus 1 to the input bus of the delay node. */
      ma_node_attach_output_bus(&g_splitterNode, 0, &g_lpfNode,   0);
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Unlicense OR MIT-0. Пример не запускался (NOT_RUN). Условия запуска: Системное аудиоустройство; аргументы указаны в программе. Запуск интерактивный; аудиоустройства при отборе примеров не открывались.

  **Форма вызова [`ma_splitter_node_init`](../../docs/core_catalog/bindings/audio.lm2#L44253):**

  ```lm2
  audio\miniaudio\ma_splitter_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pSplitterNode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10908](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10908) · [node_graph.c:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/node_graph.c#L150)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b04e5793a90f5ee6).

- [`audio\ma_splitter_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L46509)

  **Фрагмент исходного примера:**

  ```c
      ma_data_source_node_uninit(&g_pSoundNodes[iSound].node, NULL);
      ma_decoder_uninit(&g_pSoundNodes[iSound].decoder);
  }

  /* Splitter. */
  ma_splitter_node_uninit(&g_splitterNode, NULL);

  /* Echo / Delay */
  ma_delay_node_uninit(&g_delayNode, NULL);

  /* Low Pass Filter */
  ma_lpf_node_uninit(&g_lpfNode, NULL);

  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Unlicense OR MIT-0. Пример не запускался (NOT_RUN). Условия запуска: Системное аудиоустройство; аргументы указаны в программе. Запуск интерактивный; аудиоустройства при отборе примеров не открывались.

  **Форма вызова [`ma_splitter_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L46509):**

  ```lm2
  audio\miniaudio\ma_splitter_node_uninit(input_pSplitterNode input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10909) · [node_graph.c:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/node_graph.c#L235)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_98ccbda2c3e50a4c).

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
