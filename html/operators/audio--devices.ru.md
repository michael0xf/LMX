# Устройства и потоки

Устройства и потоки — библиотеки miniaudio и SDL 3.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio`.

Устройство связывает PCM-поток с воспроизведением или записью. Выберите направление и формат, подготовьте конфигурацию, инициализируйте устройство и запустите его. После остановки освободите устройство и принадлежащие приложению контексты.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L40562) | Создание аудиоустройств и обработка PCM с явным владением. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L58765) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`audio\AudioDevicePaused`](../../docs/core_catalog/bindings/audio.lm2#L58809)

  Используйте эту function, чтобы узнать, приостановлено ли аудиоустройство.

  **Результат:** true, если устройство действительно и приостановлено, в противном случае — false.

  **Форма вызова [`SDL_AudioDevicePaused`](../../docs/core_catalog/bindings/audio.lm2#L58809):**

  ```lm2
  audio\sdl\AudioDevicePaused(input_devid)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В отличие от SDL2, аудиоустройства запускаются в состоянии _unpaused_, поскольку приложение должно привязать stream, прежде чем будет передаваться какой-либо звук.

  Физические устройства не могут быть приостановлены или возобновлены, можно только логические устройства, созданные с помощью SDL_OpenAudioDevice(). IDs физических устройств и недопустимые device IDs будут сообщаться здесь как не приостановленные.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_PauseAudioDevice
  са: SDL_ResumeAudioDevice

  </details>

  **Реализация C:** [SDL_audio.c:1986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=ru#line-1986)

  Источник: [SDL_audio.h:837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-837) · [Адаптер LMX: audio.lm2:58802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58802) · [SDL_audio.h:857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-857) · [Адаптер LMX: audio.lm2:58802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58802)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e2a3bd8cf223127f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_AudioDevicePaused](https://wiki.libsdl.org/SDL3/SDL_AudioDevicePaused) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\AudioStreamDevicePaused`](../../docs/core_catalog/bindings/audio.lm2#L59540)

  Используйте эту function, чтобы узнать, приостановлено ли аудиоустройство, связанное с stream.

  **Результат:** true, если устройство действительно и приостановлено, в противном случае — false.

  **Форма вызова [`SDL_AudioStreamDevicePaused`](../../docs/core_catalog/bindings/audio.lm2#L59540):**

  ```lm2
  audio\sdl\AudioStreamDevicePaused(input_stream)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В отличие от SDL2, аудиоустройства запускаются в состоянии _unpaused_, поскольку приложение должно привязать stream, прежде чем будет передаваться какой-либо звук.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_PauseAudioStreamDevice
  са: SDL_ResumeAudioStreamDevice

  </details>

  **Реализация C:** [SDL_audio.c:2329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=ru#line-2329)

  Источник: [SDL_audio.h:1771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1771) · [Адаптер LMX: audio.lm2:59533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59533) · [SDL_audio.h:1788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1788) · [Адаптер LMX: audio.lm2:59533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59533)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2be7209912e320ac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_AudioStreamDevicePaused](https://wiki.libsdl.org/SDL3/SDL_AudioStreamDevicePaused) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\BindAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L59074)

  Привяжите один audio stream к аудиоустройству.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_BindAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L59074):**

  ```lm2
  audio\sdl\BindAudioStream(input_devid input_stream)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это удобная function, эквивалентная вызову `SDL_BindAudioStreams(devid, &stream, 1)`.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_BindAudioStreams
  са: SDL_UnbindAudioStream
  са: SDL_GetAudioStreamDevice

  </details>

  **Реализация C:** [SDL_audio.c:2140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=ru#line-2140)

  Источник: [SDL_audio.h:978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-978) · [Адаптер LMX: audio.lm2:59065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59065) · [SDL_audio.h:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-997) · [Адаптер LMX: audio.lm2:59065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59065)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_352134462101df2b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_BindAudioStream](https://wiki.libsdl.org/SDL3/SDL_BindAudioStream) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\BindAudioStreams`](../../docs/core_catalog/bindings/audio.lm2#L59090)

  Привяжите список audio stream к аудиоустройству.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_BindAudioStreams`](../../docs/core_catalog/bindings/audio.lm2#L59090):**

  ```lm2
  audio\sdl\BindAudioStreams(input_devid input_streams input_num_streams)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Аудиоданные будут проходить через любые связанные stream. Для устройства воспроизведения данные для всех связанных stream будут смешаны и переданы на устройство. Для записывающего устройства копия записанных данных будет предоставлена ​​каждому связанному stream.

  audio stream можно привязать только к открытому устройству. Эта операция является atomic — все stream, связанные с одним вызовом, начнут обработку одновременно, поэтому они могут оставаться синхронизированными. Также: либо все stream будут привязаны, либо ни один из них.

  binding уже связанного stream является ошибкой; сначала он должен быть явно отвязан.

  binding stream к устройству установит его выходной format для устройств воспроизведения и входной format для записывающих устройств, чтобы они соответствовали настройкам устройства. Вызывающий может изменить format другого конца stream в любое время с помощью SDL_SetAudioStreamFormat(). Если format другого конца stream никогда не был установлен (audio stream был создан с использованием спецификации звука NULL), эта function установит его в соответствии с format конца устройства.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_BindAudioStreams
  са: SDL_UnbindAudioStream
  са: SDL_GetAudioStreamDevice

  </details>

  **Реализация C:** [SDL_audio.c:2050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=ru#line-2050)

  Источник: [SDL_audio.h:938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-938) · [Адаптер LMX: audio.lm2:59079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59079) · [SDL_audio.h:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-976) · [Адаптер LMX: audio.lm2:59079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59079)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fc1fbdc66ccff967).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_BindAudioStreams](https://wiki.libsdl.org/SDL3/SDL_BindAudioStreams) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\ClearAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L59547)

  Очистите все ожидающие данные в stream.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_ClearAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L59547):**

  ```lm2
  audio\sdl\ClearAudioStream(input_stream)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При этом все данные в очереди удаляются, поэтому из stream нечего будет читать, пока не будут добавлены новые.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetAudioStreamAvailable
  са: SDL_GetAudioStreamData
  са: SDL_GetAudioStreamQueued
  са: SDL_PutAudioStreamData

  </details>

  **Реализация C:** [SDL_audiocvt.c:1497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=ru#line-1497)

  Источник: [SDL_audio.h:1703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1703) · [Адаптер LMX: audio.lm2:59533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59533) · [SDL_audio.h:1722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1722) · [Адаптер LMX: audio.lm2:59533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59533)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_721834a4fde3916c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_ClearAudioStream](https://wiki.libsdl.org/SDL3/SDL_ClearAudioStream) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\CloseAudioDevice`](../../docs/core_catalog/bindings/audio.lm2#L58846)

  Закройте ранее открытое аудиоустройство.

  **Форма вызова [`SDL_CloseAudioDevice`](../../docs/core_catalog/bindings/audio.lm2#L58846):**

  ```lm2
  audio\sdl\CloseAudioDevice(input_devid)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Приложение должно закрывать открытые аудиоустройства, когда они больше не нужны.

  Эта function может ненадолго блокироваться, пока ожидающие аудиоданные воспроизводятся аппаратным обеспечением, чтобы приложения не удаляли последний buffer данных, которые они предоставили, если завершаются сразу после этого.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_OpenAudioDevice

  </details>

  **Реализация C:** [SDL_audio.c:1725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=ru#line-1725)

  Источник: [SDL_audio.h:917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-917) · [Адаптер LMX: audio.lm2:58841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58841) · [SDL_audio.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-936) · [Адаптер LMX: audio.lm2:58841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58841)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a90f4f058356793d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_CloseAudioDevice](https://wiki.libsdl.org/SDL3/SDL_CloseAudioDevice) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\CreateAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L59611)

  Создайте новый audio stream.

  **Результат:** новый audio stream в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L59611):**

  ```lm2
  audio\sdl\CreateAudioStream(input_src_spec input_dst_spec)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что `src_spec` или `dst_spec` может быть NULL, но любые попытки поместить или получить данные из audio stream завершатся неудачей, пока не будут назначены действительные спецификации обоим концам stream. Спецификации можно назначить позже с помощью SDL_SetAudioStreamFormat() или привязать stream к аудиоустройству (при этом будет установлен format только ввода или вывода, в зависимости от того, к какому типу устройства был привязан stream).

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_PutAudioStreamData
  са: SDL_GetAudioStreamData
  са: SDL_GetAudioStreamAvailable
  са: SDL_FlushAudioStream
  са: SDL_ClearAudioStream
  са: SDL_SetAudioStreamFormat
  са: SDL_DestroyAudioStream

  </details>

  **Реализация C:** [SDL_audiocvt.c:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=ru#line-439)

  Источник: [SDL_audio.h:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1057) · [Адаптер LMX: audio.lm2:59603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59603) · [SDL_audio.h:1084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1084) · [Адаптер LMX: audio.lm2:59603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59603)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3feb93ecc7182f9f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_CreateAudioStream](https://wiki.libsdl.org/SDL3/SDL_CreateAudioStream) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\DestroyAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L59592)

  Освободите audio stream.

  **Форма вызова [`SDL_DestroyAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L59592):**

  ```lm2
  audio\sdl\DestroyAudioStream(input_stream)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это приведет к освобождению всех выделенных данных, включая любой звук, который все еще находится в очереди. Вам не нужно сначала вручную очищать stream.

  Если этот stream был привязан к аудиоустройству, во время этого вызова он отключается. Если этот stream был создан с помощью SDL_OpenAudioDeviceStream, аудиоустройство, которое было открыто одновременно с созданием этого stream, также будет закрыто.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateAudioStream

  </details>

  **Реализация C:** [SDL_audiocvt.c:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=ru#line-1514)

  Источник: [SDL_audio.h:1988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1988) · [Адаптер LMX: audio.lm2:59587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59587) · [SDL_audio.h:2007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-2007) · [Адаптер LMX: audio.lm2:59587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59587)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bcef1a17fb144cdb).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_DestroyAudioStream](https://wiki.libsdl.org/SDL3/SDL_DestroyAudioStream) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\FlushAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L59555)

  Сообщите stream, что вы закончили отправку данных, и все, что находится в буфере, должно быть преобразовано/повторно преобразовано и немедленно сделано доступным.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_FlushAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L59555):**

  ```lm2
  audio\sdl\FlushAudioStream(input_stream)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Разрешено добавлять дополнительные данные в stream после очистки, но в выводе могут быть пробелы в звуке. Обычно это означает окончание ввода, чтобы стал доступен весь вывод.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_PutAudioStreamData

  </details>

  **Реализация C:** [SDL_audiocvt.c:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=ru#line-1080)

  Источник: [SDL_audio.h:1683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1683) · [Адаптер LMX: audio.lm2:59533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59533) · [SDL_audio.h:1701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1701) · [Адаптер LMX: audio.lm2:59533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59533)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b11485df7eac7eef).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_FlushAudioStream](https://wiki.libsdl.org/SDL3/SDL_FlushAudioStream) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\GetAudioDeviceChannelMap`](../../docs/core_catalog/bindings/audio.lm2#L59142)

  Получите текущую карту каналов аудиоустройства.

  **Результат:** array текущего сопоставления каналов, содержащий столько же элементов, сколько каналов текущей выходной спецификации, или NULL, если по умолчанию. Его следует освободить с помощью SDL_free(), когда он больше не нужен.

  **Форма вызова [`SDL_GetAudioDeviceChannelMap`](../../docs/core_catalog/bindings/audio.lm2#L59142):**

  ```lm2
  audio\sdl\GetAudioDeviceChannelMap(input_devid input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Карты каналов не являются обязательными; большинству вещей они не нужны, вместо этого данные передаются в [порядке, который ожидает SDL](CategoryAudio#channel-layouts).

  Аудиоустройства обычно не имеют переназначения. Это представлено возвратом NULL и не означает ошибку.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetAudioStreamInputChannelMap

  </details>

  **Реализация C:** [SDL_audio.c:1654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=ru#line-1654)

  Источник: [SDL_audio.h:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-640) · [Адаптер LMX: audio.lm2:59132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59132) · [SDL_audio.h:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-661) · [Адаптер LMX: audio.lm2:59132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59132)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8e815cdd4ccb7b0e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_GetAudioDeviceChannelMap](https://wiki.libsdl.org/SDL3/SDL_GetAudioDeviceChannelMap) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\GetAudioDeviceFormat`](../../docs/core_catalog/bindings/audio.lm2#L59060)

  Получите текущий аудиоформат определенного аудиоустройства.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetAudioDeviceFormat`](../../docs/core_catalog/bindings/audio.lm2#L59060):**

  ```lm2
  audio\sdl\GetAudioDeviceFormat(input_devid input_spec input_sample_frames)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для открытого устройства будет сообщен format, который устройство использует в данный момент. Если устройство еще не открыто, будет сообщено о предпочтительном format устройства (или разумном format по умолчанию, если его невозможно определить).

  Вы также можете указать здесь SDL_AUDIO_DEVICE_DEFAULT_PLAYBACK или SDL_AUDIO_DEVICE_DEFAULT_RECORDING, что полезно для получения разумной рекомендации перед открытием рекомендованного системой устройства по умолчанию.

  Вы также можете использовать это для запроса текущего размера buffer устройства. Это указывается в примерах frame и представляет собой объем данных, которые SDL будет передавать физическому оборудованию в каждом фрагменте. Это можно преобразовать в миллисекунды звука с помощью следующего уравнения:

  `ms = (int) ((((Sint64) frames) * 1000) / spec.freq);`

  Размер buffer важен только в том случае, если вам нужен низкоуровневый контроль над временем воспроизведения звука. Большинству приложений это не нужно.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_audio.c:1634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=ru#line-1634)

  Источник: [SDL_audio.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-605) · [Адаптер LMX: audio.lm2:59049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59049) · [SDL_audio.h:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-638) · [Адаптер LMX: audio.lm2:59049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59049)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_eefb483c0ed77788).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_GetAudioDeviceFormat](https://wiki.libsdl.org/SDL3/SDL_GetAudioDeviceFormat) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\GetAudioDeviceGain`](../../docs/core_catalog/bindings/audio.lm2#L58798)

  Получите усиление аудиоустройства.

  **Результат:** усиление устройства или -1.0f при выходе из строя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetAudioDeviceGain`](../../docs/core_catalog/bindings/audio.lm2#L58798):**

  ```lm2
  audio\sdl\GetAudioDeviceGain(input_devid)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выигрыш устройства – это его объем; большее усиление означает более громкий выходной сигнал, а нулевой коэффициент усиления означает тишину.

  Аудиоустройства по умолчанию имеют коэффициент усиления 1.0f (без изменений на выходе).

  Коэффициент усиления физических устройств может не изменяться, только логические устройства, и эта function всегда будет возвращать -1.0f при использовании на физических устройствах.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetAudioDeviceGain

  </details>

  **Реализация C:** [SDL_audio.c:1998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=ru#line-1998)

  Источник: [SDL_audio.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-859) · [Адаптер LMX: audio.lm2:58791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58791) · [SDL_audio.h:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-880) · [Адаптер LMX: audio.lm2:58791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58791)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_06f694c20da42558).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_GetAudioDeviceGain](https://wiki.libsdl.org/SDL3/SDL_GetAudioDeviceGain) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\GetAudioDeviceName`](../../docs/core_catalog/bindings/audio.lm2#L58787)

  Получите удобочитаемое имя конкретного аудиоустройства.

  **Результат:** имя аудиоустройства или NULL в случае неисправности; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetAudioDeviceName`](../../docs/core_catalog/bindings/audio.lm2#L58787):**

  ```lm2
  audio\sdl\GetAudioDeviceName(input_devid)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  **предупреждение**: эта function будет работать с SDL_AUDIO_DEVICE_DEFAULT_PLAYBACK и SDL_AUDIO_DEVICE_DEFAULT_RECORDING, возвращая текущие имена физических устройств по умолчанию. Однако, поскольку устройство по умолчанию может измениться в любой момент, вероятно, лучше показывать пользователю общее имя, например «Аудиоустройство по умолчанию системы " or perhaps "default [в настоящее время %s]». Не сохраняйте это имя на диске для повторной идентификации устройства при последующем запуске программы, поскольку значение по умолчанию в целом может измениться, и string будет именем
  конкретное устройство, а не абстрактное системное значение по умолчанию.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetAudioPlaybackDevices
  са: SDL_GetAudioRecordingDevices

  </details>

  **Реализация C:** [SDL_audio.c:1592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=ru#line-1592)

  Источник: [SDL_audio.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-580) · [Адаптер LMX: audio.lm2:58780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58780) · [SDL_audio.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-603) · [Адаптер LMX: audio.lm2:58780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58780)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0de607fa1d3848d9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_GetAudioDeviceName](https://wiki.libsdl.org/SDL3/SDL_GetAudioDeviceName) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\GetAudioStreamAvailable`](../../docs/core_catalog/bindings/audio.lm2#L59522)

  Получите количество доступных преобразованных/повторно преобразованных byte.

  **Результат:** количество доступных преобразованных/повторно дискретизированных byte или -1 в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetAudioStreamAvailable`](../../docs/core_catalog/bindings/audio.lm2#L59522):**

  ```lm2
  audio\sdl\GetAudioStreamAvailable(input_stream)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  stream может незаметно буферизовать данные до тех пор, пока их не станет достаточно для правильной повторной выборки, поэтому это число может быть ниже ожидаемого или даже равняться нулю. Добавьте больше данных или очистите stream, если данные вам нужны сейчас.

  Если в stream так много данных, что он переполнит int, return value ограничивается максимальным значением, но данные в очереди не теряются; если в очереди находятся гигабайты данных, приложению может потребоваться прочитать некоторые из них с помощью SDL_GetAudioStreamData, прежде чем return value этой function больше не будет ограничено.

  количество преобразованных/повторно дискретизированных byte, доступных для вывода

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetAudioStreamData
  са: SDL_PutAudioStreamData

  </details>

  **Реализация C:** [SDL_audiocvt.c:1454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=ru#line-1454)

  Источник: [SDL_audiocvt.c:1453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=ru#line-1453) · [SDL_audio.h:1617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1617) · [Адаптер LMX: audio.lm2:59514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59514)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e6a6bca08bba3382).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_GetAudioStreamAvailable](https://wiki.libsdl.org/SDL3/SDL_GetAudioStreamAvailable) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\GetAudioStreamData`](../../docs/core_catalog/bindings/audio.lm2#L59341)

  Получите преобразованные/повторно дискретизированные данные из stream.

  **Результат:** количество byte, прочитанных из stream, или -1 в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetAudioStreamData`](../../docs/core_catalog/bindings/audio.lm2#L59341):**

  ```lm2
  audio\sdl\GetAudioStreamData(input_stream input_buf input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  format/каналы/частота входных/выходных данных указываются при создании stream и могут быть изменены после создания с помощью вызова SDL_SetAudioStreamFormat.

  Обратите внимание, что все необходимые преобразования и повторная выборка выполняются во время этого вызова, а SDL_PutAudioStreamData просто помещает непреобразованные данные в queue на будущее. Это отличается от SDL2, где эта работа выполнялась при вводе новых данных в stream и запросе вывода просто копировали преобразованные данные.

  безопасность потоков: эту function можно безопасно вызывать из любого потока, но если для потока установлен callback, вызывающей стороне может потребоваться дополнительная блокировка.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_ClearAudioStream
  са: SDL_GetAudioStreamAvailable
  са: SDL_PutAudioStreamData

  </details>

  **Реализация C:** [SDL_audiocvt.c:1448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=ru#line-1448)

  Источник: [SDL_audio.h:1587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1587) · [Адаптер LMX: audio.lm2:59330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59330) · [SDL_audio.h:1615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1615) · [Адаптер LMX: audio.lm2:59330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59330)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_58e07de233ff1fca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_GetAudioStreamData](https://wiki.libsdl.org/SDL3/SDL_GetAudioStreamData) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\GetAudioStreamDevice`](../../docs/core_catalog/bindings/audio.lm2#L59481)

  Запросить audio stream для привязанного к нему в данный момент устройства.

  **Результат:** привязанное аудиоустройство или 0, если оно не привязано или недействительно.

  **Форма вызова [`SDL_GetAudioStreamDevice`](../../docs/core_catalog/bindings/audio.lm2#L59481):**

  ```lm2
  audio\sdl\GetAudioStreamDevice(input_stream)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Сообщается о логическом аудиоустройстве, к которому в данный момент привязан audio stream.

  Если он не связан или недействителен, возвращается ноль, что не является допустимым устройством ID.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_BindAudioStream
  са: SDL_BindAudioStreams

  </details>

  **Реализация C:** [SDL_audio.c:2222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=ru#line-2222)

  Источник: [SDL_audio.h:1036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1036) · [Адаптер LMX: audio.lm2:59474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59474) · [SDL_audio.h:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1055) · [Адаптер LMX: audio.lm2:59474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59474)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e183c822a29811f5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_GetAudioStreamDevice](https://wiki.libsdl.org/SDL3/SDL_GetAudioStreamDevice) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\GetAudioStreamFormat`](../../docs/core_catalog/bindings/audio.lm2#L59325)

  Запросите текущий format audio stream.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetAudioStreamFormat`](../../docs/core_catalog/bindings/audio.lm2#L59325):**

  ```lm2
  audio\sdl\GetAudioStreamFormat(input_stream input_src_spec input_dst_spec)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  безопасность потоков: эту function можно безопасно вызывать из любого потока, поскольку во время работы она удерживает mutex, специфичный для потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetAudioStreamFormat

  </details>

  **Реализация C:** [SDL_audiocvt.c:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=ru#line-536)

  Источник: [SDL_audio.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1113) · [Адаптер LMX: audio.lm2:59315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59315) · [SDL_audio.h:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1129) · [Адаптер LMX: audio.lm2:59315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59315)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5ca5c1e90ba1cd7b).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_GetAudioStreamFormat](https://wiki.libsdl.org/SDL3/SDL_GetAudioStreamFormat) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\GetAudioStreamFrequencyRatio`](../../docs/core_catalog/bindings/audio.lm2#L59503)

  Получите соотношение частот audio stream.

  **Результат:** коэффициент частоты stream или 0.0 при сбое; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetAudioStreamFrequencyRatio`](../../docs/core_catalog/bindings/audio.lm2#L59503):**

  ```lm2
  audio\sdl\GetAudioStreamFrequencyRatio(input_stream)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  безопасность потоков: эту function можно безопасно вызывать из любого потока, поскольку во время работы она удерживает mutex, специфичный для потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetAudioStreamFrequencyRatio

  </details>

  **Реализация C:** [SDL_audiocvt.c:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=ru#line-718)

  Источник: [SDL_audio.h:1171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1171) · [Адаптер LMX: audio.lm2:59496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59496) · [SDL_audio.h:1185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1185) · [Адаптер LMX: audio.lm2:59496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59496)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_807695be9d01fa84).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_GetAudioStreamFrequencyRatio](https://wiki.libsdl.org/SDL3/SDL_GetAudioStreamFrequencyRatio) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\GetAudioStreamGain`](../../docs/core_catalog/bindings/audio.lm2#L59510)

  Получите усиление audio stream.

  **Результат:** усиление stream или -1.0f при сбое; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetAudioStreamGain`](../../docs/core_catalog/bindings/audio.lm2#L59510):**

  ```lm2
  audio\sdl\GetAudioStreamGain(input_stream)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Прирост stream — это его объем; большее усиление означает более громкий выходной сигнал, а нулевой коэффициент усиления означает тишину.

  По умолчанию audio stream имеют коэффициент усиления 1.0f (без изменений на выходе).

  безопасность потоков: эту function можно безопасно вызывать из любого потока, поскольку во время работы она удерживает mutex, специфичный для потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetAudioStreamGain

  </details>

  **Реализация C:** [SDL_audiocvt.c:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=ru#line-755)

  Источник: [SDL_audio.h:1215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1215) · [Адаптер LMX: audio.lm2:59496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59496) · [SDL_audio.h:1234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1234) · [Адаптер LMX: audio.lm2:59496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59496)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d3bbbe9411aab167).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_GetAudioStreamGain](https://wiki.libsdl.org/SDL3/SDL_GetAudioStreamGain) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\GetAudioStreamInputChannelMap`](../../docs/core_catalog/bindings/audio.lm2#L59371)

  Получите текущую карту входных каналов audio stream.

  **Результат:** array текущего сопоставления каналов, содержащий столько же элементов, сколько каналов текущей выходной спецификации, или NULL, если по умолчанию. Его следует освободить с помощью SDL_free(), когда он больше не нужен.

  **Форма вызова [`SDL_GetAudioStreamInputChannelMap`](../../docs/core_catalog/bindings/audio.lm2#L59371):**

  ```lm2
  audio\sdl\GetAudioStreamInputChannelMap(input_stream input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Карты каналов не являются обязательными; большинству вещей они не нужны, вместо этого данные передаются в [порядке, который ожидает SDL](CategoryAudio#channel-layouts).

  По умолчанию для audio stream переназначение не применяется. Это представлено возвратом NULL и не означает ошибку.

  безопасность потоков: эту function можно безопасно вызывать из любого потока, поскольку во время работы она удерживает mutex, специфичный для потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetAudioStreamInputChannelMap

  </details>

  **Реализация C:** [SDL_audiocvt.c:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=ru#line-682)

  Источник: [SDL_audio.h:1261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1261) · [Адаптер LMX: audio.lm2:59361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59361) · [SDL_audio.h:1283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1283) · [Адаптер LMX: audio.lm2:59361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59361)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_09297695f2f177ac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_GetAudioStreamInputChannelMap](https://wiki.libsdl.org/SDL3/SDL_GetAudioStreamInputChannelMap) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\GetAudioStreamOutputChannelMap`](../../docs/core_catalog/bindings/audio.lm2#L59380)

  Получите текущую карту выходных каналов audio stream.

  **Результат:** array текущего сопоставления каналов, содержащий столько же элементов, сколько каналов текущей выходной спецификации, или NULL, если по умолчанию. Его следует освободить с помощью SDL_free(), когда он больше не нужен.

  **Форма вызова [`SDL_GetAudioStreamOutputChannelMap`](../../docs/core_catalog/bindings/audio.lm2#L59380):**

  ```lm2
  audio\sdl\GetAudioStreamOutputChannelMap(input_stream input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Карты каналов не являются обязательными; большинству вещей они не нужны, вместо этого данные передаются в [порядке, который ожидает SDL](CategoryAudio#channel-layouts).

  По умолчанию для audio stream переназначение не применяется. Это представлено возвратом NULL и не означает ошибку.

  безопасность потоков: эту function можно безопасно вызывать из любого потока, поскольку во время работы она удерживает mutex, специфичный для потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetAudioStreamInputChannelMap

  </details>

  **Реализация C:** [SDL_audiocvt.c:700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=ru#line-700)

  Источник: [SDL_audio.h:1285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1285) · [Адаптер LMX: audio.lm2:59361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59361) · [SDL_audio.h:1307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1307) · [Адаптер LMX: audio.lm2:59361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59361)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c0c27353e1612cc9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_GetAudioStreamOutputChannelMap](https://wiki.libsdl.org/SDL3/SDL_GetAudioStreamOutputChannelMap) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\GetAudioStreamProperties`](../../docs/core_catalog/bindings/audio.lm2#L59492)

  Получите свойства, связанные с audio stream.

  **Результат:** допустимое свойство ID в случае успеха или 0 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetAudioStreamProperties`](../../docs/core_catalog/bindings/audio.lm2#L59492):**

  ```lm2
  audio\sdl\GetAudioStreamProperties(input_stream)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Приложение может разместить здесь любые данные, которые оно хочет, но следующие свойства понимаются SDL:

  - `SDL_PROP_AUDIOSTREAM_AUTO_CLEANUP_BOOLEAN`: . Если значение true (по умолчанию), stream автоматически очищается при выходе из аудиоподсистемы. Если установлено значение false, stream будут сохраняться и после этого. Это свойство игнорируется для stream, созданных с помощью SDL_OpenAudioDeviceStream(), и всегда будет очищаться. stream, которые не были очищены, по-прежнему будут отвязаны от устройств после завершения работы аудиоподсистемы. Это свойство было добавлено в SDL
  3.4.0..

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_audiocvt.c:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=ru#line-475)

  Источник: [SDL_audio.h:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1086) · [Адаптер LMX: audio.lm2:59485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59485) · [SDL_audio.h:1108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1108) · [Адаптер LMX: audio.lm2:59485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59485)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0d9e615170b0fbcc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_GetAudioStreamProperties](https://wiki.libsdl.org/SDL3/SDL_GetAudioStreamProperties) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\GetAudioStreamQueued`](../../docs/core_catalog/bindings/audio.lm2#L59529)

  Получите количество byte, находящихся в настоящее время в очереди.

  **Результат:** количество byte в очереди или -1 в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetAudioStreamQueued`](../../docs/core_catalog/bindings/audio.lm2#L59529):**

  ```lm2
  audio\sdl\GetAudioStreamQueued(input_stream)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это количество byte, помещенных в stream на входе, а не число, которое можно получить на выходе. Из-за нескольких деталей невозможно вычислить одно число непосредственно из другого. Если вам нужно знать, сколько полезных данных можно получить прямо сейчас, вам следует использовать SDL_GetAudioStreamAvailable(), а не эту function.

  Обратите внимание, что audio stream могут изменить свой входной format в любое время, даже если в очереди все еще есть данные в другом format, поэтому количество возвращаемых byte не обязательно будет соответствовать количеству доступных _sample frames_.
  Пользователи этого API должны знать об изменениях format, которые они вносят при подаче stream, и планировать соответствующим образом.

  Данные в очереди не преобразуются до тех пор, пока они не будут использованы SDL_GetAudioStreamData, поэтому это значение должно отражать точные данные, которые были помещены в stream.

  Если в stream так много данных, что он переполнит int, return value ограничивается максимальным значением, но данные в очереди не теряются; если в очереди находятся гигабайты данных, приложению может потребоваться прочитать некоторые из них с помощью SDL_GetAudioStreamData, прежде чем return value этой function больше не будет ограничено.

  количество frame выборки, которые в данный момент поставлены в очередь в качестве входных данных.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_PutAudioStreamData
  са: SDL_ClearAudioStream

  </details>

  **Реализация C:** [SDL_audiocvt.c:1480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=ru#line-1480)

  Источник: [SDL_audiocvt.c:1479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=ru#line-1479) · [SDL_audio.h:1644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1644) · [Адаптер LMX: audio.lm2:59514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59514)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b65b45676068d07c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_GetAudioStreamQueued](https://wiki.libsdl.org/SDL3/SDL_GetAudioStreamQueued) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\LockAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L59562)

  Заблокируйте audio stream для последовательного доступа.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_LockAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L59562):**

  ```lm2
  audio\sdl\LockAudioStream(input_stream)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Каждый SDL_AudioStream имеет внутренний mutex, который он использует для защиты своих structure данных от конфликтов потоков. Эта function позволяет приложению заблокировать этот mutex, что может быть полезно при регистрации callback в этом потоке.

  В большинстве случаев нет необходимости блокировать поток для его использования, поскольку поток управляет этой lock внутри себя. Однако эта lock удерживается во время callback, которые могут выполняться из произвольных потоков в любое время, поэтому, если приложению необходимо защитить общие данные во время этих callback, lock потока гарантирует, что callback не будет запущен, пока удерживается lock.

  Поскольку это всего лишь оболочка над SDL_LockMutex для внутренней lock; он имеет все те же атрибуты (разрешены рекурсивные lock и т. д.).

  Обратите внимание, что при выполнении callback потока SDL удерживает как внутренний mutex для аудиоустройства, так и lock потока, именно в этом порядке. То есть: хотя эта function может защищать произвольные данные, вызов некоторых аудиофункций SDL при удержании этой lock может вызвать взаимоблокировку - приложение удерживает эту lock, а затем вызывает что-то, что хочет получить lock устройства, в порядке, противоположном тому, в котором их получил аудиопоток SDL.
  Поэтому рекомендуется использовать эту function для защиты простых данных приложения от callback аудио и быть осторожным с тем, какие function SDL вызываются, будучи заблокированными вне callback.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_UnlockAudioStream

  </details>

  **Реализация C:** [SDL_audiocvt.c:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=ru#line-516)

  Источник: [SDL_audio.h:1791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1791) · [Адаптер LMX: audio.lm2:59533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59533) · [SDL_audio.h:1827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1827) · [Адаптер LMX: audio.lm2:59533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59533)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_10365e8cb5058134).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_LockAudioStream](https://wiki.libsdl.org/SDL3/SDL_LockAudioStream) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\OpenAudioDevice`](../../docs/core_catalog/bindings/audio.lm2#L59105)

  Откройте определенное аудиоустройство.

  **Результат:** устройство ID в случае успеха или 0 в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_OpenAudioDevice`](../../docs/core_catalog/bindings/audio.lm2#L59105):**

  ```lm2
  audio\sdl\OpenAudioDevice(input_devid input_spec)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  С помощью этой function вы можете открыть как устройства воспроизведения, так и устройства записи.
  Устройства воспроизведения будут брать данные из связанных audio stream, микшировать их и отправлять на оборудование. Записывающие устройства будут передавать любые связанные audio stream с копией любых входящих данных.

  Открытое аудиоустройство запускается без привязки audio stream. Чтобы начать воспроизведение звука, привяжите stream и передайте ему аудиоданные. В отличие от SDL2, здесь нет обратного звукового вызова; вы только связываете audio stream и следите за тем, чтобы в них поступали данные (однако вы можете довольно точно имитировать семантику SDL2, используя SDL_OpenAudioDeviceStream вместо этой function).

  Если вас не интересует открытие конкретного устройства, передайте `devid` либо `SDL_AUDIO_DEVICE_DEFAULT_PLAYBACK`, либо `SDL_AUDIO_DEVICE_DEFAULT_RECORDING`.

  В этом случае SDL попытается выбрать наиболее разумное значение по умолчанию, а также может беспрепятственно переключаться между физическими устройствами позже, если наиболее разумное значение по умолчанию изменится в течение срока службы этого открытого устройства (пользователь изменил значение по умолчанию в системных настройках OS, значение по умолчанию было отключено, поэтому система перешла к новому значению по умолчанию, пользователь подключил наушники к мобильному устройству и т. д.). Если у вас нет веских причин выбирать конкретное устройство, вероятно, это то, что вам нужно.

  Вы можете запросить определенный format для аудиоустройства, но нет никакой гарантии, что устройство выполнит этот запрос по нескольким причинам. Таким образом, это всего лишь подсказка относительно того, какие данные будет предоставлять ваше приложение. audio stream будут принимать данные в любом указанном вами format и управлять преобразованием по мере необходимости. SDL_GetAudioDeviceFormat может сообщить вам предпочтительный format устройства перед открытием и фактический format, который устройство использует после открытия.

  Разрешено открывать одно и то же устройство ID более одного раза; каждое успешное открытие будет генерировать новый логический SDL_AudioDeviceID, который управляется отдельно от других на том же физическом устройстве. Это позволяет библиотекам открывать устройство отдельно от основного приложения и связывать свои собственные stream без конфликтов.

  Также разрешено открыть устройство ID, возвращенное предыдущим вызовом этой function; при этом просто создается еще одно логическое устройство на том же физическом устройстве. Это может быть полезно для логического группирования audio stream.

  Эта function возвращает открытое устройство ID в случае успеха. Это новый уникальный SDL_AudioDeviceID, представляющий собой логическое устройство.

  Некоторые серверные части могут предлагать произвольные устройства (например, сетевой аудиопротокол, который может подключаться к произвольному серверу). Для этого, в отличие от SDL2, вам следует открыть устройство по умолчанию ID и использовать подсказку SDL, чтобы указать цель, если вам интересно, или иным образом позволить серверной части определить разумное значение по умолчанию. Большинство бэкэндов не предлагают ничего подобного, и часто конечный пользователь устанавливает переменную среды для своих собственных нужд, а не то, чем приложение должно специально управлять.

  По завершении работы с аудиоустройством, возможно, в конце срока службы приложения, следует вызвать SDL_CloseAudioDevice() для возвращаемого идентификатора устройства.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CloseAudioDevice
  са: SDL_GetAudioDeviceFormat

  </details>

  **Реализация C:** [SDL_audio.c:1894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=ru#line-1894)

  Источник: [SDL_audio.h:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-663) · [Адаптер LMX: audio.lm2:59095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59095) · [SDL_audio.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-737) · [Адаптер LMX: audio.lm2:59095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59095)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6e1df58e12d81f1d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_OpenAudioDevice](https://wiki.libsdl.org/SDL3/SDL_OpenAudioDevice) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\OpenAudioDeviceStream`](../../docs/core_catalog/bindings/audio.lm2#L59127)

  Удобная function для простой инициализации звука в обычном случае.

  **Результат:** audio stream в случае успеха, готовый к использованию, или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации. Завершив работу с этим stream, вызовите SDL_DestroyAudioStream, чтобы освободить ресурсы и закрыть устройство.

  **Форма вызова [`SDL_OpenAudioDeviceStream`](../../docs/core_catalog/bindings/audio.lm2#L59127):**

  ```lm2
  audio\sdl\OpenAudioDeviceStream(input_devid input_spec input_callback input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если все, что ваше приложение намеревается сделать, — это предоставить один источник звука PCM, эта function позволяет вам выполнить всю настройку звука за один вызов.

  Это также должно быть простым средством переноса приложений из SDL2.

  Эта function откроет аудиоустройство, создаст stream и свяжет его.
  В отличие от других method настройки, аудиоустройство будет закрыто при уничтожении этого stream, поэтому приложение может рассматривать возвращенный SDL_AudioStream как единственный object, необходимый для управления воспроизведением звука.

  Также в отличие от других function аудиоустройство начинает работать с паузы. Это сделано для более точного соответствия поведению в стиле SDL2, поскольку здесь нет дополнительных шагов для привязки stream для начала передачи звука. Звуковое устройство должно быть возобновлено с помощью SDL_ResumeAudioStreamDevice().

  Эта function работает как с воспроизводящими, так и с записывающими устройствами.

  parameter `spec` представляет сторону audio stream приложения. То есть для записи звука это будет выходной format, а для воспроизведения звука — это входной format. Если спецификация — NULL, система выберет format, и приложение сможет использовать SDL_GetAudioStreamFormat() для получения этой информации позже.

  Если вас не интересует открытие определенного аудиоустройства, вы можете (и, возможно, _should_) использовать SDL_AUDIO_DEVICE_DEFAULT_PLAYBACK для воспроизведения и SDL_AUDIO_DEVICE_DEFAULT_RECORDING для записи.

  При желании можно предоставить callback; если NULL, ожидается, что приложение поставит аудиоданные в queue для воспроизведения (или выключит аудиоданные из queue при захвате). В противном случае callback начнет срабатывать, как только устройство выйдет из режима паузы.

  Уничтожение возвращенного stream с помощью SDL_DestroyAudioStream также приведет к закрытию аудиоустройства, связанного с этим stream.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetAudioStreamDevice
  са: SDL_ResumeAudioStreamDevice

  </details>

  **Реализация C:** [SDL_audio.c:2242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=ru#line-2242)

  Источник: [SDL_audio.h:2010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-2010) · [Адаптер LMX: audio.lm2:59110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59110) · [SDL_audio.h:2070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-2070) · [Адаптер LMX: audio.lm2:59110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59110)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_030a1c1c74dc9547).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_OpenAudioDeviceStream](https://wiki.libsdl.org/SDL3/SDL_OpenAudioDeviceStream) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\PauseAudioDevice`](../../docs/core_catalog/bindings/audio.lm2#L58830)

  Используйте эту function, чтобы приостановить воспроизведение звука на указанном устройстве.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_PauseAudioDevice`](../../docs/core_catalog/bindings/audio.lm2#L58830):**

  ```lm2
  audio\sdl\PauseAudioDevice(input_devid)
  ```

  <a id="worked-capi_069709219ee901c5"></a>
  **Пример на LMX · `SDL_PauseAudioDevice`**

  Чтобы сделать паузу в воспроизведении, передадим номер уже открытого логического устройства SDL.

  ```lm2
  PausePlayback:
      audio\sdl\SDL_AudioDeviceID: device
      return: native_bool
      run:
          return: audio\sdl\PauseAudioDevice(device)
  ```

  Истина означает, что устройство поставлено на паузу. Для продолжения используйте SDL_ResumeAudioDevice с тем же номером.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function приостанавливает обработку звука для данного устройства. Любые связанные audio stream не будут обрабатываться, и звук не будет генерироваться. Приостановка одного устройства не препятствует работе других устройств, не поставленных на паузу.

  В отличие от SDL2, аудиоустройства запускаются в состоянии _unpaused_, поскольку приложение должно привязать stream, прежде чем будет передаваться какой-либо звук. Приостановка приостановленного устройства является недопустимой операцией.

  Приостановка работы устройства может быть полезна для остановки всего звука без отмены привязки всех audio stream. Это может быть полезно, когда игра приостановлена, загружается уровень и т. д.

  Физические устройства не могут быть приостановлены или возобновлены, можно только логические устройства, созданные с помощью SDL_OpenAudioDevice().

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_ResumeAudioDevice
  са: SDL_AudioDevicePaused

  </details>

  **Реализация C:** [SDL_audio.c:1976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=ru#line-1976)

  Источник: [SDL_audio.h:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-778) · [Адаптер LMX: audio.lm2:58802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58802) · [SDL_audio.h:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-807) · [Адаптер LMX: audio.lm2:58802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58802)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_069709219ee901c5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_PauseAudioDevice](https://wiki.libsdl.org/SDL3/SDL_PauseAudioDevice) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\PauseAudioStreamDevice`](../../docs/core_catalog/bindings/audio.lm2#L59569)

  Используйте эту function, чтобы приостановить воспроизведение звука на аудиоустройстве, связанном с audio stream.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_PauseAudioStreamDevice`](../../docs/core_catalog/bindings/audio.lm2#L59569):**

  ```lm2
  audio\sdl\PauseAudioStreamDevice(input_stream)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function приостанавливает обработку звука для данного устройства. Любые связанные audio stream не будут обрабатываться, и звук не будет генерироваться. Приостановка одного устройства не препятствует работе других устройств, не поставленных на паузу.

  Приостановка работы устройства может быть полезна для остановки всего звука без отмены привязки всех audio stream. Это может быть полезно, когда игра приостановлена, загружается уровень и т. д.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_ResumeAudioStreamDevice

  </details>

  **Реализация C:** [SDL_audio.c:2309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=ru#line-2309)

  Источник: [SDL_audio.h:1724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1724) · [Адаптер LMX: audio.lm2:59533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59533) · [SDL_audio.h:1746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1746) · [Адаптер LMX: audio.lm2:59533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59533)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9f3b025eea5fc3cc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_PauseAudioStreamDevice](https://wiki.libsdl.org/SDL3/SDL_PauseAudioStreamDevice) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\PutAudioStreamData`](../../docs/core_catalog/bindings/audio.lm2#L59250)

  Добавьте данные в stream.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_PutAudioStreamData`](../../docs/core_catalog/bindings/audio.lm2#L59250):**

  ```lm2
  audio\sdl\PutAudioStreamData(input_stream input_buf input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эти данные должны соответствовать format/каналам/частоте выборки, указанным в последнем вызове SDL_SetAudioStreamFormat, или format, указанному при создании stream, если он не был изменен.

  Обратите внимание, что этот вызов просто копирует непреобразованные данные на будущее. Это отличается от SDL2, где данные были преобразованы во время вызова Put, а вызов Get просто исключил из очереди ранее преобразованные данные.

  безопасность потоков: эту function можно безопасно вызывать из любого потока, но если для потока установлен callback, вызывающей стороне может потребоваться дополнительная блокировка.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_ClearAudioStream
  са: SDL_FlushAudioStream
  са: SDL_GetAudioStreamData
  са: SDL_GetAudioStreamQueued

  </details>

  **Реализация C:** [SDL_audiocvt.c:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=ru#line-858)

  Источник: [SDL_audio.h:1427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1427) · [Адаптер LMX: audio.lm2:59239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59239) · [SDL_audio.h:1455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1455) · [Адаптер LMX: audio.lm2:59239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59239)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_53bee0a5822b990c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_PutAudioStreamData](https://wiki.libsdl.org/SDL3/SDL_PutAudioStreamData) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\PutAudioStreamDataNoCopy`](../../docs/core_catalog/bindings/audio.lm2#L59271)

  Добавляйте внешние данные в audio stream, не копируя их.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_PutAudioStreamDataNoCopy`](../../docs/core_catalog/bindings/audio.lm2#L59271):**

  ```lm2
  audio\sdl\PutAudioStreamDataNoCopy(input_stream input_buf input_len input_callback input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В отличие от SDL_PutAudioStreamData(), эта function не копирует предоставленные данные, а сохраняет предоставленный pointer. Это означает, что операции put не требуется выделять и копировать данные, но исходные данные должны оставаться доступными до тех пор, пока stream не завершится с ними, либо путем полного чтения из stream, либо путем вызова SDL_ClearAudioStream() или SDL_DestroyAudioStream().

  Данные должны соответствовать format/каналам/частоте выборки, указанным в последнем вызове SDL_SetAudioStreamFormat, или format, указанному при создании stream, если он не был изменен.

  Может быть предоставлен дополнительный callback, который вызывается, когда stream больше не нужны данные. Как только этот callback сработает, stream больше не будет обращаться к данным. Этот callback сработает по любой причине, по которой данные больше не нужны, включая очистку или уничтожение stream.

  Обратите внимание, что для хранения информации отслеживания по-прежнему выделяется место, поэтому эта function более эффективна для больших блоков данных. Если вы планируете размещать несколько выборок одновременно, более эффективно будет использовать SDL_PutAudioStreamData(), который выделяет и буферизует блоки.

  безопасность потоков: эту function можно безопасно вызывать из любого потока, но если для потока установлен callback, вызывающей стороне может потребоваться дополнительная блокировка.

  с: Эта function доступна с SDL 3.4.0.

  sa: SDL_ClearAudioStream
  са: SDL_FlushAudioStream
  са: SDL_GetAudioStreamData
  са: SDL_GetAudioStreamQueued

  </details>

  **Реализация C:** [SDL_audiocvt.c:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=ru#line-1058)

  Источник: [SDL_audio.h:1487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1487) · [Адаптер LMX: audio.lm2:59255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59255) · [SDL_audio.h:1532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1532) · [Адаптер LMX: audio.lm2:59255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59255)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_248dfb6c9b07dace).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_PutAudioStreamDataNoCopy](https://wiki.libsdl.org/SDL3/SDL_PutAudioStreamDataNoCopy) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\PutAudioStreamPlanarData`](../../docs/core_catalog/bindings/audio.lm2#L59234)

  Добавьте данные в stream с каждым каналом в отдельном array.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_PutAudioStreamPlanarData`](../../docs/core_catalog/bindings/audio.lm2#L59234):**

  ```lm2
  audio\sdl\PutAudioStreamPlanarData(input_stream input_channel_buffers input_num_channels input_num_samples)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эти данные должны соответствовать format/каналам/частоте выборки, указанным в последнем вызове SDL_SetAudioStreamFormat, или format, указанному при создании stream, если он не был изменен.

  Данные будут чередоваться и помещаться в queue. Обратите внимание, что SDL_AudioStream работает только с чередующимися данными, поэтому это просто удобная function для удобной организации queue данных из источников, предоставляющих отдельные array. Эквивалентной function для получения плоских данных не существует.

  array в `channel_buffers` упорядочены так, как они должны чередоваться; первый array будет первой выборкой в ​​чередующихся данных. Любой отдельный array может иметь вид NULL; в этом случае для этого канала будет чередоваться тишина.

  `num_channels` указывает, сколько array содержится в `channel_buffers`. Это можно использовать в качестве меры безопасности для предотвращения переполнения в случае, если format stream изменился где-то еще. Если указано больше каналов, чем текущая спецификация входа, они игнорируются. Если указано меньше каналов, отсутствующие array обрабатываются так, как если бы они были NULL (в эти каналы записывается молчание). Если счетчик равен -1, SDL , предполагается, что счетчик array соответствует текущей входной спецификации.

  Обратите внимание, что `num_samples` — это количество _samples на array_. Это также можно рассматривать как количество _sample frames_, которое должно быть поставлено в queue. Значение 1 со стереомассивами поставит в queue два сэмпла в stream. Это отличается от SDL_PutAudioStreamData, которому нужен размер одного array в byte.

  безопасность потоков: эту function можно безопасно вызывать из любого потока, но если для потока установлен callback, вызывающей стороне может потребоваться дополнительная блокировка.

  с: Эта function доступна с SDL 3.4.0.

  sa: SDL_ClearAudioStream
  са: SDL_FlushAudioStream
  са: SDL_GetAudioStreamData
  са: SDL_GetAudioStreamQueued

  </details>

  **Реализация C:** [SDL_audiocvt.c:980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=ru#line-980)

  Источник: [SDL_audio.h:1534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1534) · [Адаптер LMX: audio.lm2:59222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59222) · [SDL_audio.h:1585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1585) · [Адаптер LMX: audio.lm2:59222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59222)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cf3734dde1dcac4f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_PutAudioStreamPlanarData](https://wiki.libsdl.org/SDL3/SDL_PutAudioStreamPlanarData) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\ResumeAudioDevice`](../../docs/core_catalog/bindings/audio.lm2#L58837)

  Используйте эту function, чтобы возобновить воспроизведение звука на указанном устройстве.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_ResumeAudioDevice`](../../docs/core_catalog/bindings/audio.lm2#L58837):**

  ```lm2
  audio\sdl\ResumeAudioDevice(input_devid)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function возобновляет обработку звука для данного устройства, которое ранее было приостановлено с помощью SDL_PauseAudioDevice(). После отмены паузы любые связанные audio stream начнут воспроизводиться снова, и звук можно будет генерировать.

  В отличие от SDL2, аудиоустройства запускаются в состоянии _unpaused_, поскольку приложение должно привязать stream, прежде чем начнется передача звука. Снятие с паузы устройства, не поставленного на паузу, является законным запретом.

  Физические устройства не могут быть приостановлены или возобновлены, можно только логические устройства, созданные с помощью SDL_OpenAudioDevice().

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_AudioDevicePaused
  са: SDL_PauseAudioDevice

  </details>

  **Реализация C:** [SDL_audio.c:1981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=ru#line-1981)

  Источник: [SDL_audio.h:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-809) · [Адаптер LMX: audio.lm2:58802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58802) · [SDL_audio.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-835) · [Адаптер LMX: audio.lm2:58802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58802)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1f905cf48d0568fa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_ResumeAudioDevice](https://wiki.libsdl.org/SDL3/SDL_ResumeAudioDevice) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\ResumeAudioStreamDevice`](../../docs/core_catalog/bindings/audio.lm2#L59576)

  Используйте эту function, чтобы возобновить воспроизведение звука на аудиоустройстве, связанном с audio stream.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_ResumeAudioStreamDevice`](../../docs/core_catalog/bindings/audio.lm2#L59576):**

  ```lm2
  audio\sdl\ResumeAudioStreamDevice(input_stream)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function возобновляет обработку звука для данного устройства, которая ранее была приостановлена. После отмены паузы любые связанные audio stream начнут воспроизводиться снова, и звук можно будет генерировать.

  SDL_OpenAudioDeviceStream открывает аудиоустройства в состоянии паузы, поэтому этот вызов function необходим для начала воспроизведения звука на таких устройствах.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_PauseAudioStreamDevice

  </details>

  **Реализация C:** [SDL_audio.c:2319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=ru#line-2319)

  Источник: [SDL_audio.h:1748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1748) · [Адаптер LMX: audio.lm2:59533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59533) · [SDL_audio.h:1769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1769) · [Адаптер LMX: audio.lm2:59533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59533)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5f55ccfe80d77aa4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_ResumeAudioStreamDevice](https://wiki.libsdl.org/SDL3/SDL_ResumeAudioStreamDevice) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\SetAudioDeviceGain`](../../docs/core_catalog/bindings/audio.lm2#L59044)

  Измените усиление аудиоустройства.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetAudioDeviceGain`](../../docs/core_catalog/bindings/audio.lm2#L59044):**

  ```lm2
  audio\sdl\SetAudioDeviceGain(input_devid input_gain)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выигрыш устройства – это его объем; большее усиление означает более громкий выходной сигнал, а нулевой коэффициент усиления означает тишину.

  Аудиоустройства по умолчанию имеют коэффициент усиления 1.0f (без изменений на выходе).

  Коэффициент усиления физических устройств может быть не изменен, только логические устройства, и эта function всегда будет возвращать значение false при использовании на физических устройствах. Хотя настройка таким образом нескольких логических устройств одновременно может показаться привлекательной, это позволит приложению или библиотеке вмешиваться в работу другой части изолированных устройств программы.

  Оно применяется вместе с любым усилением для каждого аудиопотока во время воспроизведения на оборудовании и может постоянно меняться для создания различных эффектов. На записывающих устройствах это позволит отрегулировать усиление перед передачей данных в аудиопоток; этот записываемый аудиопоток может затем дополнительно регулировать свое усиление при выводе данных в другое место, если захочет, но это второе усиление не применяется до тех пор, пока данные снова не покинут аудиопоток.

  безопасность потоков: эту function можно безопасно вызывать из любого потока, поскольку во время работы она удерживает mutex, специфичный для потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetAudioDeviceGain

  </details>

  **Реализация C:** [SDL_audio.c:2007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=ru#line-2007)

  Источник: [SDL_audio.h:882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-882) · [Адаптер LMX: audio.lm2:59035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59035) · [SDL_audio.h:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-915) · [Адаптер LMX: audio.lm2:59035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59035)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0482e99e3ca0fdfd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_SetAudioDeviceGain](https://wiki.libsdl.org/SDL3/SDL_SetAudioDeviceGain) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\SetAudioStreamFormat`](../../docs/core_catalog/bindings/audio.lm2#L59356)

  Измените format ввода и вывода audio stream.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetAudioStreamFormat`](../../docs/core_catalog/bindings/audio.lm2#L59356):**

  ```lm2
  audio\sdl\SetAudioStreamFormat(input_stream input_src_spec input_dst_spec)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Будущие вызовы SDL_GetAudioStreamAvailable и SDL_GetAudioStreamData будут отражать новый format, а будущие вызовы SDL_PutAudioStreamData должны предоставлять данные в новых входных format.

  Данные, которые ранее были помещены в очередь в stream, по-прежнему будут обрабатываться в том format, который был текущим на момент их добавления, то есть вы можете поместить конец звукового файла в одном format в stream, изменить format для следующего звукового файла и начать помещать эти новые данные, пока предыдущий звуковой файл все еще находится в очереди, и все будет воспроизводиться правильно.

  Если stream привязан к устройству, то format стороны stream, привязанной к устройству, изменить нельзя (src_spec для записывающих устройств, dst_spec для устройств воспроизведения). Попытки внести изменения на этой стороне будут игнорироваться, но при этом не будет сообщено об ошибке. format другой стороны может быть изменен.

  `src_spec` и `dst_spec` могут быть NULL; спецификация NULL сигнализирует о том, что текущий format для этой стороны stream не следует менять.

  безопасность потоков: эту function можно безопасно вызывать из любого потока, поскольку во время работы она удерживает mutex, специфичный для потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetAudioStreamFormat
  са: SDL_SetAudioStreamFrequencyRatio

  </details>

  **Реализация C:** [SDL_audiocvt.c:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=ru#line-566)

  Источник: [SDL_audio.h:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1131) · [Адаптер LMX: audio.lm2:59346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59346) · [SDL_audio.h:1169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1169) · [Адаптер LMX: audio.lm2:59346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59346)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c557647347f1f774).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_SetAudioStreamFormat](https://wiki.libsdl.org/SDL3/SDL_SetAudioStreamFormat) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\SetAudioStreamFrequencyRatio`](../../docs/core_catalog/bindings/audio.lm2#L59298)

  Измените соотношение частот audio stream.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetAudioStreamFrequencyRatio`](../../docs/core_catalog/bindings/audio.lm2#L59298):**

  ```lm2
  audio\sdl\SetAudioStreamFrequencyRatio(input_stream input_ratio)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Соотношение частот используется для регулировки скорости потребления входных данных. Изменение этого параметра эффективно изменяет скорость и высоту звука. Значение больше 1.0f будет воспроизводить звук быстрее и с более высоким тоном. Значение меньше 1.0f будет воспроизводить звук медленнее и с более низким тоном. 1.0f означает воспроизведение на нормальной скорости.

  Это применяется во время SDL_GetAudioStreamData и может постоянно меняться для создания различных эффектов.

  безопасность потоков: эту function можно безопасно вызывать из любого потока, поскольку во время работы она удерживает mutex, специфичный для потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetAudioStreamFrequencyRatio
  са: SDL_SetAudioStreamFormat

  </details>

  **Реализация C:** [SDL_audiocvt.c:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=ru#line-732)

  Источник: [SDL_audio.h:1187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1187) · [Адаптер LMX: audio.lm2:59289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59289) · [SDL_audio.h:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1213) · [Адаптер LMX: audio.lm2:59289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59289)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ab065bda74c7396a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_SetAudioStreamFrequencyRatio](https://wiki.libsdl.org/SDL3/SDL_SetAudioStreamFrequencyRatio) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\SetAudioStreamGain`](../../docs/core_catalog/bindings/audio.lm2#L59285)

  Измените усиление audio stream.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetAudioStreamGain`](../../docs/core_catalog/bindings/audio.lm2#L59285):**

  ```lm2
  audio\sdl\SetAudioStreamGain(input_stream input_gain)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Прирост stream — это его объем; большее усиление означает более громкий выходной сигнал, а нулевой коэффициент усиления означает тишину.

  По умолчанию audio stream имеют коэффициент усиления 1.0f (без изменений на выходе).

  Это применяется во время SDL_GetAudioStreamData и может постоянно меняться для создания различных эффектов.

  безопасность потоков: эту function можно безопасно вызывать из любого потока, поскольку во время работы она удерживает mutex, специфичный для потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetAudioStreamGain

  </details>

  **Реализация C:** [SDL_audiocvt.c:769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=ru#line-769)

  Источник: [SDL_audio.h:1236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1236) · [Адаптер LMX: audio.lm2:59276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59276) · [SDL_audio.h:1259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1259) · [Адаптер LMX: audio.lm2:59276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59276)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3106aed11eff7c6f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_SetAudioStreamGain](https://wiki.libsdl.org/SDL3/SDL_SetAudioStreamGain) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\SetAudioStreamGetCallback`](../../docs/core_catalog/bindings/audio.lm2#L59182)

  Установите callback, который запускается при запросе данных из audio stream.

  **Результат:** true в случае успеха или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации. Это не удается, только если `stream` равен NULL.

  **Форма вызова [`SDL_SetAudioStreamGetCallback`](../../docs/core_catalog/bindings/audio.lm2#L59182):**

  ```lm2
  audio\sdl\SetAudioStreamGetCallback(input_stream input_callback input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Этот callback называется _before_. Данные получаются из stream, что дает callback возможность добавить больше по требованию.

  callback может (необязательно) вызвать SDL_PutAudioStreamData(), чтобы добавить больше звука в stream во время этого вызова; при необходимости запрос, вызвавший этот callback, немедленно получит новые данные.

  argument callback `additional_amount` примерно определяет, сколько byte данных _unconverted_ (во входном format stream) необходимо вызывающей стороне, хотя в целях безопасности это значение может быть немного завышено. При этом учитывается, сколько уже находится в stream, и запрашивается только дополнительная информация, необходимая для обработки запроса. Это означает, что callback может запрашиваться для нулевых byte и разной суммы при каждом вызове.

  callback не требуется для предоставления точных сумм; разрешено давать слишком много, слишком мало или не давать вообще. Вызывающий абонент получит то, что доступно, в пределах запрошенной суммы, независимо от результата callback.

  Очистка или очистка audio stream не вызывает этот callback.

  Эта function получает lock stream, что означает, что любой существующий callback (get или put) завершится до установки нового callback.

  Установка function NULL отключает callback.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetAudioStreamPutCallback

  </details>

  **Реализация C:** [SDL_audiocvt.c:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=ru#line-490)

  Источник: [SDL_audio.h:1892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1892) · [Адаптер LMX: audio.lm2:59170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59170) · [SDL_audio.h:1936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1936) · [Адаптер LMX: audio.lm2:59170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59170)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2aacd38e8765af62).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_SetAudioStreamGetCallback](https://wiki.libsdl.org/SDL3/SDL_SetAudioStreamGetCallback) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\SetAudioStreamInputChannelMap`](../../docs/core_catalog/bindings/audio.lm2#L59208)

  Установите текущую карту входных каналов audio stream.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetAudioStreamInputChannelMap`](../../docs/core_catalog/bindings/audio.lm2#L59208):**

  ```lm2
  audio\sdl\SetAudioStreamInputChannelMap(input_stream input_chmap input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Карты каналов не являются обязательными; большинству вещей они не нужны, вместо этого данные передаются в [порядке, который ожидает SDL](CategoryAudio#channel-layouts).

  Карта входных каналов изменяет порядок данных, которые добавляются в stream через SDL_PutAudioStreamData. Будущие вызовы SDL_PutAudioStreamData должны предоставлять данные в новом порядке каналов.

  Каждый элемент array представляет входной канал, а его значение — это канал, на который его следует переназначить. Чтобы поменять местами левое и правое значения стереосигнала, вам понадобится array `{ 1, 0 }`. Разрешено переназначать несколько каналов на одно и то же, поэтому `{ 1, 1 }` будет дублировать правильный канал на оба канала стереосигнала. Элемент в карте каналов, которому присвоено значение -1 вместо действительного канала, отключит этот канал, установив для него значение тишины.

  Вы не можете изменить количество каналов через карту каналов, просто измените их порядок/отключите звук.

  Данные, которые ранее были помещены в очередь в stream, по-прежнему будут обрабатываться в том порядке, который был текущим на момент их добавления, то есть вы можете поместить конец звукового файла в один порядок в stream, изменить порядок для следующего звукового файла и начать помещать эти новые данные, пока предыдущий звуковой файл все еще находится в очереди, и все по-прежнему будет воспроизводиться правильно.

  По умолчанию для audio stream переназначение не применяется. Передача карты каналов NULL разрешена и отключает переназначение.

  SDL скопирует карту каналов; вызывающему объекту не нужно сохранять этот array после этого вызова.

  Если `count` не равен текущему количеству каналов в format audio stream, это не удастся. Это мера безопасности, позволяющая убедиться, что race condition не изменило format, пока этот вызов устанавливает карту канала.

  В отличие от попыток изменить format stream, карту входных каналов stream, привязанного к записывающему устройству, можно изменить в любое время; любой
  данные, добавленные в stream с устройства после этого вызова, будут иметь новое сопоставление, но ранее добавленные данные по-прежнему будут иметь предыдущее сопоставление.

  безопасность потоков: эту function можно безопасно вызывать из любого потока, поскольку во время работы она удерживает mutex, специфичный для потока. Однако не меняйте format потока, чтобы одновременно иметь разное количество каналов из разных потоков!

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetAudioStreamOutputChannelMap

  </details>

  **Реализация C:** [SDL_audiocvt.c:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=ru#line-672)

  Источник: [SDL_audio.h:1309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1309) · [Адаптер LMX: audio.lm2:59197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59197) · [SDL_audio.h:1367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1367) · [Адаптер LMX: audio.lm2:59197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59197)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c4e263c1ff0f975d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_SetAudioStreamInputChannelMap](https://wiki.libsdl.org/SDL3/SDL_SetAudioStreamInputChannelMap) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\SetAudioStreamOutputChannelMap`](../../docs/core_catalog/bindings/audio.lm2#L59217)

  Установите текущую карту выходных каналов audio stream.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetAudioStreamOutputChannelMap`](../../docs/core_catalog/bindings/audio.lm2#L59217):**

  ```lm2
  audio\sdl\SetAudioStreamOutputChannelMap(input_stream input_chmap input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Карты каналов не являются обязательными; большинству вещей они не нужны, вместо этого данные передаются в [порядке, который ожидает SDL](CategoryAudio#channel-layouts).

  Карта выходных каналов переупорядочивает данные, выходящие из stream через SDL_GetAudioStreamData.

  Каждый элемент array представляет входной канал, а его значение — это канал, на который его следует переназначить. Чтобы поменять местами левое и правое значения стереосигнала, вам потребуется array `{ 1, 0 }`. Разрешено переназначать несколько каналов на одно и то же, поэтому `{ 1, 1 }` будет дублировать правильный канал на оба канала стереосигнала. Элемент в карте каналов, которому присвоено значение -1 вместо действительного канала, отключит этот канал, установив для него значение тишины.

  Вы не можете изменить количество каналов через карту каналов, просто измените их порядок/отключите звук.

  Карту выходного канала можно изменить в любое время, поскольку переназначение выхода применяется во время SDL_GetAudioStreamData.

  По умолчанию для audio stream переназначение не применяется. Передача карты каналов NULL разрешена и отключает переназначение.

  SDL скопирует карту каналов; вызывающему объекту не нужно сохранять этот array после этого вызова.

  Если `count` не равен текущему количеству каналов в format audio stream, это не удастся. Это мера безопасности, позволяющая убедиться, что race condition не изменило format, пока этот вызов устанавливает карту канала.

  В отличие от попыток изменить format stream, карту выходного канала stream, привязанного к записывающему устройству, можно изменить в любое время; любые данные, добавленные в stream после этого вызова, будут иметь новое сопоставление, но ранее добавленные данные по-прежнему будут иметь предыдущее сопоставление. Если карта каналов не соответствует схеме каналов оборудования, SDL преобразует данные перед подачей их на устройство для воспроизведения.

  безопасность потоков: эту function можно безопасно вызывать из любого потока, поскольку во время работы она удерживает mutex, специфичный для потока. Однако не меняйте format потока, чтобы одновременно иметь разное количество каналов из разных потоков!

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetAudioStreamInputChannelMap

  </details>

  **Реализация C:** [SDL_audiocvt.c:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=ru#line-677)

  Источник: [SDL_audio.h:1369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1369) · [Адаптер LMX: audio.lm2:59197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59197) · [SDL_audio.h:1425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1425) · [Адаптер LMX: audio.lm2:59197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59197)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_59f41c6aaa72e909).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_SetAudioStreamOutputChannelMap](https://wiki.libsdl.org/SDL3/SDL_SetAudioStreamOutputChannelMap) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\SetAudioStreamPutCallback`](../../docs/core_catalog/bindings/audio.lm2#L59192)

  Установите callback, который запускается при добавлении данных в audio stream.

  **Результат:** true в случае успеха или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации. Это не удается, только если `stream` равен NULL.

  **Форма вызова [`SDL_SetAudioStreamPutCallback`](../../docs/core_catalog/bindings/audio.lm2#L59192):**

  ```lm2
  audio\sdl\SetAudioStreamPutCallback(input_stream input_callback input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Этот callback называется _after_. Данные добавляются в stream, давая callback возможность получить их немедленно.

  callback может (необязательно) вызвать SDL_GetAudioStreamData() для получения звука из stream во время этого вызова.

  argument callback `additional_amount` определяет, сколько byte данных _converted_ (в выходном format stream) было предоставлено вызывающей стороной, хотя это значение может быть немного занижено в целях безопасности. Это значение может быть меньше, чем то, что доступно в stream в данный момент, если данные уже были там, и может быть меньше, чем то, что предоставил вызывающий объект, если stream необходимо сохранить buffer для помощи в повторной выборке. Это означает, что callback может предоставляться с нулевыми byte и разной суммой при каждом вызове.

  callback может вызвать SDL_GetAudioStreamAvailable, чтобы увидеть общую сумму, доступную в данный момент для чтения из stream, вместо суммы, предоставленной текущим вызовом.

  callback не требуется для получения всех данных. Разрешено читать меньше или не читать вообще. Все, что не прочитано сейчас, просто остается в stream для последующего доступа.

  Очистка или очистка audio stream не вызывает этот callback.

  Эта function получает lock stream, что означает, что любой существующий callback (get или put) завершится до установки нового callback.

  Установка function NULL отключает callback.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetAudioStreamGetCallback

  </details>

  **Реализация C:** [SDL_audiocvt.c:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=ru#line-503)

  Источник: [SDL_audio.h:1938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1938) · [Адаптер LMX: audio.lm2:59170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59170) · [SDL_audio.h:1985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1985) · [Адаптер LMX: audio.lm2:59170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59170)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4d7d37dc7545ff50).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_SetAudioStreamPutCallback](https://wiki.libsdl.org/SDL3/SDL_SetAudioStreamPutCallback) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\UnbindAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L59598)

  Отсоедините один audio stream от его аудиоустройства.

  **Форма вызова [`SDL_UnbindAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L59598):**

  ```lm2
  audio\sdl\UnbindAudioStream(input_stream)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это удобная function, эквивалентная вызову `SDL_UnbindAudioStreams(&stream, 1)`.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_BindAudioStream

  </details>

  **Реализация C:** [SDL_audio.c:2217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=ru#line-2217)

  Источник: [SDL_audio.h:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1020) · [Адаптер LMX: audio.lm2:59587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59587) · [SDL_audio.h:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1034) · [Адаптер LMX: audio.lm2:59587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59587)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_00bc02382f02ca02).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_UnbindAudioStream](https://wiki.libsdl.org/SDL3/SDL_UnbindAudioStream) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\UnbindAudioStreams`](../../docs/core_catalog/bindings/audio.lm2#L59310)

  Отвязать список audio stream от своих аудиоустройств.

  **Форма вызова [`SDL_UnbindAudioStreams`](../../docs/core_catalog/bindings/audio.lm2#L59310):**

  ```lm2
  audio\sdl\UnbindAudioStreams(input_streams input_num_streams)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Непривязанные stream не обязательно должны находиться на одном устройстве. Все stream на одном устройстве будут отключены атомарно (данные перестанут проходить через все несвязанные stream на одном устройстве одновременно).

  Отмена привязки stream, не привязанного к устройству, является недопустимой операцией.

  !!! FIXME: это и BindAudioStreams — кошмар mutex.  :/

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_BindAudioStreams

  </details>

  **Реализация C:** [SDL_audio.c:2146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=ru#line-2146)

  Источник: [SDL_audio.c:2145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=ru#line-2145) · [SDL_audio.h:999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-999) · [Адаптер LMX: audio.lm2:59303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59303)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5fc10651f364f9d8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_UnbindAudioStreams](https://wiki.libsdl.org/SDL3/SDL_UnbindAudioStreams) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\UnlockAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L59583)

  Разблокируйте audio stream для последовательного доступа.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_UnlockAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L59583):**

  ```lm2
  audio\sdl\UnlockAudioStream(input_stream)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это разблокирует audio stream после вызова SDL_LockAudioStream.

  безопасность thread: вам следует вызывать это только из того же thread, который ранее вызывал SDL_LockAudioStream.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_LockAudioStream

  </details>

  **Реализация C:** [SDL_audiocvt.c:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=ru#line-526)

  Источник: [SDL_audio.h:1830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1830) · [Адаптер LMX: audio.lm2:59533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59533) · [SDL_audio.h:1846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-1846) · [Адаптер LMX: audio.lm2:59533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59533)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7498fb40e7480943).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_UnlockAudioStream](https://wiki.libsdl.org/SDL3/SDL_UnlockAudioStream) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\ma_device_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41255)

  Инициализирует конфигурацию устройства с настройками по умолчанию.

  **Фрагмент исходного примера:**

  ```c
  if (ma_encoder_init_file(argv[1], &encoderConfig, &encoder) != MA_SUCCESS) {
      printf("Failed to initialize output file.\n");
      return -1;
  }

  deviceConfig = ma_device_config_init(ma_device_type_capture);
  deviceConfig.capture.format   = encoder.config.format;
  deviceConfig.capture.channels = encoder.config.channels;
  deviceConfig.sampleRate       = encoder.config.sampleRate;
  deviceConfig.dataCallback     = data_callback;
  deviceConfig.pUserData        = &encoder;

  result = ma_device_init(NULL, &deviceConfig, &device);
  ```

  Выберите устройство записи и имя для выходного файла WAV. Лицензия примера — Unlicense OR MIT-0.

  **Форма вызова [`ma_device_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41255):**

  ```lm2
  audio\miniaudio\ma_device_config_init(input_deviceType)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter
  ---------- deviceType (in)
  type устройства, для которого инициализируется эта конфигурация. Должно быть установлено одно из следующих значений:

  |-------------------------|
  | type устройства |
  |-------------------------|
  | ma_device_type_playback |
  | ma_device_type_capture  |
  | ma_device_type_duplex   |
  | ma_device_type_loopback |
  |-------------------------|

  return value
  ------------ Новый object конфигурации устройства с настройками по умолчанию. Обычно вам потребуется изменить конфигурацию после возврата этой function. См. примечания.

  Безопасность thread
  ------------- Безопасно.

  Безопасность callback
  --------------- Безопасно, но не пытайтесь инициализировать устройство в callback.

  Примечания
  ------- Возвращенная конфигурация будет инициализирована значениями по умолчанию. Обычно перед инициализацией устройства вам потребуется настроить несколько переменных. См. пример 1 для типичной конфигурации, которая устанавливает format выборки, количество каналов, частоту выборки, callback данных и пользовательские данные. Обычно это вещи, которые вы захотите изменить перед инициализацией устройства.

  Подробную информацию о конкретных parameter конфигурации см. в `ma_device_init()`.

  Пример 1 — простая конфигурация
  -------------------------------- В приведенном ниже примере показано, что программа обычно хочет настроить как минимум для каждого устройства. Обратите внимание, что сначала вызывается `ma_device_config_init()`, а затем непосредственно изменяется возвращаемый object. Это важно, поскольку гарантирует, что ваша программа продолжит работать при добавлении новых parameter конфигурации в structure `ma_device_config`.

  ```c
  ma_device_config config = ma_device_config_init(ma_device_type_playback);
  config.playback.format   = ma_format_f32;
  config.playback.channels = 2;
  config.sampleRate        = 48000;
  config.dataCallback      = ma_data_callback;
  config.pUserData         = pMyUserData;
  ```

  См. также
  -------- ma_device_init()
  ma_device_init_ex()

  </details>

  **Реализация в заголовке:** [miniaudio.h:43782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-43782) · [Адаптер LMX: audio.lm2:41248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41248)

  Источник: [miniaudio.h:8555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-8555) · [Адаптер LMX: audio.lm2:41248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41248) · [miniaudio.h:8619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-8619) · [Адаптер LMX: audio.lm2:41248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41248)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_43db07900b25f719).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_get_context`](../../docs/core_catalog/bindings/audio.lm2#L54231)

  Получает pointer на context, которому принадлежит данное устройство.

  **Форма вызова [`ma_device_get_context`](../../docs/core_catalog/bindings/audio.lm2#L54231):**

  ```lm2
  audio\miniaudio\ma_device_get_context(input_pDevice)
  ```

  **Реализация в заголовке:** [miniaudio.h:44367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44367) · [Адаптер LMX: audio.lm2:54224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54224)

  Источник: [miniaudio.h:9047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9047) · [Адаптер LMX: audio.lm2:54224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54224) · [miniaudio.h:9050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9050) · [Адаптер LMX: audio.lm2:54224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54224)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_98c66b934f7b05f4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_get_info`](../../docs/core_catalog/bindings/audio.lm2#L48045)

  Получает информацию об устройстве.

  **Форма вызова [`ma_device_get_info`](../../docs/core_catalog/bindings/audio.lm2#L48045):**

  ```lm2
  audio\miniaudio\ma_device_get_info(input_pDevice input_type input_pDeviceInfo)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter
  ---------- pDevice (in)
  A pointer на устройство, информация о котором извлекается.

  type (in) type устройства. Этот parameter необходим для дуплексных устройств. При получении информации об устройстве вы делаете это для отдельного устройства воспроизведения или захвата.

  pDeviceInfo (out)
  A pointer на `ma_device_info`, который получит информацию об устройстве.

  return value
  ------------ MA_SUCCESS в случае успеха; в противном случае любой другой error code.

  Безопасность thread
  ------------- Небезопасно. Это следует считать небезопасным, поскольку он может вызывать серверную часть, которая может быть, а может и не быть безопасной.

  Безопасность callback
  --------------- Небезопасно. Вам следует избегать вызова этого в callback данных, поскольку он может вызвать серверную часть, что может быть или не быть безопасным.

  </details>

  **Реализация в заголовке:** [miniaudio.h:44381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44381) · [Адаптер LMX: audio.lm2:48033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48033)

  Источник: [miniaudio.h:9058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9058) · [Адаптер LMX: audio.lm2:48033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48033) · [miniaudio.h:9091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9091) · [Адаптер LMX: audio.lm2:48033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48033)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6fb6d921517d5e48).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_get_log`](../../docs/core_catalog/bindings/audio.lm2#L54242)

  Вспомогательная function для получения object журнала, связанного с context, которому принадлежит это устройство.

  **Форма вызова [`ma_device_get_log`](../../docs/core_catalog/bindings/audio.lm2#L54242):**

  ```lm2
  audio\miniaudio\ma_device_get_log(input_pDevice)
  ```

  **Реализация в заголовке:** [miniaudio.h:44376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44376) · [Адаптер LMX: audio.lm2:54235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54235)

  Источник: [miniaudio.h:9052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9052) · [Адаптер LMX: audio.lm2:54235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54235) · [miniaudio.h:9055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9055) · [Адаптер LMX: audio.lm2:54235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54235)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_bee53da4dfd33992).

  **По теме:** [DevDocs: log (связанная операция C)](https://devdocs.io/c/numeric/math/log) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_get_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L48092)

  Получает основной коэффициент объема для устройства.

  **Форма вызова [`ma_device_get_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L48092):**

  ```lm2
  audio\miniaudio\ma_device_get_master_volume(input_pDevice input_pVolume)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter
  ---------- pDevice (in)
  A pointer на устройство, коэффициент объема которого извлекается.

  pVolume (in)
  A pointer на переменную, которая получит коэффициент объема. return value будет находиться в диапазоне [0, 1].

  Return Value
  ------------ MA_SUCCESS в случае успеха.
  MA_INVALID_ARGS, если pDevice — это NULL.
  MA_INVALID_ARGS , если pVolume — это NULL.

  Безопасность thread
  ------------- Безопасно. Это простое извлечение участников.

  Безопасность callback
  --------------- Безопасно.

  Примечания
  ------- В случае возникновения ошибки `*pVolume` будет установлен на 0.

  См. также
  -------- ma_device_set_master_volume()
  ma_device_set_master_volume_gain_db()
  ma_device_get_master_volume_gain_db()

  </details>

  **Реализация в заголовке:** [miniaudio.h:44631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44631) · [Адаптер LMX: audio.lm2:48083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48083)

  Источник: [miniaudio.h:9422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9422) · [Адаптер LMX: audio.lm2:48083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48083) · [miniaudio.h:9463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9463) · [Адаптер LMX: audio.lm2:48083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48083)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a5676c87f48cec7b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_get_master_volume_db`](../../docs/core_catalog/bindings/audio.lm2#L48079)

  Получает общее усиление в децибелах.

  **Форма вызова [`ma_device_get_master_volume_db`](../../docs/core_catalog/bindings/audio.lm2#L48079):**

  ```lm2
  audio\miniaudio\ma_device_get_master_volume_db(input_pDevice input_pGainDB)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter
  ---------- pDevice (in)
  A pointer на устройство, коэффициент усиления которого извлекается.

  pGainDB (in)
  A pointer на переменную, которая будет получать усиление в децибелах. return value будет <= 0.

  return value
  ------------ MA_SUCCESS в случае успеха.
  MA_INVALID_ARGS, если pDevice — это NULL.
  MA_INVALID_ARGS , если pGainDB — это NULL.

  Безопасность thread
  ------------- Безопасно. Это простое извлечение участников.

  Безопасность callback
  --------------- Безопасно.

  Примечания
  ------- В случае возникновения ошибки `*pGainDB` будет установлен на 0.

  См. также
  -------- ma_device_set_master_volume_db()
  ma_device_set_master_volume()
  ma_device_get_master_volume()

  </details>

  **Реализация в заголовке:** [miniaudio.h:44656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44656) · [Адаптер LMX: audio.lm2:48070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48070)

  Источник: [miniaudio.h:9512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9512) · [Адаптер LMX: audio.lm2:48070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48070) · [miniaudio.h:9553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9553) · [Адаптер LMX: audio.lm2:48070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48070)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9ee1f6f91f4b35d0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_get_name`](../../docs/core_catalog/bindings/audio.lm2#L48009)

  Получает имя устройства.

  **Форма вызова [`ma_device_get_name`](../../docs/core_catalog/bindings/audio.lm2#L48009):**

  ```lm2
  audio\miniaudio\ma_device_get_name(input_pDevice input_type input_pName input_nameCap input_pLengthNotIncludingNullTerminator)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter
  ---------- pDevice (in)
  A pointer на устройство, информация о котором извлекается.

  type (in) type устройства. Этот parameter необходим для дуплексных устройств. При получении информации об устройстве вы делаете это для отдельного устройства воспроизведения или захвата.

  pName (out)
  A pointer на buffer, который получит имя.

  nameCap (in)
  Емкость output buffer, включая место для нулевого терминатора.

  pLengthNotIncludingNullTerminator (выходной, необязательный) pointer на переменную, которая получит длину имени, не включая нулевой терминатор.

  return value
  ------------ MA_SUCCESS в случае успеха; в противном случае любой другой error code.

  Безопасность thread
  ------------- Небезопасно. Это следует считать небезопасным, поскольку он может вызывать серверную часть, которая может быть, а может и не быть безопасной.

  Безопасность callback
  --------------- Небезопасно. Вам следует избегать вызова этого метода в callback данных, поскольку он может вызвать серверную часть, что может быть или не быть безопасным.

  Примечания
  ------- Если имя не полностью помещается в output buffer, оно будет обрезано. Вы можете передать NULL в `pName`, если хотите сначала получить длину имени с целью memory allocation output buffer. Выделение buffer размером `MA_MAX_DEVICE_NAME_LENGTH + 1` должно быть достаточным для большинства случаев и позволит избежать необходимости неэффективного вызова этой function дважды.

  Это реализовано в терминах `ma_device_get_info()`.

  </details>

  **Реализация в заголовке:** [miniaudio.h:44417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44417) · [Адаптер LMX: audio.lm2:47993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47993)

  Источник: [miniaudio.h:9094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9094) · [Адаптер LMX: audio.lm2:47993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47993) · [miniaudio.h:9144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9144) · [Адаптер LMX: audio.lm2:47993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47993)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_af89ab1c2928c463).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_get_state`](../../docs/core_catalog/bindings/audio.lm2#L53063)

  Получает состояние устройства.

  **Форма вызова [`ma_device_get_state`](../../docs/core_catalog/bindings/audio.lm2#L53063):**

  ```lm2
  audio\miniaudio\ma_device_get_state(input_pDevice)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter
  ---------- pDevice (in)
  A pointer на устройство, состояние которого извлекается.

  return value
  ------------ Текущее состояние устройства. return value будет одним из следующих:

  +-------------------------------+--------------------------------------------------------------+
  | ma_device_state_uninitialized | Возвращается только в том случае, если устройство находится в процессе инициализации.      |
  +-------------------------------+--------------------------------------------------------------+
  | ma_device_state_stopped | Устройство остановлено. Исходное состояние устройства после инициализации. |
  +-------------------------------+--------------------------------------------------------------+
  | ma_device_state_started | Устройство запустилось и запрашивает и/или доставляет аудиоданные.              |
  +-------------------------------+--------------------------------------------------------------+
  | ma_device_state_starting | Устройство находится в процессе запуска.                                    |
  +-------------------------------+--------------------------------------------------------------+
  | ma_device_state_stopping | Устройство находится в процессе остановки.                                    |
  +-------------------------------+--------------------------------------------------------------+

  Безопасность thread
  ------------- Безопасно. Это реализовано как простой аксессор. Обратите внимание: если устройство запускается или останавливается одновременно с вызовом этой function, существует вероятность того, что return value может быть не синхронизировано. См. примечания.

  Безопасность callback
  --------------- Безопасно. Это реализовано как простой аксессор.

  Примечания
  ------- Общий порядок состояния устройств выглядит следующим образом:

  ```
  ma_device_init()  -> ma_device_state_uninitialized -> ma_device_state_stopped
  ma_device_start() -> ma_device_state_starting      -> ma_device_state_started
  ma_device_stop()  -> ma_device_state_stopping      -> ma_device_state_stopped
  ```

  Когда состояние устройства изменяется с помощью `ma_device_start()` или `ma_device_stop()` одновременно с вызовом этой function,
  значение, возвращаемое этой function, потенциально может быть не синхронизировано. Если это важно для вашей программы, вам необходимо реализовать собственную синхронизацию.

  </details>

  **Реализация в заголовке:** [miniaudio.h:44607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44607) · [Адаптер LMX: audio.lm2:53057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53057)

  Источник: [miniaudio.h:9270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9270) · [Адаптер LMX: audio.lm2:53057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53057) · [miniaudio.h:9322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9322) · [Адаптер LMX: audio.lm2:53057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53057)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_712895690acd6a43).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_handle_backend_data_callback`](../../docs/core_catalog/bindings/audio.lm2#L48065)

  Вызывается из callback данных асинхронных серверных частей, чтобы позволить miniaudio обработать данные и запустить callback данных miniaudio.

  **Форма вызова [`ma_device_handle_backend_data_callback`](../../docs/core_catalog/bindings/audio.lm2#L48065):**

  ```lm2
  audio\miniaudio\ma_device_handle_backend_data_callback(input_pDevice input_pOutput input_pInput input_frameCount)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter
  ---------- pDevice (in)
  A pointer на устройство, которое обрабатывает callback данных.

  pOutput (out)
  A pointer на buffer, который будет принимать выходные данные frame PCM. На устройстве воспроизведения это не должно быть NULL. На дуплексном устройстве это может быть NULL, и в этом случае pInput не должен быть pointer NULL.

  pInput (in)
  A на buffer, содержащий входные данные frame PCM. На устройстве захвата это не должно быть NULL. На дуплексном устройстве это может быть NULL, и в этом случае `pOutput` не должно быть NULL.

  frameCount (in)
  Количество обрабатываемых frame.

  return value
  ------------ MA_SUCCESS в случае успеха; в противном случае любой другой код результата.

  Безопасность thread
  ------------- Эту function следует вызывать только из callback внутренних данных серверной части. Безопасно вызывать это одновременно между устройством воспроизведения и захватом в дуплексных настройках.

  Безопасность callback
  --------------- Не вызывайте это из callback миниаудиоданных. Его следует вызывать только из внутреннего callback данных серверной части.

  Примечания
  ------- Если оба `pOutput` и `pInput` равны NULL, будет возвращена ошибка. В дуплексных сценариях `pOutput` и `pInput` могут быть отличными от NULL, и в этом случае `pInput` будет обработан первым, а затем `pOutput`.

  Если вы реализуете собственный бэкэнд, и этот бэкэнд использует callback для доставки данных, вам нужно будет вызвать его изнутри этого callback.

  </details>

  **Реализация в заголовке:** [miniaudio.h:44677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44677) · [Адаптер LMX: audio.lm2:48050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48050)

  Источник: [miniaudio.h:9556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9556) · [Адаптер LMX: audio.lm2:48050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48050) · [miniaudio.h:9601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9601) · [Адаптер LMX: audio.lm2:48050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48050)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_0fa2b516b81f75ac).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_id_equal`](../../docs/core_catalog/bindings/audio.lm2#L53076)

  **Форма вызова [`ma_device_id_equal`](../../docs/core_catalog/bindings/audio.lm2#L53076):**

  ```lm2
  audio\miniaudio\ma_device_id_equal(input_pA input_pB)
  ```

  **Реализация в заголовке:** [miniaudio.h:43332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-43332) · [Адаптер LMX: audio.lm2:53068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53068)

  Источник: [miniaudio.h:7072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-7072) · [Адаптер LMX: audio.lm2:53068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53068) · [miniaudio.h:43332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-43332) · [Адаптер LMX: audio.lm2:53068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53068)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_78286d8443fa0aef).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_init`](../../docs/core_catalog/bindings/audio.lm2#L47396)

  Инициализирует устройство.

  **Фрагмент исходного примера:**

  ```c
  deviceConfig.capture.channels = encoder.config.channels;
  deviceConfig.sampleRate       = encoder.config.sampleRate;
  deviceConfig.dataCallback     = data_callback;
  deviceConfig.pUserData        = &encoder;

  result = ma_device_init(NULL, &deviceConfig, &device);
  if (result != MA_SUCCESS) {
      printf("Failed to initialize capture device.\n");
      return -2;
  }

  result = ma_device_start(&device);
  if (result != MA_SUCCESS) {
  ```

  Выберите устройство записи и имя для выходного файла WAV. Лицензия примера — Unlicense OR MIT-0.

  **Форма вызова [`ma_device_init`](../../docs/core_catalog/bindings/audio.lm2#L47396):**

  ```lm2
  audio\miniaudio\ma_device_init(input_pContext input_pConfig input_pDevice)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устройство представляет собой физическое аудиоустройство. Идея заключается в том, что вы отправляете или получаете аудиоданные с устройства, чтобы воспроизвести их через динамик или записать с микрофона. Следует ли вам отправлять или получать данные с устройства (или и то, и другое) зависит от type инициализируемого вами устройства: устройства воспроизведения, захвата, полнодуплексного режима или обратной связи. (Обратите внимание, что режим обратной связи поддерживается только на некоторых серверных модулях.) Отправка и получение аудиоданных на устройство и обратно осуществляется посредством callback, который запускается miniaudio через периодические интервалы времени.

  Частота доставки данных на устройство и обратно зависит от размера его периода. Размер периода можно определить в frame PCM или в миллисекундах, в зависимости от того, что удобнее. Вообще говоря, чем меньше период, тем ниже задержка за счет более высокого использования CPU и повышенного риска сбоев из-за более частых и детальных интервалов доставки данных.

  Размер периода будет зависеть от ваших требований, но настройки miniaudio по умолчанию подходят для большинства сценариев. Если вы создаете игру, вам следует оставить его довольно маленьким, тогда как если вы создаете простой медиаплеер, вы можете сделать его больше. Обратите внимание, что размер периода, который вы запрашиваете, на самом деле является лишь подсказкой: miniaudio сообщит серверной части, что вы хотите, но в конечном итоге серверная часть несет ответственность за то, что она вам дает.

  Вы не можете рассчитывать на то, что получите именно то, о чем просите.

  При доставке данных на устройство и обратно вам необходимо убедиться, что они имеют правильный format, который вы можете установить в конфигурации устройства. Вы просто устанавливаете format, который хотите использовать, и miniaudio самостоятельно выполнит за вас все необходимые преобразования. При доставке данных в callback и обратно вы можете предположить, что format такой же, как тот, который вы запрашивали при инициализации устройства. См. «Примечания» для получения более подробной информации о конвейере преобразования данных miniaudio.

  parameter
  ---------- pContext (в, необязательно) pointer на context, которому принадлежит устройство. Это значение может быть нулевым, и в этом случае внутри него создается context по умолчанию.

  pConfig (in)
  A pointer на конфигурацию устройства. Не может быть нулевым. Подробности смотрите в примечаниях.

  pDevice (out)
  A pointer на инициализируемый object устройства.

  return value
  ------------ MA_SUCCESS в случае успеха; в противном случае любой другой error code.

  Безопасность потоков
  ------------- Небезопасно. Небезопасно вызывать эту function одновременно для разных устройств, поскольку некоторые серверные части зависят от глобального состояния и изменяют его. То же самое относится и к вызову одновременно с `ma_device_uninit()`.

  Безопасность callback
  --------------- Небезопасно. Небезопасно вызывать это внутри любого callback.

  Примечания
  ------- Установка `pContext` в NULL приведет к тому, что miniaudio создаст внутренний context по умолчанию и эквивалентно передаче context, инициализированного следующим образом:

  ```c
  ma_context_init(NULL, 0, NULL, &context);
  ```

  Не устанавливайте для `pContext` значение NULL, если вам нужно открыть несколько устройств. Однако вы можете использовать NULL при инициализации первого устройства, а затем использовать device.pContext для инициализации других устройств.

  Устройство можно настроить с помощью argument `pConfig`. object конфигурации инициализируется с помощью `ma_device_config_init()`. Индивидуальные настройки конфигурации можно затем установить непосредственно на конструкции. Ниже приведены member object `ma_device_config`.

  deviceType Должно быть `ma_device_type_playback`, `ma_device_type_capture`, `ma_device_type_duplex`  или `ma_device_type_loopback`.

  sampleRate
   Частота дискретизации в герцах. Наиболее распространенные частоты дискретизации — 48000 и 44100. Если установить для этого parameter значение 0, будет использоваться собственная частота дискретизации устройства.

  periodSizeInFrames Желаемый размер точки в frame PCM. Если это 0, `periodSizeInMilliseconds` , то вместо него будет использоваться. Если оба значения 0, размер buffer по умолчанию будет использоваться в зависимости от выбранного профиля производительности. Это значение влияет на задержку. Подробности см. ниже.

  periodSizeInMilliseconds Желаемый размер периода в миллисекундах. Если это 0, `periodSizeInFrames` , то вместо него будет использоваться. Если оба значения 0, размер buffer по умолчанию будет использоваться в зависимости от выбранного профиля производительности. Значение влияет на задержку. Подробности см. ниже.

  периоды Количество периодов, составляющих весь buffer устройства. Общий размер buffer равен `periodSizeInFrames` или `periodSizeInMilliseconds`, умноженному на это значение. Это всего лишь подсказка, поскольку именно бэкэнды будут в конечном итоге решать, как будут настроены ваши месячные.

  performanceProfile Подсказка miniaudio относительно требований к производительности вашей программы. Может быть `ma_performance_profile_low_latency` (по умолчанию) или `ma_performance_profile_conservative`. В основном это влияет на размер buffer по умолчанию, и обычно его можно оставить со значением по умолчанию.

  noPreSilencedOutputBuffer Если установлено значение true, содержимое output buffer, передаваемое в callback данных, останется неопределенным. Если установлено значение false (по умолчанию), содержимое output buffer будет очищено до нуля. Вы можете использовать это, чтобы избежать накладных расходов на обнуление buffer, если вы можете гарантировать, что ваш callback данных будет записывать каждую выборку в output buffer, или если вы выполняете собственную очистку.

  noClip Если установлено значение true, содержимое output buffer после возврата остается в покое, и решение об обрезке или нет остается на усмотрение самого бэкэнда. Если установлено значение false (по умолчанию), содержимое output buffer, переданное в callback данных, будет обрезано после возврата. Это применимо только в том случае, если format воспроизводимого образца — f32.

  noDisableDenormals По умолчанию miniaudio отключает денормализацию при вызове callback данных. Установка значения true предотвратит отключение денормалов.

  noFixedSizedCallback Позволяет miniaudio запускать callback данных с любым количеством frame. Если для этого parameter установлено значение false (по умолчанию), callback данных будет запущен с
  постоянное количество frame, указанное в `periodSizeInFrames` или `periodSizeInMilliseconds`. Если установлено значение true, miniaudio будет запускать callback с любым запросом серверной части, который может быть чем угодно.

  dataCallback callback, который активируется всякий раз, когда данные готовы к доставке на устройство или с него.

  notificationCallback callback, который активируется, когда что-то изменилось в устройстве, например, было ли оно запущено или остановлено.

  pUserData pointer пользовательских данных для использования с устройством. Вы можете получить к нему доступ непосредственно из object устройства, например `device.pUserData`.

  resampling.algorithm Алгоритм передискретизации, используемый, когда miniaudio необходимо выполнить передискретизацию между скоростью, указанной `sampleRate`, и собственной скоростью устройства. Значение по умолчанию — `ma_resample_algorithm_linear`, а качество можно настроить с помощью `resampling.linear.lpfOrder`.

  resampling.pBackendVTable pointer на дополнительную виртуальную таблицу, которую можно использовать для подключения специального модуля повторной выборки.

  resampling.pBackendUserData pointer, который будет передан в callback в pBackendVTable.

  resampling.linear.lpfOrder Линейный модуль повторной выборки применяет фильтр нижних частот в рамках обработки сглаживания. Этот parameter управляет порядком фильтра. Чем выше значение, тем лучше качество в целом. Установка значения 0 полностью отключит фильтрацию нижних частот. Максимальное значение — `MA_MAX_FILTER_ORDER`. Значение по умолчанию — `min(4, MA_MAX_FILTER_ORDER)`.

  воспроизведения.pDeviceID pointer на structure `ma_device_id`, содержащую ID устройства воспроизведения, которое необходимо инициализировать. Установка этого NULL (по умолчанию) будет использовать устройство воспроизведения системы по умолчанию. Извлеките устройство ID из structure `ma_device_info`, которую можно получить с помощью перечисления устройств.

  play.format Образец format, используемый для воспроизведения. Если установлено значение `ma_format_unknown`, будет использоваться собственный format устройства. Его можно получить после инициализации из object устройства непосредственно с помощью `device.playback.format`.

  play.channels Количество каналов, используемых для воспроизведения. Если установлено значение 0, будет использоваться собственное количество каналов устройства. Его можно получить после инициализации из object устройства непосредственно с помощью `device.playback.channels`.

  Воспроизведение.pChannelMap Карта каналов, используемая для воспроизведения. Если оставить пустым, будет использоваться собственная карта каналов устройства. Его можно получить после инициализации непосредственно из object устройства с помощью `device.playback.pChannelMap`. Если этот parameter установлен, buffer должен содержать элементы `channels`.

  воспроизведения.shareMode Предпочтительный режим общего доступа, используемый для воспроизведения. Может быть либо `ma_share_mode_shared` (по умолчанию), либо `ma_share_mode_exclusive`. Обратите внимание: если вы укажете монопольный режим, но он не поддерживается серверной частью, инициализация завершится неудачей. Затем при желании вы можете вернуться в общий режим, изменив его на ma_share_mode_shared и выполнив повторную инициализацию.

  capture.pDeviceID pointer на structure `ma_device_id`, содержащую ID устройства захвата для инициализации. Установка этого NULL (по умолчанию) будет использовать устройство захвата системы по умолчанию. Извлеките устройство ID из structure `ma_device_info`, которую можно получить с помощью перечисления устройств.

  capture.format Пример format, который будет использоваться для захвата. Если установлено значение `ma_format_unknown`, будет использоваться собственный format устройства. Его можно получить после инициализации из object устройства непосредственно с помощью `device.capture.format`.

  capture.channels Количество каналов, используемых для захвата. Если установлено значение 0, будет использоваться собственное количество каналов устройства. Его можно получить после инициализации из object устройства непосредственно с помощью `device.capture.channels`.

  capture.pChannelMap Карта каналов, используемая для захвата. Если оставить пустым, будет использоваться собственная карта каналов устройства. Его можно получить после инициализации из object устройства напрямую с помощью `device.capture.pChannelMap`. Если этот parameter установлен, buffer должен содержать элементы `channels`.

  захват.shareMode
  Предпочтительный режим общего доступа, используемый для захвата. Может быть `ma_share_mode_shared` (по умолчанию) или `ma_share_mode_exclusive`. Обратите внимание: если вы укажете монопольный режим, но он не поддерживается серверной частью, инициализация завершится неудачей. Затем при желании вы можете вернуться в общий режим, изменив его на ma_share_mode_shared и выполнив повторную инициализацию.

  wasapi.noAutoConvertSRC
  WASAPI only. Если установлено значение true, отключает автоматическую передискретизацию WASAPI и принудительно использует передискретизацию miniaudio. По умолчанию ложь.

  wasapi.noDefaultQualitySRC
  WASAPI only. Используется только в том случае, если для `wasapi.noAutoConvertSRC` установлено значение false. Если установлено значение true, отключает использование `AUDCLNT_STREAMFLAGS_SRC_DEFAULT_QUALITY`.
  Обычно вам следует оставить для этого parameter значение false, которое является значением по умолчанию.

  wasapi.noAutoStreamRouting
  WASAPI only. Если установлено значение true, отключает автоматическую маршрутизацию потока на серверной части WASAPI. По умолчанию ложь.

  wasapi.noHardwareOffloading
  WASAPI only. Если установлено значение true, отключает использование function аппаратной разгрузки WASAPI. По умолчанию ложь.

  alsa.noMMap
  ALSA only. Если установлено значение true, режим MMap отключается. По умолчанию ложь.

  alsa.noAutoFormat
  ALSA only. Если установлено значение true, отключает автоматическое преобразование format ALSA путем включения flag SND_PCM_NO_AUTO_FORMAT. По умолчанию ложь.

  alsa.noAutoChannels
  ALSA only. Если установлено значение true, отключает автоматическое преобразование каналов ALSA путем включения flag SND_PCM_NO_AUTO_CHANNELS. По умолчанию ложь.

  alsa.noAutoResample
  ALSA only. Если установлено значение true, отключает автоматическую повторную выборку ALSA путем включения flag SND_PCM_NO_AUTO_RESAMPLE. По умолчанию ложь.

  Pulse.pStreamNamePlayback Только PulseAudio. Устанавливает имя потока для воспроизведения.

  Pulse.pStreamNameCapture Только PulseAudio. Устанавливает имя потока для захвата.

  Pulse.channelMap Только PulseAudio. Устанавливает карту каналов, запрашиваемую у PulseAudio. См. константы MA_PA_CHANNEL_MAP_*. По умолчанию MA_PA_CHANNEL_MAP_AIFF.

  coreaudio.allowNominalSampleRateChange Только Core Audio. Только рабочий стол. Если этот parameter включен, позволяет изменять частоту дискретизации устройства на уровне операционной системы.

  Это
  по умолчанию отключено, чтобы предотвратить навязчивые изменения в системе пользователя. Это полезно, если вы хотите использовать частоту дискретизации, которая, как известно, изначально поддерживается аппаратным обеспечением, что позволяет избежать затрат на повторную выборку. Если установлено значение true, miniaudio найдет наиболее близкое соответствие между частотой дискретизации, запрошенной в конфигурации устройства, и частотой дискретизации, изначально поддерживаемой оборудованием.

  Если установлено значение false, всегда будет использоваться частота дискретизации, установленная операционной системой.

  opensl.streamType Только OpenSL. Явно задает type потока. Если оставить неустановленным (`ma_opensl_stream_type_default`), type потока останется неустановленным. Думайте об этом как о type звука, который вы воспроизводите.

  opensl.recordingPreset Только OpenSL. Явно устанавливает type записи, которую будет выполнять ваша программа. Если parameter не установлен, предустановка записи останется неизменной.

  aaudio.usage Только AAudio. Явно задает характер звука, который будет потреблять программа. Если parameter не установлен, использование останется неизменным.

  aaudio.contentType Только AAudio. Устанавливает type контента. Если parameter не установлен, type контента останется неизменным.

  aaudio.inputPreset Только AAudio. Явно устанавливает type записи, которую будет выполнять ваша программа. Если parameter не установлен, входная предустановка останется неизменной.

  aaudio.noAutoStartAfterReroute Только AAudio. Определяет, должно ли устройство автоматически перезапускаться после перенаправления потока. Если установлено значение false (по умолчанию), устройство будет перезагружено автоматически; в противном случае устройство будет остановлено.

  После инициализации конфигурация устройства является immutable. Если вам нужно изменить конфигурацию, вам нужно будет инициализировать новое устройство.

  После инициализации устройства оно будет остановлено. Для запуска используйте `ma_device_start()`.

  Если для `periodSizeInFrames` и `periodSizeInMilliseconds` установлено нулевое значение, по умолчанию будет `MA_DEFAULT_PERIOD_SIZE_IN_MILLISECONDS_LOW_LATENCY` или `MA_DEFAULT_PERIOD_SIZE_IN_MILLISECONDS_CONSERVATIVE`, в зависимости от того, установлено ли для `performanceProfile` значение `ma_performance_profile_low_latency` или `ma_performance_profile_conservative`.

  Если вы запрашиваете эксклюзивный режим, а серверная часть его не поддерживает, будет возвращена ошибка. Для обеспечения надежности вы можете сначала попытаться инициализировать устройство в монопольном режиме, а затем при необходимости вернуться в общий режим. В качестве альтернативы вы можете просто запросить общий режим (по умолчанию, если вы не установите его в конфигурации), что является наиболее надежным вариантом.

  Некоторые серверные части не имеют практического способа выбора, должно ли устройство быть эксклюзивным или нет (например, ALSA), и в этом случае это просто действует как подсказка. Если у вас нет особых требований, вам следует избегать эксклюзивного режима, поскольку он мешает пользователю. Начиная с Windows 10, miniaudio будет использовать общий режим с малой задержкой, где это возможно, что может сделать эксклюзивный режим ненужным.

  При отправке или получении данных на устройство или с него miniaudio выполняет внутреннее преобразование format для преобразования между format, указанным в конфигурации, и format, используемым внутри серверной части. Если вы передадите 0 для format выборки, количества каналов, частоты дискретизации карты каналов _and_, передача данных будет осуществляться по оптимизированному сквозному быстрому пути. Вы можете получить format, количество каналов и частоту дискретизации, проверив элементы `playback/capture.format`,
  `playback/capture.channels`  и `sampleRate` object устройства.

  При компиляции для UWP вы должны убедиться, что вы вызываете эту function в основном потоке UI, поскольку операционной системе может потребоваться предоставить пользователю сообщение с запросом разрешений. Для получения дополнительной информации обратитесь к официальной документации по ActivateAudioInterfaceAsync().

  Особенности ALSA: при инициализации устройства по умолчанию при запросе общего режима будет предпринята попытка использовать устройство "dmix" для воспроизведения и устройство "dsnoop" для захвата.
  Если это не удастся, он попытается вернуться к устройству "hw".

  Пример 1 — Простая инициализация
  ---------------------------------
  В этом примере показано, как инициализировать простое устройство воспроизведения, используя стандартную конфигурацию. Если вам просто нужно выполнить простое воспроизведение с устройства воспроизведения по умолчанию, обычно это все, что вам нужно.

  ```c
  ma_device_config config = ma_device_config_init(ma_device_type_playback);
  config.playback.format   = ma_format_f32;
  config.playback.channels = 2;
  config.sampleRate        = 48000;
  config.dataCallback      = ma_data_callback;
  config.pMyUserData       = pMyUserData;

  ma_device device;
  ma_result result = ma_device_init(NULL, &config, &device);
  if (result != MA_SUCCESS) {
  Error
  }
  ```

  Пример 2 — расширенная инициализация
  ----------------------------------- В этом примере показано, как можно выполнить более сложную инициализацию. В этом гипотетическом примере мы хотим контролировать задержку, устанавливая размер buffer и количество периодов. Мы также хотим, чтобы пользователь мог выбирать, с какого устройства выводить данные, а это означает, что нам нужен context, чтобы мы могли выполнить перечисление устройств.

  ```c
  ma_context context;
  ma_result result = ma_context_init(NULL, 0, NULL, &context);
  if (result != MA_SUCCESS) {
  Error
  }

  ma_device_info* pPlaybackDeviceInfos;
  ma_uint32 playbackDeviceCount;
  result = ma_context_get_devices(&context, &pPlaybackDeviceInfos, &playbackDeviceCount, NULL, NULL);
  if (result != MA_SUCCESS) {
  Error
  }

  ... choose a device from pPlaybackDeviceInfos ...

  ma_device_config config = ma_device_config_init(ma_device_type_playback);
  config.playback.pDeviceID       = pMyChosenDeviceID;    // <-- Get this from the `id` member of one of the `ma_device_info` objects returned by ma_context_get_devices().
  config.playback.format          = ma_format_f32;
  config.playback.channels        = 2;
  config.sampleRate               = 48000;
  config.dataCallback             = ma_data_callback;
  config.pUserData                = pMyUserData;
  config.periodSizeInMilliseconds = 10;
  config.periods                  = 3;

  ma_device device;
  result = ma_device_init(&context, &config, &device);
  if (result != MA_SUCCESS) {
  Error
  }
  ```

  См. также
  -------- ma_device_config_init()
  ma_device_uninit()
  ma_device_start()
  ma_context_init()
  ma_context_get_devices()
  ma_context_enumerate_devices()

  </details>

  **Реализация в заголовке:** [miniaudio.h:43792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-43792) · [Адаптер LMX: audio.lm2:47381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47381)

  Источник: [miniaudio.h:8622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-8622) · [Адаптер LMX: audio.lm2:47381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47381) · [miniaudio.h:8952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-8952) · [Адаптер LMX: audio.lm2:47381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47381)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7acfdb504083d35f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L43022)

  Инициализирует устройство без context с дополнительными parameter для управления настройкой внутреннего самоуправляемого context.

  **Форма вызова [`ma_device_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L43022):**

  ```lm2
  audio\miniaudio\ma_device_init_ex(input_backends input_backendCount input_pContextConfig input_pConfig input_pDevice)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это то же самое, что и `ma_device_init()`, только вместо передачи context передаются parameter из `ma_context_init()`. Эта function позволяет вам настроить внутренне созданный context.

  parameter
  ---------- backend (в, необязательно) Список бэкэндов, которые можно попытаться инициализировать, в порядке приоритета. Может быть NULL, и в этом случае используется порядок приоритетов по умолчанию.

  backendCount (в, необязательно) Количество элементов в `backend`. Игнорируется, если `backend` — NULL.

  pContextConfig (in, необязательно) Конфигурация context.

  pConfig (in)
  A pointer на конфигурацию устройства. Не может быть нулевым. Подробности смотрите в примечаниях.

  pDevice (out)
  A pointer на инициализируемый object устройства.

  return value
  ------------ MA_SUCCESS в случае успеха; в противном случае любой другой error code.

  Безопасность thread
  ------------- Небезопасно. Небезопасно вызывать эту function одновременно для разных устройств, поскольку некоторые серверные части зависят от глобального состояния и изменяют его. То же самое относится и к вызову одновременно с `ma_device_uninit()`.

  Безопасность callback
  --------------- Небезопасно. Небезопасно вызывать это внутри любого callback.

  Примечания
  ------- Вам нужно использовать эту function только в том случае, если вы хотите настроить context иначе, чем по умолчанию. Никогда не следует использовать эту function, если вы хотите управлять собственным context.

  См. документацию для `ma_context_init()` для получения информации о различных parameter конфигурации context.

  См. также
  -------- ma_device_init()
  ma_device_uninit()
  ma_device_config_init()
  ma_context_init()

  </details>

  **Реализация в заголовке:** [miniaudio.h:44201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44201) · [Адаптер LMX: audio.lm2:43005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43005)

  Источник: [miniaudio.h:8954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-8954) · [Адаптер LMX: audio.lm2:43005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43005) · [miniaudio.h:9010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9010) · [Адаптер LMX: audio.lm2:43005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43005)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8024296783d1dd7c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_is_started`](../../docs/core_catalog/bindings/audio.lm2#L53053)

  Определяет, запущено ли устройство.

  **Форма вызова [`ma_device_is_started`](../../docs/core_catalog/bindings/audio.lm2#L53053):**

  ```lm2
  audio\miniaudio\ma_device_is_started(input_pDevice)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter
  ---------- pDevice (in)
  A pointer на устройство, начальное состояние которого извлекается.

  return value
  ------------ True, если устройство запущено, в противном случае false.

  Безопасность thread
  ------------- Безопасно. Если другой thread вызывает `ma_device_start()` или `ma_device_stop()` одновременно с вызовом этой function, существует очень небольшая вероятность того, что return value будет несинхронизировано.

  Безопасность callback
  --------------- Безопасно. Это реализовано как простой аксессор.

  См. также
  -------- ma_device_start()
  ma_device_stop()

  </details>

  **Реализация в заголовке:** [miniaudio.h:44602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44602) · [Адаптер LMX: audio.lm2:53047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53047)

  Источник: [miniaudio.h:9236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9236) · [Адаптер LMX: audio.lm2:53047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53047) · [miniaudio.h:9267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9267) · [Адаптер LMX: audio.lm2:53047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53047)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5119a54921c5d183).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_job_thread_config_init`](../../docs/core_catalog/bindings/audio.lm2#L52809)

  **Форма вызова [`ma_device_job_thread_config_init`](../../docs/core_catalog/bindings/audio.lm2#L52809):**

  ```lm2
  audio\miniaudio\ma_device_job_thread_config_init()
  ```

  **Реализация в заголовке:** [miniaudio.h:43207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-43207) · [Адаптер LMX: audio.lm2:52804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52804)

  Источник: [miniaudio.h:6759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6759) · [Адаптер LMX: audio.lm2:52804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52804)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5a4cf8306652e4a9).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_job_thread_init`](../../docs/core_catalog/bindings/audio.lm2#L45167)

  **Форма вызова [`ma_device_job_thread_init`](../../docs/core_catalog/bindings/audio.lm2#L45167):**

  ```lm2
  audio\miniaudio\ma_device_job_thread_init(input_pConfig input_pAllocationCallbacks input_pJobThread)
  ```

  **Реализация в заголовке:** [miniaudio.h:43244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-43244) · [Адаптер LMX: audio.lm2:45155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45155)

  Источник: [miniaudio.h:6768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6768) · [Адаптер LMX: audio.lm2:45155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45155) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [Адаптер LMX: audio.lm2:45155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45155)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9ed9d1ba39ada0da).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_job_thread_next`](../../docs/core_catalog/bindings/audio.lm2#L47988)

  **Форма вызова [`ma_device_job_thread_next`](../../docs/core_catalog/bindings/audio.lm2#L47988):**

  ```lm2
  audio\miniaudio\ma_device_job_thread_next(input_pJobThread input_pJob)
  ```

  **Реализация в заголовке:** [miniaudio.h:43316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-43316) · [Адаптер LMX: audio.lm2:47979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47979)

  Источник: [miniaudio.h:6771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6771) · [Адаптер LMX: audio.lm2:47979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47979) · [miniaudio.h:43316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-43316) · [Адаптер LMX: audio.lm2:47979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47979)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_cf65e5db2de6e764).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_job_thread_post`](../../docs/core_catalog/bindings/audio.lm2#L47974)

  **Форма вызова [`ma_device_job_thread_post`](../../docs/core_catalog/bindings/audio.lm2#L47974):**

  ```lm2
  audio\miniaudio\ma_device_job_thread_post(input_pJobThread input_pJob)
  ```

  **Реализация в заголовке:** [miniaudio.h:43307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-43307) · [Адаптер LMX: audio.lm2:47965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47965)

  Источник: [miniaudio.h:6770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6770) · [Адаптер LMX: audio.lm2:47965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47965) · [miniaudio.h:43307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-43307) · [Адаптер LMX: audio.lm2:47965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47965)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_eb7a46ee00bc59db).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_job_thread_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47960)

  **Форма вызова [`ma_device_job_thread_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47960):**

  ```lm2
  audio\miniaudio\ma_device_job_thread_uninit(input_pJobThread input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:43286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-43286) · [Адаптер LMX: audio.lm2:47952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47952)

  Источник: [miniaudio.h:6769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6769) · [Адаптер LMX: audio.lm2:47952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47952) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [Адаптер LMX: audio.lm2:47952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47952)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a891a2ef1f4d1914).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_post_init`](../../docs/core_catalog/bindings/audio.lm2#L48028)

  Выполняет процедуры инициализации после серверной части для настройки внутреннего преобразования данных.

  **Форма вызова [`ma_device_post_init`](../../docs/core_catalog/bindings/audio.lm2#L48028):**

  ```lm2
  audio\miniaudio\ma_device_post_init(input_pDevice input_deviceType input_pPlaybackDescriptor input_pCaptureDescriptor)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это следует вызывать всякий раз, когда инициализируется серверная часть. Единственный раз, когда это следует вызывать из-за пределов miniaudio, — это если вы реализуете собственный бэкэнд, и вы будете делать это только в том случае, если вы повторно инициализируете бэкэнд из-за перенаправления или повторной инициализации по какой-либо причине.

  parameter
  ---------- pDevice [in]
  A pointer на устройство.

  deviceType [in]
  type устройства, которое было только что повторно инициализировано.

  pPlaybackDescriptor [in]
  descriptor устройства воспроизведения, содержащий внутренний format данных и размеры buffer.

  pPlaybackDescriptor [in]
  descriptor устройства захвата, содержащий внутренний format данных и размеры buffer.

  return value
  ------------ MA_SUCCESS в случае успеха; любая другая ошибка в противном случае.

  Безопасность thread
  ------------- Небезопасно. Это приведет к повторной инициализации внутренних преобразователей данных, которые могут использоваться другим thread.

  Безопасность callback
  --------------- Небезопасно. Это будет повторная инициализация внутренних преобразователей данных, которые могут использоваться callback.

  Примечания
  ------- Для дуплексного устройства вы можете вызвать это только для одной стороны системы. Вот почему deviceType указывается как parameter, а не извлекается из устройства.

  Вам не нужно вызывать это вручную, если вы не используете собственный бэкэнд; в этом случае вам нужно делать это только в том случае, если вы вручную выполняете перенаправление или повторную инициализацию.

  </details>

  **Реализация в заголовке:** [miniaudio.h:42863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-42863) · [Адаптер LMX: audio.lm2:48014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48014)

  Источник: [miniaudio.h:9325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9325) · [Адаптер LMX: audio.lm2:48014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48014) · [miniaudio.h:9371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9371) · [Адаптер LMX: audio.lm2:48014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48014)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_4a8e9ecbd1ac208f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_set_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L47947)

  Устанавливает основной коэффициент громкости для устройства.

  **Форма вызова [`ma_device_set_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L47947):**

  ```lm2
  audio\miniaudio\ma_device_set_master_volume(input_pDevice input_volume)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Коэффициент громкости должен находиться в диапазоне от 0 (тишина) до 1 (полная громкость). Используйте `ma_device_set_master_volume_db()`, чтобы использовать обозначение децибел, где 0 — полная громкость, а значения меньше 0 уменьшают громкость.

  parameter
  ---------- pDevice (in)
  A pointer на устройство, громкость которого устанавливается.

  объем (in) Новый коэффициент объема. Должно быть >= 0.

  return value
  ------------ MA_SUCCESS, если том был установлен успешно.
  MA_INVALID_ARGS, если pDevice равен NULL.
  MA_INVALID_ARGS , если объем отрицательный.

  Безопасность потоков
  ------------- Безопасно. Это просто устанавливает локальный member object устройства.

  Безопасность callback
  --------------- Безопасно. Если вы установите объем в callback данных, к этим данным, записанным в output buffer, будет применен новый объем.

  Примечания
  ------- При этом коэффициент громкости применяется ко всем каналам.

  Это не меняет громкость операционной системы. Это влияет только на громкость audio stream данного object `ma_device`.

  См. также
  -------- ma_device_get_master_volume()
  ma_device_set_master_volume_db()
  ma_device_get_master_volume_db()

  </details>

  **Реализация в заголовке:** [miniaudio.h:44616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44616) · [Адаптер LMX: audio.lm2:47939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47939)

  Источник: [miniaudio.h:9374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9374) · [Адаптер LMX: audio.lm2:47939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47939) · [miniaudio.h:9420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9420) · [Адаптер LMX: audio.lm2:47939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47939)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_621bf8bc0218852a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_set_master_volume_db`](../../docs/core_catalog/bindings/audio.lm2#L47935)

  Устанавливает общую громкость устройства в виде усиления в децибелах.

  **Форма вызова [`ma_device_set_master_volume_db`](../../docs/core_catalog/bindings/audio.lm2#L47935):**

  ```lm2
  audio\miniaudio\ma_device_set_master_volume_db(input_pDevice input_gainDB)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Усиление 0 соответствует полной громкости, тогда как усиление < 0 приведет к уменьшению громкости.

  parameter
  ---------- pDevice (in)
  A pointer на устройство, усиление которого устанавливается.

  gainDB (in)
  Новая громкость в виде прироста в децибелах. Должно быть меньше или равно 0, где 0 — полная громкость, а все, что меньше 0, уменьшает громкость.

  return value
  ------------ MA_SUCCESS, если том был установлен успешно.
  MA_INVALID_ARGS, если pDevice, равен NULL.
  MA_INVALID_ARGS , если коэффициент усиления > 0.

  Безопасность потоков
  ------------- Безопасно. Это просто устанавливает локальный member object устройства.

  Безопасность callback
  --------------- Безопасно. Если вы установите объем в callback данных, к этим данным, записанным в output buffer, будет применен новый объем.

  Примечания
  ------- При этом усиление применяется ко всем каналам.

  Это не меняет громкость операционной системы. Это влияет только на громкость audio stream данного object `ma_device`.

  См. также
  -------- ma_device_get_master_volume_gain_db()
  ma_device_set_master_volume()
  ma_device_get_master_volume()

  </details>

  **Реализация в заголовке:** [miniaudio.h:44647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44647) · [Адаптер LMX: audio.lm2:47926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47926)

  Источник: [miniaudio.h:9465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9465) · [Адаптер LMX: audio.lm2:47926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47926) · [miniaudio.h:9510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9510) · [Адаптер LMX: audio.lm2:47926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47926)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7ff739c5279d65a5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_start`](../../docs/core_catalog/bindings/audio.lm2#L54214)

  Запускает устройство. Для устройств воспроизведения начинается воспроизведение. Для устройств захвата начинается запись.

  **Фрагмент исходного примера:**

  ```c
  if (result != MA_SUCCESS) {
      printf("Failed to initialize capture device.\n");
      return -2;
  }

  result = ma_device_start(&device);
  if (result != MA_SUCCESS) {
      ma_device_uninit(&device);
      printf("Failed to start device.\n");
      return -3;
  }

  printf("Press Enter to stop recording...\n");
  ```

  Выберите устройство записи и имя для выходного файла WAV. Лицензия примера — Unlicense OR MIT-0.

  **Форма вызова [`ma_device_start`](../../docs/core_catalog/bindings/audio.lm2#L54214):**

  ```lm2
  audio\miniaudio\ma_device_start(input_pDevice)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Используйте `ma_device_stop()`, чтобы остановить устройство.

  parameter
  ---------- pDevice (in)
  A pointer на устройство для запуска.

  return value
  ------------ MA_SUCCESS в случае успеха; в противном случае любой другой error code.

  Безопасность thread
  ------------- Безопасно. Это безопасно вызывать из любого thread, за исключением thread callback.

  Безопасность callback
  --------------- Небезопасно. Небезопасно вызывать это внутри любого callback.

  Примечания
  ------- Для устройства воспроизведения перед возвратом будет получен исходный фрагмент аудиоданных от клиента. Причина этого заключается в том, чтобы убедиться, что в buffer есть действительные аудиоданные, что необходимо сделать до того, как устройство начнет воспроизведение.

  Этот API ждет, пока серверное устройство не будет по-настоящему запущено worker thread. Он также ожидает mutex для обеспечения thread-safe.

  Не вызывайте это ни при каком callback.

  См. также
  -------- ma_device_stop()

  </details>

  **Реализация в заголовке:** [miniaudio.h:44456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44456) · [Адаптер LMX: audio.lm2:54208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54208)

  Источник: [miniaudio.h:9147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9147) · [Адаптер LMX: audio.lm2:54208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54208) · [miniaudio.h:9188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9188) · [Адаптер LMX: audio.lm2:54208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54208)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8d18e05cf0140d11).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_stop`](../../docs/core_catalog/bindings/audio.lm2#L54220)

  Останавливает устройство. Для устройств воспроизведения это останавливает воспроизведение. Для устройств захвата запись прекращается.

  **Форма вызова [`ma_device_stop`](../../docs/core_catalog/bindings/audio.lm2#L54220):**

  ```lm2
  audio\miniaudio\ma_device_stop(input_pDevice)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Используйте `ma_device_start()`, чтобы снова запустить устройство.

  parameter
  ---------- pDevice (in)
  A pointer на устройство, которое необходимо остановить.

  return value
  ------------ MA_SUCCESS в случае успеха; в противном случае любой другой error code.

  Безопасность потоков
  ------------- Безопасно. Это безопасно вызывать из любого потока, за исключением потока callback.

  Безопасность callback
  --------------- Небезопасно. Небезопасно вызывать это внутри любого callback. Это приведет к тупику.

  Примечания
  ------- Этому API необходимо дождаться, пока worker thread правильно остановит внутреннее устройство, прежде чем вернуться. Он также ожидает mutex для обеспечения thread-safe. Кроме того, некоторым backend приходится ждать, пока устройство завершит воспроизведение/запись текущего фрагмента, что может занять некоторое время (обычно пропорционально размеру buffer, указанному во время инициализации).

  Серверным модулям необходимо либо приостановить поток на месте, либо опустошить buffer, если приостановка невозможна. Причина этого в том, что остановка устройства и возобновление его работы с помощью ma_device_start() (что вы можете сделать, когда ваша программа теряет фокус) может привести к ситуации, когда эти сэмплы никогда не будут выводиться на динамики или приниматься с микрофона, что, в свою очередь, может привести к рассинхронизации.

  Не вызывайте это ни при каком callback.

  См. также
  -------- ma_device_start()

  </details>

  **Реализация в заголовке:** [miniaudio.h:44525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44525) · [Адаптер LMX: audio.lm2:54208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54208)

  Источник: [miniaudio.h:9190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9190) · [Адаптер LMX: audio.lm2:54208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54208) · [miniaudio.h:9234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9234) · [Адаптер LMX: audio.lm2:54208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54208)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_30cffd2098af55ee).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54251)

  Деинициализирует устройство.

  **Фрагмент исходного примера:**

  ```c
      return -2;
  }

  result = ma_device_start(&device);
  if (result != MA_SUCCESS) {
      ma_device_uninit(&device);
      printf("Failed to start device.\n");
      return -3;
  }

  printf("Press Enter to stop recording...\n");
  getchar();

  ```

  Выберите устройство записи и имя для выходного файла WAV. Лицензия примера — Unlicense OR MIT-0.

  **Форма вызова [`ma_device_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54251):**

  ```lm2
  audio\miniaudio\ma_device_uninit(input_pDevice)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это явно остановит устройство. Вам не нужно предварительно звонить по `ma_device_stop()`, но если вы это сделаете, это безвредно.

  parameter
  ---------- pDevice (in)
  A pointer на устройство, которое необходимо остановить.

  return value
  ------------ Ничего

  Безопасность thread
  ------------- Небезопасно. Как только будет вызван этот API, устройство должно считаться неопределенным.

  Безопасность callback
  --------------- Небезопасно. Небезопасно вызывать это внутри любого callback. Это приведет к тупику.

  См. также
  -------- ma_device_init()
  ma_device_stop()

  </details>

  **Реализация в заголовке:** [miniaudio.h:44290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44290) · [Адаптер LMX: audio.lm2:54246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54246)

  Источник: [miniaudio.h:9012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9012) · [Адаптер LMX: audio.lm2:54246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54246) · [miniaudio.h:9044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9044) · [Адаптер LMX: audio.lm2:54246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54246)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_907875b9302d820b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

<a id="family-audio-context"></a>
### Контекст и выбор устройства

| Аргументы | Назначение и использование |
| --- | --- |
| `pContext`, `pConfig`, `backends`, `backendCount` | Контекст miniaudio и его настройки; `backends` перечисляет `backendCount` допустимых backend в порядке выбора. |
| `devid`, `pDeviceID`, `deviceType`, `index` | Идентификатор, тип либо индекс запрашиваемого устройства. |
| `pDeviceInfo`, `ppPlaybackDeviceInfos`, `pPlaybackDeviceCount`, `ppCaptureDeviceInfos`, `pCaptureDeviceCount` | Результаты перечисления: сведения об устройствах воспроизведения/записи и размеры соответствующих массивов. |
| `callback`, `pUserData` | Callback перечисления устройств и пользовательские данные. |

- [`audio\GetAudioDriver`](../../docs/core_catalog/bindings/audio.lm2#L59014)

  Используйте эту function, чтобы получить имя встроенного аудиодрайвера.

  **Результат:** имя аудиодрайвера по запрошенному index или NULL, если указан неверный index.

  **Форма вызова [`SDL_GetAudioDriver`](../../docs/core_catalog/bindings/audio.lm2#L59014):**

  ```lm2
  audio\sdl\GetAudioDriver(input_index)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Список аудиодрайверов приведен в том порядке, в котором они обычно инициализируются по умолчанию; драйверы, которые кажется разумнее выбрать первыми (насколько считают разработчики SDL), находятся в списке раньше.

  Имена драйверов представляют собой простые идентификаторы с низким ASCII, например "alsa",
  "coreaudio"  или "wasapi". Они никогда не содержат символов Юникода и не являются именами собственными.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetNumAudioDrivers

  </details>

  **Реализация C:** [SDL_audio.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=ru#line-137)

  Источник: [SDL_audio.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-482) · [Адаптер LMX: audio.lm2:59007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59007) · [SDL_audio.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-504) · [Адаптер LMX: audio.lm2:59007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59007)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_44472fe312568b45).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_GetAudioDriver](https://wiki.libsdl.org/SDL3/SDL_GetAudioDriver) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\GetAudioPlaybackDevices`](../../docs/core_catalog/bindings/audio.lm2#L59624)

  Получите список подключенных в данный момент устройств воспроизведения звука.

  **Результат:** array ID instance устройств, завершающийся 0, либо NULL при ошибке; дополнительные сведения можно получить вызовом SDL_GetError(). Когда array больше не нужен, его следует освободить через SDL_free().

  **Форма вызова [`SDL_GetAudioPlaybackDevices`](../../docs/core_catalog/bindings/audio.lm2#L59624):**

  ```lm2
  audio\sdl\GetAudioPlaybackDevices(input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При этом возвращается список доступных устройств, воспроизводящих звук, возможно, через динамики или наушники (устройства "playback"). Если вам нужны устройства, записывающие звук, например микрофон (устройства "recording"), используйте вместо этого SDL_GetAudioRecordingDevices().

  Это возвращает только список физических устройств; у него не будет никаких идентификаторов устройств, возвращаемых SDL_OpenAudioDevice().

  Если эта function возвращает NULL, то для обозначения ошибки `*count` будет установлен в ноль.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_OpenAudioDevice
  са: SDL_GetAudioRecordingDevices

  </details>

  **Реализация C:** [SDL_audio.c:1531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=ru#line-1531)

  Источник: [SDL_audio.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-522) · [Адаптер LMX: audio.lm2:59616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59616) · [SDL_audio.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-549) · [Адаптер LMX: audio.lm2:59616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59616)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b47024f170b18490).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_GetAudioPlaybackDevices](https://wiki.libsdl.org/SDL3/SDL_GetAudioPlaybackDevices) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\GetAudioRecordingDevices`](../../docs/core_catalog/bindings/audio.lm2#L59632)

  Получите список подключенных в данный момент устройств записи звука.

  **Результат:** Array ID device instance, завершающийся 0, либо NULL при ошибке; для подробностей вызовите SDL_GetError(). Когда array больше не нужен, освободите его с помощью SDL_free().

  **Форма вызова [`SDL_GetAudioRecordingDevices`](../../docs/core_catalog/bindings/audio.lm2#L59632):**

  ```lm2
  audio\sdl\GetAudioRecordingDevices(input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращается список доступных устройств, записывающих звук, например микрофон (устройства "recording"). Если вам нужны устройства, которые воспроизводят звук, например, через динамики или наушники (устройства "playback"), используйте вместо этого SDL_GetAudioPlaybackDevices().

  Это возвращает только список физических устройств; у него не будет никаких ID устройств, возвращаемых SDL_OpenAudioDevice().

  Если эта function возвращает NULL, то для обозначения ошибки `*count` будет установлен в ноль.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_OpenAudioDevice
  са: SDL_GetAudioPlaybackDevices

  </details>

  **Реализация C:** [SDL_audio.c:1536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=ru#line-1536)

  Источник: [SDL_audio.h:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-551) · [Адаптер LMX: audio.lm2:59616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59616) · [SDL_audio.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-578) · [Адаптер LMX: audio.lm2:59616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59616)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_88a2deb17b97a569).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_GetAudioRecordingDevices](https://wiki.libsdl.org/SDL3/SDL_GetAudioRecordingDevices) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\GetCurrentAudioDriver`](../../docs/core_catalog/bindings/audio.lm2#L59459)

  Получите имя текущего аудиодрайвера.

  **Результат:** имя текущего аудиодрайвера или NULL, если драйвер не был инициализирован.

  **Форма вызова [`SDL_GetCurrentAudioDriver`](../../docs/core_catalog/bindings/audio.lm2#L59459):**

  ```lm2
  audio\sdl\GetCurrentAudioDriver()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Имена драйверов — это простые идентификаторы с низким ASCII, например "alsa",
  "coreaudio"  или "wasapi". Они никогда не содержат символов Юникода и не являются именами собственными.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_audio.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=ru#line-146)

  Источник: [SDL_audio.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-506) · [Адаптер LMX: audio.lm2:59452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59452) · [SDL_audio.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-520) · [Адаптер LMX: audio.lm2:59452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59452)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cf0f072da36961f2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_GetCurrentAudioDriver](https://wiki.libsdl.org/SDL3/SDL_GetCurrentAudioDriver) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\GetNumAudioDrivers`](../../docs/core_catalog/bindings/audio.lm2#L59469)

  Используйте эту function, чтобы получить количество встроенных аудиодрайверов.

  **Результат:** количество встроенных аудиодрайверов.

  **Форма вызова [`SDL_GetNumAudioDrivers`](../../docs/core_catalog/bindings/audio.lm2#L59469):**

  ```lm2
  audio\sdl\GetNumAudioDrivers()
  ```

  <a id="worked-capi_d863c631c07a84cc"></a>
  **Пример на LMX · `SDL_GetNumAudioDrivers`**

  Проверим, собрана ли SDL хотя бы с одним звуковым драйвером.

  ```lm2
  HasAudioDriver:
      return: int
      run:
          int: count := audio\sdl\GetNumAudioDrivers()
          return: count > 0
  ```

  Положительное число означает, что драйвер есть. Возможность открыть конкретное устройство проверяется отдельно.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function возвращает жестко запрограммированное число. Это никогда не возвращает отрицательное значение; если в эту сборку SDL нет драйверов, эта function возвращает ноль. Наличие драйвера в этом списке не означает, что он будет работать, это просто означает, что SDL способен взаимодействовать с этим интерфейсом. Например, сборка SDL может иметь поддержку esound, но если сервер esound недоступен, драйвер esound SDL не будет работать, если его использовать.

  По умолчанию SDL пробует все драйверы в предпочтительном порядке, пока один из них не окажется пригодным для использования.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetAudioDriver

  </details>

  **Реализация C:** [SDL_audio.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=ru#line-109)

  Источник: [SDL_audio.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-459) · [Адаптер LMX: audio.lm2:59462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59462) · [SDL_audio.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-480) · [Адаптер LMX: audio.lm2:59462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59462)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d863c631c07a84cc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_GetNumAudioDrivers](https://wiki.libsdl.org/SDL3/SDL_GetNumAudioDrivers) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\IsAudioDevicePhysical`](../../docs/core_catalog/bindings/audio.lm2#L58816)

  Определите, является ли аудиоустройство физическим (а не логическим).

  **Результат:** true, если devid является физическим устройством, и false, если оно логическое.

  **Форма вызова [`SDL_IsAudioDevicePhysical`](../../docs/core_catalog/bindings/audio.lm2#L58816):**

  ```lm2
  audio\sdl\IsAudioDevicePhysical(input_devid)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SDL_AudioDeviceID, представляющий физическое оборудование, является физическим устройством; по одному для каждой части оборудования, которую может видеть SDL. Логические устройства создаются путем вызова SDL_OpenAudioDevice или SDL_OpenAudioDeviceStream, и хотя каждое из них связано с физическим устройством, на одном физическом устройстве может быть любое количество логических устройств.

  По большей части логические и физические идентификаторы взаимозаменяемы — если вы попытаетесь открыть логическое устройство, SDL понимает, что это усилие необходимо назначить базовому физическому устройству и т. д. Однако может быть полезно знать, является ли произвольное устройство ID физическим или логическим. Эта function сообщает, какие именно.

  Эта function может возвращать true или false для неверных идентификаторов устройств.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_audio.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=ru#line-371)

  Источник: [SDL_audio.h:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-739) · [Адаптер LMX: audio.lm2:58802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58802) · [SDL_audio.h:762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-762) · [Адаптер LMX: audio.lm2:58802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58802)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_92a29ba255697a87).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_IsAudioDevicePhysical](https://wiki.libsdl.org/SDL3/SDL_IsAudioDevicePhysical) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\IsAudioDevicePlayback`](../../docs/core_catalog/bindings/audio.lm2#L58823)

  Определите, является ли аудиоустройство устройством воспроизведения (а не записи).

  **Результат:** true, если devid является устройством воспроизведения, false, если оно записывает.

  **Форма вызова [`SDL_IsAudioDevicePlayback`](../../docs/core_catalog/bindings/audio.lm2#L58823):**

  ```lm2
  audio\sdl\IsAudioDevicePlayback(input_devid)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function может возвращать true или false для недопустимых device IDs.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_audio.c:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=ru#line-383)

  Источник: [SDL_audio.h:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-764) · [Адаптер LMX: audio.lm2:58802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58802) · [SDL_audio.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-776) · [Адаптер LMX: audio.lm2:58802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58802)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_39aaab637839f5a6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_IsAudioDevicePlayback](https://wiki.libsdl.org/SDL3/SDL_IsAudioDevicePlayback) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\ma_context_config_init`](../../docs/core_catalog/bindings/audio.lm2#L52777)

  Инициализирует object `ma_context_config`.

  **Форма вызова [`ma_context_config_init`](../../docs/core_catalog/bindings/audio.lm2#L52777):**

  ```lm2
  audio\miniaudio\ma_context_config_init()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  return value
  ------------ `ma_context_config` инициализируется значениями по умолчанию.

  Примечания
  ------- Вы всегда должны использовать это для инициализации состояния по умолчанию object `ma_context_config`. Неиспользование этого параметра приведет к сбою вашей программы при обновлении miniaudio и добавлении новых участников в `ma_context_config`. Он также устанавливает логические значения по умолчанию.

  Вы можете переопределить member возвращаемого object, изменив его напрямую.

  См. также
  -------- ma_context_init()

  </details>

  **Реализация в заголовке:** [miniaudio.h:43351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-43351) · [Адаптер LMX: audio.lm2:52771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52771)

  Источник: [miniaudio.h:8087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-8087) · [Адаптер LMX: audio.lm2:52771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52771) · [miniaudio.h:8108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-8108) · [Адаптер LMX: audio.lm2:52771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52771)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9bb5b483df4261d7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_context_enumerate_devices`](../../docs/core_catalog/bindings/audio.lm2#L47376)

  Перечисляет каждое устройство (как воспроизведение, так и захват).

  **Форма вызова [`ma_context_enumerate_devices`](../../docs/core_catalog/bindings/audio.lm2#L47376):**

  ```lm2
  audio\miniaudio\ma_context_enumerate_devices(input_pContext input_callback input_pUserData)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это function перечисления более низкого уровня по сравнению с более простой в использовании `ma_context_get_devices()`. Используйте `ma_context_enumerate_devices()`, если вы предпочитаете не использовать внутреннее распределение heap или он просто больше подходит вашему коду.

  Обратите внимание, что при этом извлекается только ID и имя/описание устройства. Причина получения только базовой информации заключается в том, что в противном случае потребовалось бы открыть серверное устройство для получения более подробной информации, что может быть неэффективно. Рассмотрите возможность использования для этого `ma_context_get_device_info()`, но не вызывайте его из callback перечисления.

  Возврат false из callback остановит перечисление. Возвращение true продолжит перечисление.

  parameter
  ---------- pContext (in)
  A pointer на context, выполняющий перечисление.

  callback (in) callback, запускаемый для каждого перечисляемого устройства.

  pUserData (in)
  A pointer на определенные приложением данные, передаваемые в callback.

  return value
  ------------ MA_SUCCESS в случае успеха; в противном случае любой другой error code.

  Безопасность thread
  ------------- Безопасно. Это защищается с помощью простой lock mutex.

  Примечания
  ------- Не считайте первое перечисленное устройство данного type устройством по умолчанию.

  Некоторые серверные части и платформы могут поддерживать только устройства воспроизведения и захвата по умолчанию.

  В общем, внутри callback не следует делать ничего сложного. В частности, не пытайтесь инициализировать устройство из callback. Кроме того, не пытайтесь вызвать `ma_context_get_device_info()` из callback.

  Рассмотрите возможность использования `ma_context_get_devices()` для более простого и безопасного API, хотя и за счет внутреннего выделения heap.

  Пример 1 — простое перечисление
  ------------------------------
  ma_bool32 ma_device_enum_callback(ma_context* pContext, ma_device_type deviceType, const ma_device_info* pInfo, void* pUserData)
  {
  printf("Device Name: %s\n", pInfo->name);
  return MA_TRUE;
  }

  ma_result result = ma_context_enumerate_devices(&context, my_device_enum_callback, pMyUserData);
  if (result != MA_SUCCESS) {
  Error.
  }

  См. также
  -------- ma_context_get_devices()

  </details>

  **Реализация в заголовке:** [miniaudio.h:43616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-43616) · [Адаптер LMX: audio.lm2:47366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47366)

  Источник: [miniaudio.h:8373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-8373) · [Адаптер LMX: audio.lm2:47366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47366) · [miniaudio.h:8438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-8438) · [Адаптер LMX: audio.lm2:47366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47366)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_c6060b310ac492b5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_context_get_device_info`](../../docs/core_catalog/bindings/audio.lm2#L47361)

  Получает информацию об устройстве заданного type с указанным ID и режимом общего доступа.

  **Форма вызова [`ma_context_get_device_info`](../../docs/core_catalog/bindings/audio.lm2#L47361):**

  ```lm2
  audio\miniaudio\ma_context_get_device_info(input_pContext input_deviceType input_pDeviceID input_pDeviceInfo)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter
  ---------- pContext (in)
  A pointer на context, выполняющий запрос.

  deviceType (in)
  type запрашиваемого устройства. Должен быть `ma_device_type_playback` или `ma_device_type_capture`.

  pDeviceID (in)
  . ID запрашиваемого устройства.

  pDeviceInfo (out)
  A pointer на structure `ma_device_info`, которая будет получать информацию об устройстве.

  return value
  ------------ MA_SUCCESS в случае успеха; в противном случае любой другой error code.

  Безопасность thread
  ------------- Безопасно. Это защищается с помощью простой lock mutex.

  Примечания
  ------- Вызовите ли _not_ это из callback `ma_context_enumerate_devices()`.

  Устройство может иметь различную информацию и возможности в зависимости от того, открыто ли оно в общем или эксклюзивном режиме. Например, в совместном режиме WASAPI всегда использует для микширования выборки с плавающей запятой, но в эксклюзивном режиме это может быть что угодно. Таким образом, эта function позволяет вам указать, для какого режима общего доступа вам нужна информация. Обратите внимание, что не все серверные части и устройства поддерживают общий или эксклюзивный режим, и в этом случае эта function не будет работать, если запрошенный режим общего доступа не поддерживается.

  Это оставляет pDeviceInfo неизмененным в результате ошибки.

  </details>

  **Реализация в заголовке:** [miniaudio.h:43741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-43741) · [Адаптер LMX: audio.lm2:47347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47347)

  Источник: [miniaudio.h:8495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-8495) · [Адаптер LMX: audio.lm2:47347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47347) · [miniaudio.h:8535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-8535) · [Адаптер LMX: audio.lm2:47347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47347)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_38e917f76ff09e50).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_context_get_devices`](../../docs/core_catalog/bindings/audio.lm2#L47419)

  Получает основную информацию о каждом активном устройстве воспроизведения и/или захвата.

  **Фрагмент исходного примера:**

  ```c
  if (ma_context_init(NULL, 0, NULL, &context) != MA_SUCCESS) {
      printf("Failed to initialize context.\n");
      return -2;
  }

  result = ma_context_get_devices(&context, &pPlaybackDeviceInfos, &playbackDeviceCount, &pCaptureDeviceInfos, &captureDeviceCount);
  if (result != MA_SUCCESS) {
      printf("Failed to retrieve device information.\n");
      return -3;
  }

  printf("Playback Devices\n");
  for (iDevice = 0; iDevice < playbackDeviceCount; ++iDevice) {
  ```

  Доступные способы работы со звуком зависят от системы. Лицензия примера — Unlicense OR MIT-0.

  **Форма вызова [`ma_context_get_devices`](../../docs/core_catalog/bindings/audio.lm2#L47419):**

  ```lm2
  audio\miniaudio\ma_context_get_devices(input_pContext input_ppPlaybackDeviceInfos input_pPlaybackDeviceCount input_ppCaptureDeviceInfos input_pCaptureDeviceCount)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function выделит внутреннюю memory для списков устройств и вернет pointer на них через parameter `ppPlaybackDeviceInfos` и `ppCaptureDeviceInfos`. Если вы не хотите нести накладные расходы на эти выделения, рассмотрите возможность использования `ma_context_enumerate_devices()`, который вместо этого будет использовать callback.

  Обратите внимание, что при этом извлекается только ID и имя/описание устройства. Причина получения только базовой информации заключается в том, что в противном случае потребовалось бы открыть серверное устройство для получения более подробной информации, что может быть неэффективно. Рассмотрите возможность использования для этого `ma_context_get_device_info()`, но не вызывайте его из callback перечисления.

  parameter
  ---------- pContext (in)
  A pointer на context, выполняющий перечисление.

  ppPlaybackDeviceInfos (out)
  A pointer на pointer, который получит адрес buffer, содержащего список structure `ma_device_info` для устройств воспроизведения.

  pPlaybackDeviceCount (out)
  A pointer на integer без знака, которое получит количество устройств воспроизведения.

  ppCaptureDeviceInfos (out)
  A pointer на pointer, который получит адрес buffer, содержащего список structure `ma_device_info` для устройств захвата.

  pCaptureDeviceCount (out)
  A pointer на integer без знака, которое получит количество устройств захвата.

  return value
  ------------ MA_SUCCESS в случае успеха; в противном случае любой другой error code.

  Безопасность thread
  ------------- Небезопасно. Поскольку каждый вызов этой function делает недействительными pointer предыдущего вызова, вам не следует вызывать ее одновременно в нескольких thread. Вместо этого вам необходимо сделать копию возвращенных данных с помощью собственной синхронизации более высокого уровня.

  Примечания
  ------- _not_ можно с уверенностью предположить, что первое устройство в списке является устройством по умолчанию.

  Вы можете передать NULL для списков воспроизведения или захвата, и в этом случае они будут игнорироваться.

  Возвращенные pointer станут недействительными при следующем вызове этой function или когда context не инициализируется. Не освобождайте возвращенные pointer.

  См. также
  -------- ma_context_enumerate_devices()

  </details>

  **Реализация в заголовке:** [miniaudio.h:43686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-43686) · [Адаптер LMX: audio.lm2:47401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47401)

  Источник: [miniaudio.h:8440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-8440) · [Адаптер LMX: audio.lm2:47401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47401) · [miniaudio.h:8493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-8493) · [Адаптер LMX: audio.lm2:47401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47401)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ec1384de8c3142ef).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_context_get_log`](../../docs/core_catalog/bindings/audio.lm2#L54125)

  Получает pointer на object журнала, связанный с этим context.

  **Форма вызова [`ma_context_get_log`](../../docs/core_catalog/bindings/audio.lm2#L54125):**

  ```lm2
  audio\miniaudio\ma_context_get_log(input_pContext)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечания
  ------- Передайте возвращенный pointer на `ma_log_post()`, `ma_log_postv()`  или `ma_log_postf()`, чтобы опубликовать сообщение журнала.

  Вы можете прикрепить к журналу свой собственный callback с помощью `ma_log_register_callback()`.

  return value
  ------------ pointer на object `ma_log`, который context использует для публикации сообщений журнала. Если произойдет какая-то ошибка, будет возвращен NULL.

  </details>

  **Реализация в заголовке:** [miniaudio.h:43606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-43606) · [Адаптер LMX: audio.lm2:54118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54118)

  Источник: [miniaudio.h:8354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-8354) · [Адаптер LMX: audio.lm2:54118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54118) · [miniaudio.h:8371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-8371) · [Адаптер LMX: audio.lm2:54118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54118)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_60d80bb2a68020ec).

  **По теме:** [DevDocs: log (связанная операция C)](https://devdocs.io/c/numeric/math/log) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_context_init`](../../docs/core_catalog/bindings/audio.lm2#L43040)

  Инициализирует context.

  **Фрагмент исходного примера:**

  ```c
  ma_uint32 playbackDeviceCount;
  ma_device_info* pCaptureDeviceInfos;
  ma_uint32 captureDeviceCount;
  ma_uint32 iDevice;

  if (ma_context_init(NULL, 0, NULL, &context) != MA_SUCCESS) {
      printf("Failed to initialize context.\n");
      return -2;
  }

  result = ma_context_get_devices(&context, &pPlaybackDeviceInfos, &playbackDeviceCount, &pCaptureDeviceInfos, &captureDeviceCount);
  if (result != MA_SUCCESS) {
      printf("Failed to retrieve device information.\n");
  ```

  Доступные способы работы со звуком зависят от системы. Лицензия примера — Unlicense OR MIT-0.

  **Форма вызова [`ma_context_init`](../../docs/core_catalog/bindings/audio.lm2#L43040):**

  ```lm2
  audio\miniaudio\ma_context_init(input_backends input_backendCount input_pConfig input_pContext)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  context используется для выбора и инициализации соответствующего бэкэнда и для представления бэкэнда на более глобальном уровне, чем уровень отдельного устройства. Для многих устройств существует один context, и устройство создается на основе context. Для перечисления устройств необходим context.

  parameter
  ---------- backend (в, необязательно) Список бэкэндов, которые можно попытаться инициализировать, в порядке приоритета. Может быть NULL, и в этом случае используется порядок приоритетов по умолчанию.

  backendCount (в, необязательно) Количество элементов в `backend`. Игнорируется, если `backend` — NULL.

  pConfig (in, необязательно) Конфигурация context.

  pContext (in)
  pointer на инициализируемый object context.

  return value
  ------------ MA_SUCCESS в случае успеха; в противном случае любой другой error code.

  Безопасность thread
  ------------- Небезопасно. Не вызывайте эту function в нескольких thread, поскольку некоторые серверные части читают и записывают глобальное состояние.

  Примечания
  ------- Если `backends` равен NULL, будет использоваться порядок приоритетов по умолчанию. Ниже приведен список бэкэндов в порядке приоритета:

  |-------------|-----------------------|--------------------------------------------------------|
  | Имя | Имя перечисления | Поддерживаемые операционные системы |
  |-------------|-----------------------|--------------------------------------------------------|
  | WASAPI      | ma_backend_wasapi     | Windows Vista+ |
  | DirectSound | ma_backend_dsound | Windows XP+ |
  | WinMM | ma_backend_winmm | Windows XP+ (может работать в более старых версиях, но не проверено) |
  | Core Audio | ma_backend_coreaudio  | macOS, iOS                                             |
  | ALSA        | ma_backend_alsa       | Linux |
  | PulseAudio | ma_backend_pulseaudio | Кроссплатформенность (отключена в Windows, BSD и Android) |
  | JACK        | ma_backend_jack       | Кросс-платформенный (отключен на BSD и Android) |
  | sndio | ma_backend_sndio | OpenBSD |
  | audio(4)    | ma_backend_audio4     | NetBSD, OpenBSD |
  | OSS         | ma_backend_oss        | FreeBSD |
  | AAudio | ma_backend_aaudio | Android 8+ |
  | OpenSL|ES   | ma_backend_opensl     | Android (уровень API 16+) |
  | Web Audio | ma_backend_webaudio | Интернет (через Emscripten) |
  | Ноль | ma_backend_null | Кроссплатформенность (не используется в Интернете) |
  |-------------|-----------------------|--------------------------------------------------------|

  context можно настроить с помощью argument `pConfig`. object конфигурации инициализируется с помощью `ma_context_config_init()`. Индивидуальные настройки конфигурации можно затем установить непосредственно на конструкции. Ниже приведены member object `ma_context_config`.

  pLog pointer на `ma_log` для публикации сообщений журнала. Может быть NULL, если приложение не требует регистрации. Подробную информацию об использовании системы журналирования см. в документе `ma_log` API .

  threadPriority Желаемый приоритет для аудиопотока. Допустимые значения включают следующее:

  |--------------------------------------|
  | Приоритет thread |
  |--------------------------------------|
  | ma_thread_priority_idle              |
  | ma_thread_priority_lowest            |
  | ma_thread_priority_low               |
  | ma_thread_priority_normal            |
  | ma_thread_priority_high              |
  | ma_thread_priority_highest (по умолчанию) |
  | ma_thread_priority_realtime          |
  | ma_thread_priority_default           |
  |--------------------------------------|

  threadStackSize
  Желаемый размер stack для аудиопотока. По умолчанию используется значение по умолчанию операционной системы.

  pUserData pointer на данные, определяемые приложением. Доступ к нему можно получить напрямую из object context, например `context.pUserData`.

  allocationCallbacks
  Structure, содержащего callback настраиваемого выделения. Если оставить значение по умолчанию, будут использоваться MA_MALLOC, MA_REALLOC  и MA_FREE. Эти callback выделения будут использоваться для всего, что связано с context, включая устройства.

  alsa.useVerboseDeviceEnumeration
  ALSA  обычно перечисляет множество различных устройств, которые могут быть навязчивыми и неудобными для пользователя. Чтобы бороться с этим, miniaudio по умолчанию будет перечислять только уникальные пары карта/устройство. Проблема в том, что вы теряете немного гибкости и контроля. Установка alsa.useVerboseDeviceEnumeration позволяет включить в серверную часть ALSA все устройства. По умолчанию ложь.

  Pulse.pApplicationName Только PulseAudio. Имя приложения, которое будет использоваться при инициализации context PulseAudio с помощью `pa_context_new()`.

  Pulse.pServerName Только PulseAudio. Имя сервера для подключения с помощью `pa_context_connect()`.

  Pulse.tryAutoSpawn Только PulseAudio. Следует ли пытаться автоматически запустить демон PulseAudio. По умолчанию ложь. Если вы установите для этого parameter значение true, имейте в виду, что miniaudio использует method проб и ошибок для поиска наиболее подходящего бэкэнда, и это приведет к запуску демона PulseAudio, который может быть навязчивым для конечного пользователя.

  coreaudio.sessionCategory
  iOS only. Категория сеанса, используемая для общего instance AudioSession. Ниже приведен список допустимых значений и их эквивалентов Core Audio.

  |-----------------------------------------|-------------------------------------|
  | миниаудио жетон | token Core Audio |
  |-----------------------------------------|-------------------------------------|
  | ma_ios_session_category_ambient | AVAudioSessionCategoryAmbient |
  | ma_ios_session_category_solo_ambient | AVAudioSessionCategorySoloAmbient |
  | ma_ios_session_category_playback | AVAudioSessionCategoryPlayback |
  | ma_ios_session_category_record | AVAudioSessionCategoryRecord |
  | ma_ios_session_category_play_and_record | AVAudioSessionCategoryPlayAndRecord |
  | ma_ios_session_category_multi_route | AVAudioSessionCategoryMultiRoute |
  | ma_ios_session_category_none | AVAudioSessionCategoryAmbient |
  | ma_ios_session_category_default | AVAudioSessionCategoryAmbient |
  |-----------------------------------------|-------------------------------------|

  coreaudio.sessionCategoryOptions
  iOS only. parameter категории сеанса для использования с общим instance AudioSession. Ниже приведен список допустимых значений и их эквивалентов Core Audio.

  |---------------------------------------------------------------------------|------------------------------------------------------------------|
  | миниаудио жетон | token Core Audio |
  |---------------------------------------------------------------------------|------------------------------------------------------------------|
  | ma_ios_session_category_option_mix_with_others | AVAudioSessionCategoryOptionMixWithOthers |
  | ma_ios_session_category_option_duck_others | AVAudioSessionCategoryOptionDuckOthers |
  | ma_ios_session_category_option_allow_bluetooth | AVAudioSessionCategoryOptionAllowBluetooth |
  | ma_ios_session_category_option_default_to_speaker | AVAudioSessionCategoryOptionDefaultToSpeaker |
  | ma_ios_session_category_option_interrupt_spoken_audio_and_mix_with_others | AVAudioSessionCategoryOptionInterruptSpokenAudioAndMixWithOthers |
  | ma_ios_session_category_option_allow_bluetooth_a2dp | AVAudioSessionCategoryOptionAllowBluetoothA2DP |
  | ma_ios_session_category_option_allow_air_play | AVAudioSessionCategoryOptionAllowAirPlay |
  |---------------------------------------------------------------------------|------------------------------------------------------------------|

  coreaudio.noAudioSessionActivate
  iOS only. Если установлено значение true, не выполняется явный [[AVAudioSession sharedInstace] setActive:true] при инициализации.

  coreaudio.noAudioSessionDeactivate
  iOS only. Если установлено значение true, не выполняется явный [[AVAudioSession sharedInstace] setActive:false] при деинициализации.

  jack.pClientName Имя клиента, передаваемое в `jack_client_open()`.

  jack.tryStartServer Стоит ли пытаться автоматически запустить сервер JACK. По умолчанию ложь.

  Рекомендуется, чтобы в любой момент времени был активен только один context, поскольку это громоздкая structure данных, которая выполняет связывание во время выполнения для соответствующих серверных частей каждый раз при своей инициализации.

  Местоположение context не может меняться на протяжении всей его жизни. Если это проблема, рассмотрите возможность выделения object `ma_context` с помощью `malloc()`. Причина этого в том, что pointer на context хранится в structure `ma_device`.

  Пример 1 — инициализация по умолчанию
  ---------------------------------- В примере ниже показано, как инициализировать context, используя конфигурацию по умолчанию.

  ```c
  ma_context context;
  ma_result result = ma_context_init(NULL, 0, NULL, &context);
  if (result != MA_SUCCESS) {
  Error.
  }
  ```

  Пример 2 — пользовательская конфигурация
  -------------------------------- В примере ниже показано, как инициализировать context с использованием пользовательских приоритетов серверной части и пользовательской конфигурации. В этом гипотетическом примере программа хочет отдать приоритет ALSA над PulseAudio в Linux. Они также хотят избежать использования серверной части WinMM в Windows, поскольку ее задержка слишком велика. Они также хотят, чтобы возвращалась ошибка, если действительный бэкэнд недоступен, чего они добиваются, исключив нулевой бэкэнд.

  Для настройки программа хочет захватывать любые сообщения журнала, чтобы их можно было, например, направить в файл журнала и пользовательский интерфейс.

  ```c
  ma_backend backends[] = {
  ma_backend_alsa,
  ma_backend_pulseaudio,
  ma_backend_wasapi,
  ma_backend_dsound
  };

  ma_log log;
  ma_log_init(&log);
  ma_log_register_callback(&log, ma_log_callback_init(my_log_callbac, pMyLogUserData));

  ma_context_config config = ma_context_config_init();
  config.pLog = &log; // Specify a custom log object in the config so any logs that are posted from ma_context_init() are captured.

  ma_context context;
  ma_result result = ma_context_init(backends, sizeof(backends)/sizeof(backends[0]), &config, &context);
  if (result != MA_SUCCESS) {
  Error.
  if (result == MA_NO_BACKEND) {
  Couldn't find an appropriate backend.
  }
  }

  You could also attach a log callback post-initialization:
  ma_log_register_callback(ma_context_get_log(&context), ma_log_callback_init(my_log_callback, pMyLogUserData));
  ```

  См. также
  -------- ma_context_config_init()
  ma_context_uninit()

  </details>

  **Реализация в заголовке:** [miniaudio.h:43359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-43359) · [Адаптер LMX: audio.lm2:43027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43027)

  Источник: [miniaudio.h:8110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-8110) · [Адаптер LMX: audio.lm2:43027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43027) · [miniaudio.h:8320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-8320) · [Адаптер LMX: audio.lm2:43027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43027)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5da0b77154ebe0fa).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_context_is_loopback_supported`](../../docs/core_catalog/bindings/audio.lm2#L54103)

  Определяет, поддерживает ли данный context режим обратной связи.

  **Форма вызова [`ma_context_is_loopback_supported`](../../docs/core_catalog/bindings/audio.lm2#L54103):**

  ```lm2
  audio\miniaudio\ma_context_is_loopback_supported(input_pContext)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter
  ---------- pContext (in)
  A pointer на запрашиваемый context.

  return value
  ------------ MA_TRUE, если context поддерживает режим обратной связи; MA_FALSE иначе.

  </details>

  **Реализация в заголовке:** [miniaudio.h:43772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-43772) · [Адаптер LMX: audio.lm2:54097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54097)

  Источник: [miniaudio.h:8537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-8537) · [Адаптер LMX: audio.lm2:54097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54097) · [miniaudio.h:8551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-8551) · [Адаптер LMX: audio.lm2:54097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54097)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_67b82b63ddb90591).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_context_sizeof`](../../docs/core_catalog/bindings/audio.lm2#L52876)

  Получает размер object ma_context.

  **Форма вызова [`ma_context_sizeof`](../../docs/core_catalog/bindings/audio.lm2#L52876):**

  ```lm2
  audio\miniaudio\ma_context_sizeof()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В основном это делается для того, чтобы binding знали, сколько memory выделить.

  </details>

  **Реализация в заголовке:** [miniaudio.h:43600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-43600) · [Адаптер LMX: audio.lm2:52870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52870)

  Источник: [miniaudio.h:8347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-8347) · [Адаптер LMX: audio.lm2:52870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52870) · [miniaudio.h:8352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-8352) · [Адаптер LMX: audio.lm2:52870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52870)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_796535609c793127).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_context_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54114)

  Деинициализирует context.

  **Фрагмент исходного примера:**

  ```c
      for (iDevice = 0; iDevice < captureDeviceCount; ++iDevice) {
          printf("    %u: %s\n", iDevice, pCaptureDeviceInfos[iDevice].name);
      }


      ma_context_uninit(&context);

      (void)argc;
      (void)argv;
      return 0;
  }
  ```

  Доступные способы работы со звуком зависят от системы. Лицензия примера — Unlicense OR MIT-0.

  **Форма вызова [`ma_context_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54114):**

  ```lm2
  audio\miniaudio\ma_context_uninit(input_pContext)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  return value
  ------------ MA_SUCCESS в случае успеха; в противном случае любой другой error code.

  Безопасность thread
  ------------- Небезопасно. Не вызывайте эту function в нескольких thread, поскольку некоторые серверные части читают и записывают глобальное состояние.

  Примечания
  ------- Результаты не определены, если вы вызываете это, когда любое устройство, созданное в этом context, все еще активно.

  См. также
  -------- ma_context_init()

  </details>

  **Реализация в заголовке:** [miniaudio.h:43578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-43578) · [Адаптер LMX: audio.lm2:54107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54107)

  Источник: [miniaudio.h:8322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-8322) · [Адаптер LMX: audio.lm2:54107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54107) · [miniaudio.h:8345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-8345) · [Адаптер LMX: audio.lm2:54107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54107)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_91de30e826d10485).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_get_backend_from_name`](../../docs/core_catalog/bindings/audio.lm2#L42968)

  Извлекает серверное перечисление по заданному имени.

  **Форма вызова [`ma_get_backend_from_name`](../../docs/core_catalog/bindings/audio.lm2#L42968):**

  ```lm2
  audio\miniaudio\ma_get_backend_from_name(input_pBackendName input_pBackend)
  ```

  **Реализация в заголовке:** [miniaudio.h:19625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-19625) · [Адаптер LMX: audio.lm2:42960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42960)

  Источник: [miniaudio.h:9663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9663) · [Адаптер LMX: audio.lm2:42960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42960) · [miniaudio.h:9666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9666) · [Адаптер LMX: audio.lm2:42960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42960)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6b31b932c6b69d3c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_get_backend_name`](../../docs/core_catalog/bindings/audio.lm2#L40700)

  Получает понятное имя для серверной части.

  **Форма вызова [`ma_get_backend_name`](../../docs/core_catalog/bindings/audio.lm2#L40700):**

  ```lm2
  audio\miniaudio\ma_get_backend_name(input_backend)
  ```

  **Реализация в заголовке:** [miniaudio.h:19616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-19616) · [Адаптер LMX: audio.lm2:40694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40694)

  Источник: [miniaudio.h:9658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9658) · [Адаптер LMX: audio.lm2:40694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40694) · [miniaudio.h:9661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9661) · [Адаптер LMX: audio.lm2:40694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40694)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d841b05b7c3681f3).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_get_enabled_backends`](../../docs/core_catalog/bindings/audio.lm2#L47148)

  Извлекает серверные части, включенные во время компиляции.

  **Форма вызова [`ma_get_enabled_backends`](../../docs/core_catalog/bindings/audio.lm2#L47148):**

  ```lm2
  audio\miniaudio\ma_get_enabled_backends(input_pBackends input_backendCap input_pBackendCount)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter
  ---------- pBackends (выходной, необязательный) pointer на buffer, который будет получать включенные серверные части. Установите значение NULL, чтобы получить счетчик серверной части. Установка емкости buffer на `MA_BACKEND_COUNT` гарантирует, что он будет достаточно большим для всех серверных частей.

  backendCap (in)
  Емкость buffer `pBackends`.

  pBackendCount (out)
  A pointer на переменную, которая будет получать счетчик включенного бэкэнда.

  return value
  ------------ MA_SUCCESS в случае успеха.
  MA_INVALID_ARGS, если `pBackendCount`, равен NULL.
  MA_NO_SPACE , если емкость `pBackends` недостаточно велика.

  Если возвращается `MA_NO_SPACE`, buffer `pBackends` будет заполнен значениями `*pBackendCount`.

  Безопасность thread
  ------------- Безопасно.

  Безопасность callback
  --------------- Безопасно.

  Примечания
  ------- Если вы хотите получить количество серверов, чтобы определить емкость buffer `pBackends`, вы можете вызвать эту function с `pBackends`, установленным в NULL.

  Это также будет перечислять нулевой бэкэнд. Если вы не хотите включать это, вам нужно проверить наличие `ma_backend_null` при переборе возвращаемых серверных частей и обработать его соответствующим образом. Альтернативно вы можете отключить его во время компиляции с помощью `MA_NO_NULL`.

  Возвращаемые серверные части определяются на основе настроек времени компиляции, а не платформы, на которой они в данный момент работают. Например, PulseAudio будет возвращен, если он был включен во время компиляции, даже если у пользователя фактически не установлен PulseAudio.

  Пример 1
  --------- В приведенном ниже примере извлекается счетчик включенного бэкэнда с использованием buffer фиксированного размера, выделенного в stack. buffer присваивается емкость `MA_BACKEND_COUNT`, что гарантирует, что он будет достаточно большим для хранения всех доступных серверных частей.
  Поскольку значение `MA_BACKEND_COUNT` всегда относительно небольшое, оно должно подойти для большинства сценариев.

  ```
  ma_backend enabledBackends[MA_BACKEND_COUNT];
  size_t enabledBackendCount;

  result = ma_get_enabled_backends(enabledBackends, MA_BACKEND_COUNT, &enabledBackendCount);
  if (result != MA_SUCCESS) {
  Failed to retrieve enabled backends. Should never happen in this example since all inputs are valid.
  }
  ```

  См. также
  -------- ma_is_backend_enabled()

  </details>

  **Реализация в заголовке:** [miniaudio.h:19762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-19762) · [Адаптер LMX: audio.lm2:47136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47136)

  Источник: [miniaudio.h:9673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9673) · [Адаптер LMX: audio.lm2:47136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47136) · [miniaudio.h:9744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9744) · [Адаптер LMX: audio.lm2:47136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47136)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d629b941e73aee8e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_is_backend_enabled`](../../docs/core_catalog/bindings/audio.lm2#L40710)

  Определяет, доступен ли данный серверный компонент среде компиляции.

  **Форма вызова [`ma_is_backend_enabled`](../../docs/core_catalog/bindings/audio.lm2#L40710):**

  ```lm2
  audio\miniaudio\ma_is_backend_enabled(input_backend)
  ```

  **Реализация в заголовке:** [miniaudio.h:19647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-19647) · [Адаптер LMX: audio.lm2:40704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40704)

  Источник: [miniaudio.h:9668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9668) · [Адаптер LMX: audio.lm2:40704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40704) · [miniaudio.h:9671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9671) · [Адаптер LMX: audio.lm2:40704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40704)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_50f6e010e9cfab2d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_is_loopback_supported`](../../docs/core_catalog/bindings/audio.lm2#L40716)

  Определяет, поддерживается ли серверной частью режим обратной связи.

  **Форма вызова [`ma_is_loopback_supported`](../../docs/core_catalog/bindings/audio.lm2#L40716):**

  ```lm2
  audio\miniaudio\ma_is_loopback_supported(input_backend)
  ```

  **Реализация в заголовке:** [miniaudio.h:19796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-19796) · [Адаптер LMX: audio.lm2:40704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40704)

  Источник: [miniaudio.h:9746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9746) · [Адаптер LMX: audio.lm2:40704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40704) · [miniaudio.h:9749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9749) · [Адаптер LMX: audio.lm2:40704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40704)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_82dffdfe227b15af).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
