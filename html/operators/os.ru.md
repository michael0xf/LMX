# Операционная система

Операционная система — библиотеки Apache APR, Apache APR-util, gb и SDL 3.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `os`.

Системные операции дают доступ к процессам, окружению, платформе и общим ресурсам приложения. Выбирайте раздел по ресурсу: загрузка модуля, запуск процесса, журналирование и время имеют собственный порядок подготовки и завершения.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L1564) | Память, строки, контейнеры, файлы и системные службы. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L14) | Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L1377) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L5428) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

## Связанные группы

- [Память](os-memory.ru.md) — `os\memory`.
- [Пути файловой системы](os-path.ru.md) — `os\path`.
- [Потоки и синхронизация](os-thread.ru.md) — `os\thread`.
- [Время](os-time.ru.md) — `os\time`.

## Содержание

- [Процессы и окружение](#purpose-process)
- [Динамические модули](#purpose-libraries)
- [Сведения о платформе](#purpose-platform)
- [Время, задержки и планирование](#purpose-timing)
- [Сигналы, события и callback](#purpose-hooks)
- [Инициализация и завершение](#purpose-initialization)
- [Системные вспомогательные операции](#purpose-support)

<a id="purpose-process"></a>
## Процессы и окружение

Процесс получает аргументы и окружение при запуске; окружение также доступно как набор именованных значений.

### Цикл жизни приложения

Точки входа и уведомления связывают запуск приложения, обработку событий и завершение.

| Аргументы | Назначение и применение |
| --- | --- |
| `argc`, `argv`, `mainFunction`, `reserved` | Командная строка и функция входа приложения. `reserved` в `RunApp` передают как `NULL`. |
| `appinit`, `appiter`, `appevent`, `appquit`, `appstate` | Callbacks и состояние приложения: init записывает адрес состояния в `appstate`, остальные callbacks получают этот адрес. |
| `event`, `result` | Входное событие для `appevent` и результат приложения для `appquit`. |
| `callback`, `userdata`, `wait_complete` | Функция для главного потока и её данные; `wait_complete` задаёт ожидание завершения вызова. |
| `name`, `style`, `hInst` | Имя класса окна Windows, флаги его стиля и дескриптор экземпляра приложения для RegisterApp. |

- [`os\AppEvent`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_16433e8a99b7f38b)

  Точка входа событий, реализованная в приложении, для приложений SDL_MAIN_USE_CALLBACKS.

  **Результат:** SDL_APP_FAILURE для завершения с ошибкой, SDL_APP_SUCCESS для успешного завершения, SDL_APP_CONTINUE для продолжения.

  **Форма вызова:** Обработчик, предоставляемый приложением или платформенным переносом, требует явной реализации со стороны владельца

  Источник: [load-bitmaps.c:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/examples/asyncio/01-load-bitmaps/load-bitmaps.c#L60) · [SDL_main.h:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_main.h#L398)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_16433e8a99b7f38b).

- [`os\AppInit`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1777e9ffd18d1ac6)

  Реализованная в приложении начальная точка входа для приложений SDL_MAIN_USE_CALLBACKS.

  **Результат:** SDL_APP_FAILURE для завершения с ошибкой, SDL_APP_SUCCESS для успешного завершения, SDL_APP_CONTINUE для продолжения.

  **Форма вызова:** Обработчик, предоставляемый приложением или платформенным переносом, требует явной реализации со стороны владельца

  Источник: [load-bitmaps.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/examples/asyncio/01-load-bitmaps/load-bitmaps.c#L26) · [SDL_main.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_main.h#L298)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1777e9ffd18d1ac6).

- [`os\AppIterate`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7f7223a500a4c7b4)

  Реализованная в приложении точка входа итерации для приложений SDL_MAIN_USE_CALLBACKS.

  **Результат:** SDL_APP_FAILURE для завершения с ошибкой, SDL_APP_SUCCESS для успешного завершения, SDL_APP_CONTINUE для продолжения.

  **Форма вызова:** Обработчик, предоставляемый приложением или платформенным переносом, требует явной реализации со стороны владельца

  Источник: [load-bitmaps.c:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/examples/asyncio/01-load-bitmaps/load-bitmaps.c#L70) · [SDL_main.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_main.h#L347)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7f7223a500a4c7b4).

- [`os\AppQuit`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ebd2fb37871bcc9c)

  Реализованная в приложении точка входа deinit для приложений SDL_MAIN_USE_CALLBACKS.

  **Форма вызова:** Обработчик, предоставляемый приложением или платформенным переносом, требует явной реализации со стороны владельца

  Источник: [load-bitmaps.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/examples/asyncio/01-load-bitmaps/load-bitmaps.c#L113) · [SDL_main.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_main.h#L447)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ebd2fb37871bcc9c).

- [`os\EnterAppMainCallbacks`](../../docs/core_catalog/bindings/os.lm2#L5945)

  Точка входа для использования SDL в SDL_MAIN_USE_CALLBACKS.

  **Результат:** стандартное основное return value Unix.

  **Форма вызова:**

  ```lm2
  os\sdl\EnterAppMainCallbacks(argc := input_argc; argv := input_argv; appinit := input_appinit; appiter := input_appiter; appevent := input_appevent; appquit := input_appquit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_main.h:584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_main.h#L584) · [SDL_main.h:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_main.h#L609)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d2a983008b88633a).

- [`os\IsMainThread`](../../docs/core_catalog/bindings/os.lm2#L6220)

  Возвращает значение, является ли это main thread.

  **Результат:** true, если этот thread является основным, или false в противном случае.

  **Форма вызова:**

  ```lm2
  os\sdl\IsMainThread()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_init.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L312) · [SDL_init.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L330)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d101cc35c238a113).

- [`os\RegisterApp`](../../docs/core_catalog/bindings/os.lm2#L5828)

  Зарегистрируйте class окна win32 для использования SDL.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова:**

  ```lm2
  os\sdl\RegisterApp(name := input_name; style := input_style; hInst := input_hInst)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_main.h:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_main.h#L614) · [SDL_main.h:641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_main.h#L641)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f2c3d41a0b2497a3).

- [`os\RunApp`](../../docs/core_catalog/bindings/os.lm2#L5969)

  Инициализирует и запускает приложение SDL, выполняя инициализацию для конкретной платформы перед вызовом вашего mainFunction и очистку после его возврата, если это необходимо для конкретной платформы, в противном случае он просто вызывает mainFunction.

  **Результат:** return value из mainFunction: 0  в случае успеха, в противном случае — неудачи; SDL_GetError() может содержать дополнительную информацию об ошибке.

  **Форма вызова:**

  ```lm2
  os\sdl\RunApp(argc := input_argc; argv := input_argv; mainFunction := input_mainFunction; reserved := input_reserved)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_sysmain_runapp.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/main/windows/SDL_sysmain_runapp.c#L28) · [SDL_main.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_main.h#L551)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_58b8860345fb186f).

- [`os\RunOnMainThread`](../../docs/core_catalog/bindings/os.lm2#L5682)

  Вызов function в main thread во время обработки события.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова:**

  ```lm2
  os\sdl\RunOnMainThread(callback := input_callback; userdata := input_userdata; wait_complete := input_wait_complete)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_init.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L343) · [SDL_init.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L367)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_47a3c881b263302a).

- [`os\SetMainReady`](../../docs/core_catalog/bindings/os.lm2#L6448)

  Обход сбоя SDL_Init(), если SDL_main() не используется в качестве точки входа.

  **Форма вызова:**

  ```lm2
  os\sdl\SetMainReady()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_main.h:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_main.h#L534) · [SDL_main.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_main.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3e399e4afaaea0e0).

- [`os\UnregisterApp`](../../docs/core_catalog/bindings/os.lm2#L6454)

  Отмените регистрацию class окна win32 из вызова SDL_RegisterApp.

  **Форма вызова:**

  ```lm2
  os\sdl\UnregisterApp()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_windowsevents.c:2862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/video/windows/SDL_windowsevents.c#L2862) · [SDL_main.h:643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_main.h#L643)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_39150ed3c0075b9f).

- [`os\main`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_293475c79c20503d)

  Предоставляемая приложением function для входа в программу.

  **Результат:** основной код возврата ANSI-C; обычно 0 считается успешным завершением программы, а небольшие ненулевые значения считаются ошибками.

  **Форма вызова:** Обработчик, предоставляемый приложением или платформенным переносом, требует явной реализации со стороны владельца

  Источник: [SDL_main.h:501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_main.h#L501) · [SDL_main.h:532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_main.h#L532)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_293475c79c20503d).

### Окружение и свойства приложения

Именованные параметры хранят значения окружения, настройки и свойства приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `env`, `populated` | SDL environment хранит набор переменных; `populated` выбирает копирование текущего process environment при создании. |
| `name`, `envvar`, `value`, `overwrite` | Имя выбирает переменную; setter записывает `value`, `overwrite` разрешает замену. APR env_get записывает найденное значение через выходной `value`. |
| `pool` | APR `pool` владеет возвращённой копией строкового значения. |

- [`os\CreateEnvironment`](../../docs/core_catalog/bindings/os.lm2#L5509)

  Создайте набор переменных среды

  **Результат:** pointer на новую среду или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова:**

  ```lm2
  os\sdl\CreateEnvironment(populated := input_populated)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:1675](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1675) · [SDL_stdinc.h:1695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1695)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_49e2d8e9e0cf1f7a).

- [`os\DestroyEnvironment`](../../docs/core_catalog/bindings/os.lm2#L6477)

  Уничтожить набор переменных среды.

  **Форма вызова:**

  ```lm2
  os\sdl\DestroyEnvironment(env := input_env)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:1783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1783) · [SDL_stdinc.h:1795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1795)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0b176b03917fb8f2).

- [`os\GetEnvironment`](../../docs/core_catalog/bindings/os.lm2#L6358)

  Получите среду процесса.

  **Результат:** pointer на среду процесса или NULL при сбое; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова:**

  ```lm2
  os\sdl\GetEnvironment()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_stdinc.h:1652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1652) · [SDL_stdinc.h:1673](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1673)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0dd8ca0d8e317684).

- [`os\GetEnvironmentVariable`](../../docs/core_catalog/bindings/os.lm2#L5996)

  Получите значение переменной в среде.

  **Результат:** pointer на значение переменной или NULL, если его невозможно найти.

  **Форма вызова:**

  ```lm2
  os\sdl\GetEnvironmentVariable(env := input_env; name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:1697](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1697) · [SDL_stdinc.h:1715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1715)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5ac6eab9fd1974fe).

- [`os\GetEnvironmentVariables`](../../docs/core_catalog/bindings/os.lm2#L6468)

  Получите все переменные в среде.

  **Результат:** NULL завершаемый array pointer на переменные среды в форме "variable=value" или NULL в случае сбоя; вызовите SDL_GetError() для получения дополнительной информации. Это единственное выделение, которое следует освободить с помощью SDL_free(), когда оно больше не нужно.

  **Форма вызова:**

  ```lm2
  os\sdl\GetEnvironmentVariables(env := input_env)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:1717](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1717) · [SDL_stdinc.h:1736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1736)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7e2f2a62dfd4e5bf).

- [`os\SetEnvironmentVariable`](../../docs/core_catalog/bindings/os.lm2#L6015)

  Установите значение переменной в среде.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова:**

  ```lm2
  os\sdl\SetEnvironmentVariable(env := input_env; name := input_name; value := input_value; overwrite := input_overwrite)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:1738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1738) · [SDL_stdinc.h:1760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1760)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ae736995ea2c6229).

- [`os\UnsetEnvironmentVariable`](../../docs/core_catalog/bindings/os.lm2#L5983)

  Очистите переменную из среды.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова:**

  ```lm2
  os\sdl\UnsetEnvironmentVariable(env := input_env; name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:1762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1762) · [SDL_stdinc.h:1781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1781)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2cd888fe531c9cf6).

- [`os\getenv`](../../docs/core_catalog/bindings/os.lm2#L5564)

  Получите значение переменной в среде.

  **Результат:** pointer на значение переменной или NULL, если его невозможно найти.

  **Форма вызова:**

  ```lm2
  os\sdl\getenv(name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:1797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1797) · [SDL_stdinc.h:1812](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1812)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_da1d10744d2ccfef).

- [`os\getenv_unsafe`](../../docs/core_catalog/bindings/os.lm2#L5571)

  Получите значение переменной в среде.

  **Результат:** pointer на значение переменной или NULL, если его невозможно найти.

  **Форма вызова:**

  ```lm2
  os\sdl\getenv_unsafe(name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:1814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1814) · [SDL_stdinc.h:1836](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1836)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7f72c3a1b39c910a).

- [`os\setenv_unsafe`](../../docs/core_catalog/bindings/os.lm2#L5859)

  Установите значение переменной в среде.

  **Результат:** 0 в случае успеха, -1 в случае ошибки.

  **Форма вызова:**

  ```lm2
  os\sdl\setenv_unsafe(name := input_name; value := input_value; overwrite := input_overwrite)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:1838](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1838) · [SDL_stdinc.h:1854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1854)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e5793bd5f4d36ffd).

- [`os\unsetenv_unsafe`](../../docs/core_catalog/bindings/os.lm2#L5582)

  Очистите переменную из среды.

  **Результат:** 0 в случае успеха, -1 в случае ошибки.

  **Форма вызова:**

  ```lm2
  os\sdl\unsetenv_unsafe(name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_getenv.c:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/stdlib/SDL_getenv.c#L479) · [SDL_stdinc.h:1856](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1856)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6dfc0e14e44717b5).

- [`os\env_delete`](../../docs/core_catalog/bindings/os.lm2#L164)

  Удаление переменной из среды

  **Форма вызова:**

  ```lm2
  os\apr\env_delete(envvar := input_envvar; pool := input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_env.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_env.h#L54) · [apr_env.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_env.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_07eebfbbe25f6baf).

- [`os\env_get`](../../docs/core_catalog/bindings/os.lm2#L1073)

  Получить значение переменной среды

  **Форма вызова:**

  ```lm2
  os\apr\env_get(value := input_value; envvar := input_envvar; pool := input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_env.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_env.h#L36) · [apr_env.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_env.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ba986ba3495420e2).

- [`os\env_set`](../../docs/core_catalog/bindings/os.lm2#L137)

  Установите значение переменной среды

  **Форма вызова:**

  ```lm2
  os\apr\env_set(envvar := input_envvar; value := input_value; pool := input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_env.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_env.h#L45) · [apr_env.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_env.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_a171191e79501ac3).

- [`os\set_env`](../../docs/core_catalog/bindings/os.lm2#L1659)

  **Форма вызова:**

  ```lm2
  os\gb\set_env(name := input_name; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:2150](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2150)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_f56591458d7bf7d7).

- [`os\unset_env`](../../docs/core_catalog/bindings/os.lm2#L1649)

  **Форма вызова:**

  ```lm2
  os\gb\unset_env(name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:2151](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2151)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_2d35e76072c95fdd).

### Платформа и возможности процессора

Запросы возвращают свойства текущей платформы, устройств и доступных наборов инструкций.

Аргументов нет: `SDL_GDKSuspendComplete` сообщает системе о завершении подготовки к suspend; `SDL_GetAndroidJNIEnv` возвращает JNI environment текущего потока.

- [`os\GDKSuspendComplete`](../../docs/core_catalog/bindings/os.lm2#L6376)

  callback из приложения, чтобы продолжить приостановку.

  **Форма вызова:**

  ```lm2
  os\sdl\GDKSuspendComplete()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_main.h:664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_main.h#L664) · [SDL_main.h:688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_main.h#L688)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2291481e9710e35a).

- [`os\GetAndroidJNIEnv`](../../docs/core_catalog/bindings/os.lm2#L6347)

  Получите среду собственного интерфейса Android Java текущего thread.

  **Результат:** pointer на object собственного интерфейса Java (JNIEnv), к которому прикреплен текущий thread, или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова:**

  ```lm2
  os\sdl\GetAndroidJNIEnv()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_android.c:2815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/core/android/SDL_android.c#L2815) · [SDL_system.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L306)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f213fa675fa533a2).

### Создание и завершение процессов

Процесс запускают с аргументами и окружением; отдельные методы читают его потоки и ожидают завершения.

| Аргументы | Назначение и применение |
| --- | --- |
| `ospmutex`, `pmutex`, `mech`, `cont`, `register_cleanup` | APR преобразует системный межпроцессный mutex и APR mutex; `mech` задаёт механизм, `cont` — pool, `register_cleanup` — регистрацию очистки. |
| `dll`, `proc_name` | GB `dll` handle и имя экспортируемой функции; результат — адрес найденной функции. |

- [`os\os_proc_mutex_get`](../../docs/core_catalog/bindings/os.lm2#L289)

  Преобразование mutex proc из type apr в type, специфичный для ОС.

  **Форма вызова:**

  ```lm2
  os\apr\os_proc_mutex_get(ospmutex := input_ospmutex; pmutex := input_pmutex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_portable.h:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L250) · [apr_portable.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L255)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_f73beff92e8eee36).

- [`os\os_proc_mutex_get_ex`](../../docs/core_catalog/bindings/os.lm2#L305)

  Преобразование mutex proc из type apr в type, специфичный для ОС, а также предоставление механизма, используемого mutex apr. Позволяет устранить неоднозначность для платформ с несколькими доступными механизмами.

  **Форма вызова:**

  ```lm2
  os\apr\os_proc_mutex_get_ex(ospmutex := input_ospmutex; pmutex := input_pmutex; mech := input_mech)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_portable.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L258) · [apr_portable.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L267)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_103e1f21caace1ff).

- [`os\os_proc_mutex_put`](../../docs/core_catalog/bindings/os.lm2#L918)

  Преобразование mutex proc из type, специфичного для ОС, в type APR

  **Форма вызова:**

  ```lm2
  os\apr\os_proc_mutex_put(pmutex := input_pmutex; ospmutex := input_ospmutex; cont := input_cont)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_portable.h:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L431) · [apr_portable.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L437)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_380e841a4697e681).

- [`os\os_proc_mutex_put_ex`](../../docs/core_catalog/bindings/os.lm2#L903)

  Преобразуйте mutex proc из type, специфичного для операционной системы, в type apr, используя указанный механизм. Позволяет устранить неоднозначность для платформ с несколькими доступными механизмами.

  **Форма вызова:**

  ```lm2
  os\apr\os_proc_mutex_put_ex(pmutex := input_pmutex; ospmutex := input_ospmutex; mech := input_mech; register_cleanup := input_register_cleanup; cont := input_cont)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_portable.h:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L441) · [apr_portable.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L453)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_daf00ada496a008e).

- [`os\dll_proc_address`](../../docs/core_catalog/bindings/os.lm2#L1826)

  **Форма вызова:**

  ```lm2
  os\gb\dll_proc_address(dll := input_dll; proc_name := input_proc_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:2109](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2109)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_b34e3a65d224ff34).

### Побайтовые и низкоуровневые операции

Методы преобразуют значения, адреса и диапазоны памяти, используемые системными службами.

`code` — код завершения процесса, передаваемый `gb_exit`.

- [`os\exit`](../../docs/core_catalog/bindings/os.lm2#L1700)

  **Форма вызова:**

  ```lm2
  os\gb\exit(code := input_code)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:2148](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2148)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_67bdb86ff98eddd6).

<a id="purpose-libraries"></a>
## Динамические модули

Модуль загружают, находят в нём именованный символ и удерживают загруженным на время использования найденного адреса.

| Аргументы | Назначение и применение |
| --- | --- |
| `handle`, `name`, `sofile`, `path`, `ctx`, `pool` | Load открывает dynamic module по пути; symbol lookup получает `handle` и имя export. `pool`/`ctx` владеет APR module. |
| `dso`, `res_handle`, `ressym`, `symname`, `aprdso`, `thedso` | Выходы получают module/symbol; get/put преобразует APR `dso` `handle` в native `handle` и обратно. |
| `buf`, `bufsize` | `dso_error` записывает текст ошибки в буфер указанной ёмкость в байтах. |

- [`os\LoadFunction`](../../docs/core_catalog/bindings/os.lm2#L6041)

  Найдите адрес именованной function в общем object.

  **Результат:** pointer на function или NULL при сбое; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова:**

  ```lm2
  os\sdl\LoadFunction(handle := input_handle; name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_loadso.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_loadso.h#L95) · [SDL_loadso.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_loadso.h#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_aee954a28fa03a60).

- [`os\LoadObject`](../../docs/core_catalog/bindings/os.lm2#L5612)

  Динамическая загрузка общего object.

  **Результат:** непрозрачный pointer на handle object или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова:**

  ```lm2
  os\sdl\LoadObject(sofile := input_sofile)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_sysloadso.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/loadso/dlopen/SDL_sysloadso.c#L26) · [SDL_loadso.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_loadso.h#L79)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ab0e88c4c9760931).

- [`os\UnloadObject`](../../docs/core_catalog/bindings/os.lm2#L6487)

  Выгрузить общий object из memory.

  **Форма вызова:**

  ```lm2
  os\sdl\UnloadObject(handle := input_handle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_loadso.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_loadso.h#L123) · [SDL_loadso.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_loadso.h#L137)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fb453615a28982ad).

- [`os\dso_error`](../../docs/core_catalog/bindings/os.lm2#L222)

  Сообщайте дополнительную информацию в случае сбоя function DSO.

  **Форма вызова:**

  ```lm2
  os\apr\dso_error(dso := input_dso; buf := input_buf; bufsize := input_bufsize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_dso.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_dso.h#L78) · [apr_dso.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_dso.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_67188f2b45dcc57e).

- [`os\dso_load`](../../docs/core_catalog/bindings/os.lm2#L778)

  Загрузите библиотеку DSO. Нам необходимо предоставить альтернативу RTLD_GLOBAL, которая на сегодняшний день является единственным поддерживаемым method загрузки DSO.

  **Форма вызова:**

  ```lm2
  os\apr\dso_load(res_handle := input_res_handle; path := input_path; ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_dso.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_dso.h#L51) · [apr_dso.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_dso.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ff55f1bc0152a70c).

- [`os\dso_sym`](../../docs/core_catalog/bindings/os.lm2#L207)

  Загрузите символ из handle DSO.

  **Форма вызова:**

  ```lm2
  os\apr\dso_sym(ressym := input_ressym; handle := input_handle; symname := input_symname)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_dso.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_dso.h#L68) · [apr_dso.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_dso.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_536eed7b2f3a1871).

- [`os\dso_unload`](../../docs/core_catalog/bindings/os.lm2#L1134)

  Закройте библиотеку DSO.

  **Форма вызова:**

  ```lm2
  os\apr\dso_unload(handle := input_handle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_dso.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_dso.h#L62) · [apr_dso.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_dso.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_6bb665cf0f04d669).

- [`os\os_dso_handle_get`](../../docs/core_catalog/bindings/os.lm2#L250)

  преобразовать handle apr dso в специфичный для ОС

  **Форма вызова:**

  ```lm2
  os\apr\os_dso_handle_get(dso := input_dso; aprdso := input_aprdso)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_portable.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L508) · [apr_portable.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L513)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_a73adf254f0a530a).

- [`os\os_dso_handle_put`](../../docs/core_catalog/bindings/os.lm2#L762)

  преобразовать handle dso из ОС, специфичной для апреля

  **Форма вызова:**

  ```lm2
  os\apr\os_dso_handle_put(dso := input_dso; thedso := input_thedso; pool := input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_portable.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L498) · [apr_portable.h:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L504)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_e5f269d6ae4657e4).

<a id="purpose-platform"></a>
## Сведения о платформе

Запросы возвращают особенности текущей ОС, процессора и платформенных ресурсов.

### Платформа и возможности процессора

Запросы возвращают свойства текущей платформы, устройств и доступных наборов инструкций.

| Аргументы | Назначение и применение |
| --- | --- |
| `displayID`, `adapterIndex`, `outputIndex`, `outUserHandle`, `outTaskQueue` | Display ID выбирает монитор; выходные указатели получают native adapter/output `index` или GDK user/task queue. |
| `seconds`, `percent` | `SDL_GetPowerInfo` записывает оценку оставшегося времени в секундах и заряд в процентах; -1 означает неизвестную оценку. |
| `permission`, `cb`, `userdata`, `command`, `param` | Android `permission` request получает имя разрешения и callback с пользовательскими данными; SendAndroidMessage передаёт `command` и `param` платформенному обработчику. |
| `message`, `duration`, `gravity`, `xoffset`, `yoffset` | Android toast получает текст, длительность показа, `gravity` и pixel offsets. |
| `p`, `a`, `window_title`, `width`, `height`, `window_flags`, `major`, `minor`, `core`, `compatible` | GB platform `p` создаётся с allocator `a`, размером окна и flags; OpenGL-форма дополнительно задаёт версию и profile. |
| `str`, `index`, `left_motor`, `right_motor`, `x`, `y` | Clipboard/`title` получает строку; controller vibration выбирает `index` и силы моторов, позиционирование — координаты. |
| `fullscreen_desktop`, `show`, `varargs` | `fullscreen_desktop` выбирает полноэкранный режим рабочего стола; `show` управляет видимостью курсора. `varargs` передаёт значения для строки формата заголовка окна. |

- [`os\GetAndroidActivity`](../../docs/core_catalog/bindings/os.lm2#L6339)

  Получите instance Java class активности Android.

  **Результат:** проект задания, представляющий instance class Activity приложения Android, или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова:**

  ```lm2
  os\sdl\GetAndroidActivity()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_system.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L328) · [SDL_system.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L351)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_61c08d1b0022821a).

- [`os\GetAndroidCachePath`](../../docs/core_catalog/bindings/os.lm2#L6252)

  Получите путь, используемый для кэширования данных для этого приложения Android.

  **Результат:** путь, используемый для cache этого приложения в случае успеха, или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова:**

  ```lm2
  os\sdl\GetAndroidCachePath()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_system.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L502) · [SDL_system.h:522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L522)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_16df6890f201f682).

- [`os\GetAndroidExternalStoragePath`](../../docs/core_catalog/bindings/os.lm2#L6260)

  Получите путь, используемый для внешнего storage для этого приложения Android.

  **Результат:** путь, используемый для внешнего storage этого приложения в случае успеха, или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова:**

  ```lm2
  os\sdl\GetAndroidExternalStoragePath()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_system.h:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L478) · [SDL_system.h:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L500)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_56a1ce6be78b67ac).

- [`os\GetAndroidExternalStorageState`](../../docs/core_catalog/bindings/os.lm2#L6091)

  Получите текущее состояние внешнего storage для этого приложения Android.

  **Результат:** текущее состояние внешнего storage или 0, если внешнее storage в данный момент недоступно.

  **Форма вызова:**

  ```lm2
  os\sdl\GetAndroidExternalStorageState()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_system.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L461) · [SDL_system.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L476)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f94d0851df334f41).

- [`os\GetAndroidInternalStoragePath`](../../docs/core_catalog/bindings/os.lm2#L6267)

  Получите путь, используемый для внутренней памяти этого приложения Android.

  **Результат:** путь, используемый для внутреннего storage, или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова:**

  ```lm2
  os\sdl\GetAndroidInternalStoragePath()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_system.h:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L438) · [SDL_system.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L459)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d605b5595ddb91a5).

- [`os\GetAndroidSDKVersion`](../../docs/core_catalog/bindings/os.lm2#L6292)

  Запросить уровень Android API текущего устройства.

  **Результат:** уровень Android API.

  **Форма вызова:**

  ```lm2
  os\sdl\GetAndroidSDKVersion()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_system.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L353) · [SDL_system.h:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L389)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e21c7bd64425c08b).

- [`os\GetCPUCacheLineSize`](../../docs/core_catalog/bindings/os.lm2#L6299)

  Определите размер строки cache L1 для CPU.

  **Результат:** размер строки cache L1 для CPU в byte.

  **Форма вызова:**

  ```lm2
  os\sdl\GetCPUCacheLineSize()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_cpuinfo.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L75) · [SDL_cpuinfo.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_13df3323a48f3c3b).

- [`os\GetDXGIOutputInfo`](../../docs/core_catalog/bindings/os.lm2#L5640)

  Получите index адаптера и выхода DXGI для указанного дисплея.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова:**

  ```lm2
  os\sdl\GetDXGIOutputInfo(displayID := input_displayID; adapterIndex := input_adapterIndex; outputIndex := input_outputIndex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_system.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L116) · [SDL_system.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_766ba448b566e769).

- [`os\GetDirect3D9AdapterIndex`](../../docs/core_catalog/bindings/os.lm2#L5438)

  Получите index адаптера D3D9, соответствующий указанному дисплею.

  **Результат:** index адаптера D3D9 в случае успеха или -1 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова:**

  ```lm2
  os\sdl\GetDirect3D9AdapterIndex(displayID := input_displayID)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_system.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L102) · [SDL_system.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7fee4d8f55ef52d7).

- [`os\GetGDKDefaultUser`](../../docs/core_catalog/bindings/os.lm2#L6511)

  Получает ссылку на handle пользователя по умолчанию для GDK.

  **Результат:** true в случае успеха или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова:**

  ```lm2
  os\sdl\GetGDKDefaultUser(outUserHandle := input_outUserHandle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_system.h:817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L817) · [SDL_system.h:830](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L830)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6b3390127801f7d6).

- [`os\GetGDKTaskQueue`](../../docs/core_catalog/bindings/os.lm2#L6499)

  Получает ссылку на глобальный handle queue асинхронных задач для GDK, инициализируя при необходимости.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова:**

  ```lm2
  os\sdl\GetGDKTaskQueue(outTaskQueue := input_outTaskQueue)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_system.h:801](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L801) · [SDL_system.h:815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L815)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_872e7e2f3583dcaf).

- [`os\GetPowerInfo`](../../docs/core_catalog/bindings/os.lm2#L6528)

  Получите текущие сведения об источнике питания.

  **Результат:** текущее состояние батареи или `SDL_POWERSTATE_ERROR` в случае неисправности; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова:**

  ```lm2
  os\sdl\GetPowerInfo(seconds := input_seconds; percent := input_percent)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_power.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_power.h#L66) · [SDL_power.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_power.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4664260aa60f8771).

- [`os\GetRevision`](../../docs/core_catalog/bindings/os.lm2#L6282)

  Получите версию кода библиотеки SDL, связанной с вашей программой.

  **Результат:** произвольная string, однозначно определяющая точную версию используемой библиотеки SDL.

  **Форма вызова:**

  ```lm2
  os\sdl\GetRevision()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL.c:754](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/SDL.c#L754) · [SDL_version.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_version.h#L162)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f6a0b123543054c1).

- [`os\GetSIMDAlignment`](../../docs/core_catalog/bindings/os.lm2#L6368)

  Сообщите о согласовании, которое необходимо этой системе для распределений SIMD.

  **Результат:** alignment в byte, необходимое для доступных, известных инструкций SIMD.

  **Форма вызова:**

  ```lm2
  os\sdl\GetSIMDAlignment()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_cpuinfo.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L323) · [SDL_cpuinfo.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L345)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_748e7ae9415dcbdb).

- [`os\GetSystemPageSize`](../../docs/core_catalog/bindings/os.lm2#L6314)

  Сообщите размер страницы memory.

  **Результат:** размер одной страницы memory в byte или 0, если SDL не может определить эту информацию.

  **Форма вызова:**

  ```lm2
  os\sdl\GetSystemPageSize()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_cpuinfo.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L347) · [SDL_cpuinfo.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L366)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_da41d10165d3f622).

- [`os\GetSystemRAM`](../../docs/core_catalog/bindings/os.lm2#L6321)

  Получите сумму RAM, настроенную в системе.

  **Результат:** Объём RAM, установленной в системе, в MiB.

  **Форма вызова:**

  ```lm2
  os\sdl\GetSystemRAM()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_cpuinfo.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L312) · [SDL_cpuinfo.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L321)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_622efd5d67b10966).

- [`os\GetVersion`](../../docs/core_catalog/bindings/os.lm2#L6328)

  Получите версию SDL, связанную с вашей программой.

  **Результат:** версия связанной библиотеки.

  **Форма вызова:**

  ```lm2
  os\sdl\GetVersion()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL.c:748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/SDL.c#L748) · [SDL_version.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_version.h#L142)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a394e04aaf5c17f8).

- [`os\HasARMSIMD`](../../docs/core_catalog/bindings/os.lm2#L6108)

  Определите, поддерживает ли CPU функции ARM SIMD (ARMv6).

  **Результат:** true, если CPU имеет функции ARM SIMD , или false, если нет.

  **Форма вызова:**

  ```lm2
  os\sdl\HasARMSIMD()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_cpuinfo.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L254) · [SDL_cpuinfo.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L269)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d8288bd332e40020).

- [`os\HasAVX`](../../docs/core_catalog/bindings/os.lm2#L6115)

  Определите, имеет ли CPU функции AVX.

  **Результат:** true, если CPU имеет функции AVX, или false, если нет.

  **Форма вызова:**

  ```lm2
  os\sdl\HasAVX()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_cpuinfo.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L206) · [SDL_cpuinfo.h:220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L220)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0ce97b6961d18ee4).

- [`os\HasAVX2`](../../docs/core_catalog/bindings/os.lm2#L6122)

  Определите, имеет ли CPU функции AVX2.

  **Результат:** true, если CPU имеет функции AVX2, или false, если нет.

  **Форма вызова:**

  ```lm2
  os\sdl\HasAVX2()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_cpuinfo.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L222) · [SDL_cpuinfo.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L236)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c4cd3c9c99491684).

- [`os\HasAVX512F`](../../docs/core_catalog/bindings/os.lm2#L6129)

  Определите, имеет ли CPU функции AVX-512F (foundation).

  **Результат:** true, если CPU имеет функции AVX-512F , или false, если нет.

  **Форма вызова:**

  ```lm2
  os\sdl\HasAVX512F()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_cpuinfo.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L238) · [SDL_cpuinfo.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L252)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f31c629140eaff62).

- [`os\HasAltiVec`](../../docs/core_catalog/bindings/os.lm2#L6136)

  Определите, поддерживает ли CPU функции AltiVec.

  **Результат:** true, если CPU имеет функции AltiVec, или false, если нет.

  **Форма вызова:**

  ```lm2
  os\sdl\HasAltiVec()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_cpuinfo.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L89) · [SDL_cpuinfo.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_06308db5aacdc075).

- [`os\HasLASX`](../../docs/core_catalog/bindings/os.lm2#L6143)

  Определите, имеет ли CPU функции LASX (LOONGARCH SIMD) .

  **Результат:** true, если CPU имеет функции LOONGARCH LASX , или false, если нет.

  **Форма вызова:**

  ```lm2
  os\sdl\HasLASX()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_cpuinfo.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L298) · [SDL_cpuinfo.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L310)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_81b9c5c9f3911665).

- [`os\HasLSX`](../../docs/core_catalog/bindings/os.lm2#L6150)

  Определите, имеет ли CPU функции LSX (LOONGARCH SIMD) .

  **Результат:** true, если CPU имеет функции LOONGARCH LSX , или false, если нет.

  **Форма вызова:**

  ```lm2
  os\sdl\HasLSX()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_cpuinfo.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L284) · [SDL_cpuinfo.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L296)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2f52d67ce6ce55f2).

- [`os\HasMMX`](../../docs/core_catalog/bindings/os.lm2#L6157)

  Определите, имеет ли CPU функции MMX.

  **Результат:** true, если CPU имеет функции MMX, или false, если нет.

  **Форма вызова:**

  ```lm2
  os\sdl\HasMMX()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_cpuinfo.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L103) · [SDL_cpuinfo.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_af61232b51f75aec).

- [`os\HasNEON`](../../docs/core_catalog/bindings/os.lm2#L6164)

  Определите, имеет ли CPU функции NEON (ARM SIMD) .

  **Результат:** true, если CPU имеет функции ARM NEON , или false, если нет.

  **Форма вызова:**

  ```lm2
  os\sdl\HasNEON()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_cpuinfo.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L271) · [SDL_cpuinfo.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L282)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c7a434ef3ee9b3a7).

- [`os\HasSSE`](../../docs/core_catalog/bindings/os.lm2#L6171)

  Определите, имеет ли CPU функции SSE.

  **Результат:** true, если CPU имеет функции SSE, или false, если нет.

  **Форма вызова:**

  ```lm2
  os\sdl\HasSSE()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_cpuinfo.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L116) · [SDL_cpuinfo.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L132)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_849460993c8712d6).

- [`os\HasSSE2`](../../docs/core_catalog/bindings/os.lm2#L6178)

  Определите, имеет ли CPU функции SSE2.

  **Результат:** true, если CPU имеет функции SSE2, или false, если нет.

  **Форма вызова:**

  ```lm2
  os\sdl\HasSSE2()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_cpuinfo.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L134) · [SDL_cpuinfo.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L150)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8dd9654c9a5ba5c0).

- [`os\HasSSE3`](../../docs/core_catalog/bindings/os.lm2#L6185)

  Определите, имеет ли CPU функции SSE3.

  **Результат:** true, если CPU имеет функции SSE3, или false, если нет.

  **Форма вызова:**

  ```lm2
  os\sdl\HasSSE3()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_cpuinfo.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L152) · [SDL_cpuinfo.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L168)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e210b56211613350).

- [`os\HasSSE41`](../../docs/core_catalog/bindings/os.lm2#L6192)

  Определите, имеет ли CPU функции SSE4.1 .

  **Результат:** true, если CPU имеет функции SSE4.1 , или false, если нет.

  **Форма вызова:**

  ```lm2
  os\sdl\HasSSE41()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_cpuinfo.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L170) · [SDL_cpuinfo.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L186)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b36cb2a1ebb24604).

- [`os\HasSSE42`](../../docs/core_catalog/bindings/os.lm2#L6199)

  Определите, имеет ли CPU функции SSE4.2 .

  **Результат:** true, если CPU имеет функции SSE4.2 , или false, если нет.

  **Форма вызова:**

  ```lm2
  os\sdl\HasSSE42()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_cpuinfo.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L188) · [SDL_cpuinfo.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L204)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b1c9112d034f75dc).

- [`os\RequestAndroidPermission`](../../docs/core_catalog/bindings/os.lm2#L5810)

  Запрашивайте разрешения во время выполнения асинхронно.

  **Результат:** true, если запрос был отправлен, false, если при отправке произошла ошибка. Результат запроса сообщается только через callback, а не через return value.

  **Форма вызова:**

  ```lm2
  os\sdl\RequestAndroidPermission(permission := input_permission; cb := input_cb; userdata := input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_system.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L537) · [SDL_system.h:571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L571)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e1f257b8e07dad10).

- [`os\SendAndroidBackButton`](../../docs/core_catalog/bindings/os.lm2#L6442)

  Запустите поведение кнопки «Назад» в системе Android.

  **Форма вызова:**

  ```lm2
  os\sdl\SendAndroidBackButton()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_system.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L413) · [SDL_system.h:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L420)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3cf603e2f92d3ea1).

- [`os\SendAndroidMessage`](../../docs/core_catalog/bindings/os.lm2#L5750)

  Отправьте пользовательскую команду в SDLActivity.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова:**

  ```lm2
  os\sdl\SendAndroidMessage(command := input_command; param := input_param)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_android.c:2681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/core/android/SDL_android.c#L2681) · [SDL_system.h:601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L601)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_415bdc74e890f9a8).

- [`os\ShowAndroidToast`](../../docs/core_catalog/bindings/os.lm2#L5895)

  Показывает всплывающее уведомление Android.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова:**

  ```lm2
  os\sdl\ShowAndroidToast(message := input_message; duration := input_duration; gravity := input_gravity; xoffset := input_xoffset; yoffset := input_yoffset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_system.h:573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L573) · [SDL_system.h:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L599)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7fa76b7e944582bf).

- [`os\platform_destroy`](../../docs/core_catalog/bindings/os.lm2#L2323)

  **Форма вызова:**

  ```lm2
  os\gb\platform_destroy(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:2509](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2509)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_0d4a2f4786c8cdf0).

- [`os\platform_display`](../../docs/core_catalog/bindings/os.lm2#L2328)

  **Форма вызова:**

  ```lm2
  os\gb\platform_display(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:2508](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2508)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_5adbdc155d45539d).

- [`os\platform_get_clipboard_text`](../../docs/core_catalog/bindings/os.lm2#L2084)

  Ручка UTF-8

  **Форма вызова:**

  ```lm2
  os\gb\platform_get_clipboard_text(p := input_p; a := input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:10014](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L10014) · [gb.h:2515](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2515)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_0dcd4905f95fa95e).

- [`os\platform_has_clipboard_text`](../../docs/core_catalog/bindings/os.lm2#L2315)

  **Форма вызова:**

  ```lm2
  os\gb\platform_has_clipboard_text(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:2513](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2513)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_ecee9bcf31fe155c).

- [`os\platform_hide_window`](../../docs/core_catalog/bindings/os.lm2#L2333)

  **Форма вызова:**

  ```lm2
  os\gb\platform_hide_window(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:2522](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2522)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_05c319c8dcc5b1b0).

- [`os\platform_init_with_opengl`](../../docs/core_catalog/bindings/os.lm2#L2158)

  OpenGL-рендеринг

  **Форма вызова:**

  ```lm2
  os\gb\platform_init_with_opengl(p := input_p; window_title := input_window_title; width := input_width; height := input_height; window_flags := input_window_flags; major := input_major; minor := input_minor; core := input_core; compatible := input_compatible)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:2505](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2505) · [gb.h:2506](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2506)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_e1e5e145624e3aff).

- [`os\platform_init_with_software`](../../docs/core_catalog/bindings/os.lm2#L2177)

  Программный рендеринг

  **Форма вызова:**

  ```lm2
  os\gb\platform_init_with_software(p := input_p; window_title := input_window_title; width := input_width; height := input_height; window_flags := input_window_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:10277](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L10277) · [gb.h:2504](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2504)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_299576d7081d5a85).

- [`os\platform_make_opengl_context_current`](../../docs/core_catalog/bindings/os.lm2#L2338)

  **Форма вызова:**

  ```lm2
  os\gb\platform_make_opengl_context_current(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:2520](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2520)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_3b97dd718d6d266b).

- [`os\platform_set_clipboard_text`](../../docs/core_catalog/bindings/os.lm2#L2131)

  Ручка UTF-8

  **Форма вызова:**

  ```lm2
  os\gb\platform_set_clipboard_text(p := input_p; str := input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:9984](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L9984) · [gb.h:2514](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2514)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_7b3588b522889912).

- [`os\platform_set_controller_vibration`](../../docs/core_catalog/bindings/os.lm2#L2119)

  **Форма вызова:**

  ```lm2
  os\gb\platform_set_controller_vibration(p := input_p; index := input_index; left_motor := input_left_motor; right_motor := input_right_motor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:2512](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2512)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_833929bf47192154).

- [`os\platform_set_mouse_position`](../../docs/core_catalog/bindings/os.lm2#L2097)

  **Форма вызова:**

  ```lm2
  os\gb\platform_set_mouse_position(p := input_p; x := input_x; y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:2511](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2511)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_13336cf50bb88b40).

- [`os\platform_set_window_position`](../../docs/core_catalog/bindings/os.lm2#L2104)

  **Форма вызова:**

  ```lm2
  os\gb\platform_set_window_position(p := input_p; x := input_x; y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:2516](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2516)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_007076a433fbd023).

- [`os\platform_set_window_title`](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_29a693d83677efb4)

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [gb.h:2517](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2517)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_29a693d83677efb4).

- [`os\platform_show_cursor`](../../docs/core_catalog/bindings/os.lm2#L2071)

  **Форма вызова:**

  ```lm2
  os\gb\platform_show_cursor(p := input_p; show := input_show)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:2510](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2510)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_b67185914bb0e4df).

- [`os\platform_show_window`](../../docs/core_catalog/bindings/os.lm2#L2343)

  **Форма вызова:**

  ```lm2
  os\gb\platform_show_window(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:2521](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2521)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_fc741f192c32e0be).

- [`os\platform_toggle_borderless`](../../docs/core_catalog/bindings/os.lm2#L2348)

  **Форма вызова:**

  ```lm2
  os\gb\platform_toggle_borderless(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:2519](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2519)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_bfb2f70c631f4e8f).

- [`os\platform_toggle_fullscreen`](../../docs/core_catalog/bindings/os.lm2#L2061)

  **Форма вызова:**

  ```lm2
  os\gb\platform_toggle_fullscreen(p := input_p; fullscreen_desktop := input_fullscreen_desktop)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:2518](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2518)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_de498578b9c924c3).

- [`os\platform_update`](../../docs/core_catalog/bindings/os.lm2#L2353)

  **Форма вызова:**

  ```lm2
  os\gb\platform_update(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:2507](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2507)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_9c77a3832a86e40d).

### Побайтовые и низкоуровневые операции

Методы преобразуют значения, адреса и диапазоны памяти, используемые системными службами.

| Аргументы | Назначение и применение |
| --- | --- |
| `threadID`, `priority`, `sdlPriority`, `schedPolicy` | Linux thread ID выбирает поток; `priority`/policy задаёт native scheduler, `sdlPriority` — приоритет SDL для соответствующей функции. |
| `callback`, `userdata`, `window`, `interval`, `callbackParam`, `enabled` | Платформенные hooks получают `callback` и пользовательскими данными; iOS animation `callback` связан с `window` и интервалом кадров. `enabled` управляет iOS event pump. |
| `pvsn`, `x` | APR version записывает версию в `pvsn`; `gb_is_power_of_two` проверяет целое `x`. |

- [`os\GetSandbox`](../../docs/core_catalog/bindings/os.lm2#L6081)

  Получите изолированную среду приложения, если таковая имеется.

  **Результат:** изолированная среда приложения или SDL_SANDBOX_NONE, если приложение не работает в изолированной среде.

  **Форма вызова:**

  ```lm2
  os\sdl\GetSandbox()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_system.h:659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L659) · [SDL_system.h:667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L667)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b9bbc068ab7ab25c).

- [`os\IsChromebook`](../../docs/core_catalog/bindings/os.lm2#L6206)

  Запросите, работает ли приложение на Chromebook.

  **Результат:** true, если это Chromebook, и false в противном случае.

  **Форма вызова:**

  ```lm2
  os\sdl\IsChromebook()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_system.h:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L391) · [SDL_system.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L400)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1f058ab29f4766e2).

- [`os\IsDeXMode`](../../docs/core_catalog/bindings/os.lm2#L6213)

  Запросите, работает ли приложение на док-станции Samsung DeX.

  **Результат:** true, если это док-станция DeX, в противном случае — false.

  **Форма вызова:**

  ```lm2
  os\sdl\IsDeXMode()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_system.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L402) · [SDL_system.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L411)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_76784b9def00f934).

- [`os\IsTV`](../../docs/core_catalog/bindings/os.lm2#L6227)

  Запросите, является ли текущее устройство TV.

  **Результат:** true, если устройство является TV, в противном случае — false.

  **Форма вызова:**

  ```lm2
  os\sdl\IsTV()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_system.h:632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L632) · [SDL_system.h:643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L643)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c68521cf3f51f5a1).

- [`os\IsTablet`](../../docs/core_catalog/bindings/os.lm2#L6234)

  Запросить, является ли текущее устройство планшетом.

  **Результат:** true, если устройство является планшетом, в противном случае — false.

  **Форма вызова:**

  ```lm2
  os\sdl\IsTablet()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_system.h:619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L619) · [SDL_system.h:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L630)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dcee8ef3fee32b93).

- [`os\SetLinuxThreadPriority`](../../docs/core_catalog/bindings/os.lm2#L5720)

  Устанавливает красивое значение UNIX для thread.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова:**

  ```lm2
  os\sdl\SetLinuxThreadPriority(threadID := input_threadID; priority := input_priority)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_system.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L183) · [SDL_system.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L197)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9938693bf1dfef49).

- [`os\SetLinuxThreadPriorityAndPolicy`](../../docs/core_catalog/bindings/os.lm2#L5736)

  Устанавливает приоритет (не хороший уровень) и политику планирования для thread.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова:**

  ```lm2
  os\sdl\SetLinuxThreadPriorityAndPolicy(threadID := input_threadID; sdlPriority := input_sdlPriority; schedPolicy := input_schedPolicy)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_threadprio.c:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/core/linux/SDL_threadprio.c#L283) · [SDL_system.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L199)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1cbfd36e1d121c19).

- [`os\SetWindowsMessageHook`](../../docs/core_catalog/bindings/os.lm2#L5694)

  Установите callback для каждого сообщения Windows, запускайте его перед TranslateMessage().

  **Форма вызова:**

  ```lm2
  os\sdl\SetWindowsMessageHook(callback := input_callback; userdata := input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_system.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L80) · [SDL_system.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_83f66e1603a9542d).

- [`os\SetX11EventHook`](../../docs/core_catalog/bindings/os.lm2#L5706)

  Установите callback для каждого события X11.

  **Форма вызова:**

  ```lm2
  os\sdl\SetX11EventHook(callback := input_callback; userdata := input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_system.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L165) · [SDL_system.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L178)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_65fc7bb5ef3d0535).

- [`os\SetiOSAnimationCallback`](../../docs/core_catalog/bindings/os.lm2#L6059)

  Используйте эту function, чтобы установить callback анимации на Apple iOS.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова:**

  ```lm2
  os\sdl\SetiOSAnimationCallback(window := input_window; interval := input_interval; callback := input_callback; callbackParam := input_callbackParam)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_system.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L242) · [SDL_system.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L281)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a1cc519a8f1a1150).

- [`os\SetiOSEventPump`](../../docs/core_catalog/bindings/os.lm2#L5498)

  Используйте эту function, чтобы включить или отключить насос событий SDL на Apple iOS.

  **Форма вызова:**

  ```lm2
  os\sdl\SetiOSEventPump(enabled := input_enabled)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_system.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L283) · [SDL_system.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L296)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3fc968127ce5882a).

- [`os\version`](../../docs/core_catalog/bindings/os.lm2#L1207)

  Возвращает информацию о версии APR в числовой форме.

  **Форма вызова:**

  ```lm2
  os\apr\version(pvsn := input_pvsn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_version.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_version.h#L146) · [apr_version.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_version.h#L152)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4bfc5ebc665dab20).

- [`os\apu_version`](../../docs/core_catalog/bindings/os.lm2#L1535)

  Возвращает информацию о версии APR-util в числовой форме.

  **Форма вызова:**

  ```lm2
  os\apr_util\apu_version(pvsn := input_pvsn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apu_version.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apu_version.h#L121) · [apu_version.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apu_version.h#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_e32c57226c3109ba).

- [`os\is_power_of_two`](../../docs/core_catalog/bindings/os.lm2#L1630)

  /////////////////////////////////////////////////////////////

  **Форма вызова:**

  ```lm2
  os\gb\is_power_of_two(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:792](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L792) · [gb.h:799](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L799)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_9969bf89bc7a0aef).

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

`flags` — битовая маска SDL_INIT_*; выбранные подсистемы инициализируются или завершаются.

- [`os\InitSubSystem`](../../docs/core_catalog/bindings/os.lm2#L5469)

  function совместимости для инициализации библиотеки SDL.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова:**

  ```lm2
  os\sdl\InitSubSystem(flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_init.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L240) · [SDL_init.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L257)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_409294002a7c55de).

- [`os\QuitSubSystem`](../../docs/core_catalog/bindings/os.lm2#L5478)

  Завершите работу определенных подсистем SDL.

  **Форма вызова:**

  ```lm2
  os\sdl\QuitSubSystem(flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_init.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L259) · [SDL_init.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L274)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a6031578eaa41546).

### Цикл жизни приложения

Точки входа и уведомления связывают запуск приложения, обработку событий и завершение.

Аргументов нет: каждая функция сообщает SDL о названном в её имени событии жизненного цикла приложения.

- [`os\OnApplicationDidChangeStatusBarOrientation`](../../docs/core_catalog/bindings/os.lm2#L6382)

  Пусть приложения iOS с внешней обработкой событий сообщают onApplicationDidChangeStatusBarOrientation.

  **Форма вызова:**

  ```lm2
  os\sdl\OnApplicationDidChangeStatusBarOrientation()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_system.h:776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L776) · [SDL_system.h:791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L791)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_487aa4fa878cacea).

- [`os\OnApplicationDidEnterBackground`](../../docs/core_catalog/bindings/os.lm2#L6388)

  Пусть приложения iOS с внешней обработкой событий сообщают onApplicationDidEnterBackground.

  **Форма вызова:**

  ```lm2
  os\sdl\OnApplicationDidEnterBackground()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_system.h:723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L723) · [SDL_system.h:738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L738)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b05faf77ff165a92).

- [`os\OnApplicationDidEnterForeground`](../../docs/core_catalog/bindings/os.lm2#L6394)

  Пусть приложения iOS с внешней обработкой событий сообщают onApplicationDidBecomeActive.

  **Форма вызова:**

  ```lm2
  os\sdl\OnApplicationDidEnterForeground()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_system.h:757](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L757) · [SDL_system.h:772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L772)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_57ce2af1b08dd481).

- [`os\OnApplicationDidReceiveMemoryWarning`](../../docs/core_catalog/bindings/os.lm2#L6400)

  Пусть приложения iOS с внешней обработкой событий сообщают onApplicationDidReceiveMemoryWarning.

  **Форма вызова:**

  ```lm2
  os\sdl\OnApplicationDidReceiveMemoryWarning()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_system.h:689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L689) · [SDL_system.h:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L704)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7d4df74aee44a6ae).

- [`os\OnApplicationWillEnterBackground`](../../docs/core_catalog/bindings/os.lm2#L6406)

  Пусть приложения iOS с внешней обработкой событий сообщают onApplicationWillResignActive.

  **Форма вызова:**

  ```lm2
  os\sdl\OnApplicationWillEnterBackground()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_system.h:706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L706) · [SDL_system.h:721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L721)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ff0e31513d1acad6).

- [`os\OnApplicationWillEnterForeground`](../../docs/core_catalog/bindings/os.lm2#L6412)

  Пусть приложения iOS с внешней обработкой событий сообщают onApplicationWillEnterForeground.

  **Форма вызова:**

  ```lm2
  os\sdl\OnApplicationWillEnterForeground()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_system.h:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L740) · [SDL_system.h:755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L755)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3c2415525a8f0f03).

- [`os\OnApplicationWillTerminate`](../../docs/core_catalog/bindings/os.lm2#L6418)

  Пусть приложения iOS с внешней обработкой событий сообщают onApplicationWillTerminate.

  **Форма вызова:**

  ```lm2
  os\sdl\OnApplicationWillTerminate()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_video.c:6210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/video/SDL_video.c#L6210) · [SDL_system.h:672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L672)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a167feae4a3dd4e2).

### Символы, строки и преобразования

Вспомогательные функции сравнивают и преобразуют текстовые значения.

Аргументов нет: результат — строка версии APR или APR-util.

- [`os\version_string`](../../docs/core_catalog/bindings/os.lm2#L1103)

  Верните информацию о версии APR в виде string.

  **Форма вызова:**

  ```lm2
  os\apr\version_string()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [apr_version.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_version.h#L154) · [apr_version.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_version.h#L155)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_593dc0c95709b738).

- [`os\apu_version_string`](../../docs/core_catalog/bindings/os.lm2#L1511)

  Верните информацию о версии APU в виде string.

  **Форма вызова:**

  ```lm2
  os\apr_util\apu_version_string()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [apu_version.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apu_version.h#L129) · [apu_version.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apu_version.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_ba740464e3b6fd1d).

<a id="purpose-timing"></a>
## Время, задержки и планирование

Эти функции работают со временем и ожиданием; единицы и вид часов задаются контрактом конкретного метода.

| Аргументы | Назначение и применение |
| --- | --- |
| `name`, `value`, `priority` | SDL hint получает имя, значение и приоритет замены. |
| `ostime`, `aprtime`, `cont` | APR native-time get/put преобразует системное время и время APR; `cont` владеет созданным представлением. |
| `ms` | `gb_sleep_ms` задаёт задержку в миллисекундах; yield и utc_time_now вызываются без аргументов. |

- [`os\SetHintWithPriority`](../../docs/core_catalog/bindings/os.lm2#L5875)

  Установите подсказку с определенным приоритетом.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова:**

  ```lm2
  os\sdl\SetHintWithPriority(name := input_name; value := input_value; priority := input_priority)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_hints.h:4862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hints.h#L4862) · [SDL_hints.h:4883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hints.h#L4883)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c56436fd822f9f31).

- [`os\os_exp_time_get`](../../docs/core_catalog/bindings/os.lm2#L856)

  Получите развернутое время в собственном format платформы.

  **Форма вызова:**

  ```lm2
  os\apr\os_exp_time_get(ostime := input_ostime; aprtime := input_aprtime)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_portable.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L271) · [apr_portable.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L276)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2e1c40dc84105770).

- [`os\os_exp_time_put`](../../docs/core_catalog/bindings/os.lm2#L667)

  Поместите время в разобранном виде в format APR.

  **Форма вызова:**

  ```lm2
  os\apr\os_exp_time_put(aprtime := input_aprtime; ostime := input_ostime; cont := input_cont)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_portable.h:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L469) · [apr_portable.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L475)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2646947f72102820).

- [`os\os_imp_time_get`](../../docs/core_catalog/bindings/os.lm2#L869)

  Получите сжатое время в собственном format платформы.

  **Форма вызова:**

  ```lm2
  os\apr\os_imp_time_get(ostime := input_ostime; aprtime := input_aprtime)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_portable.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L279) · [apr_portable.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L284)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_a016da5902164ea8).

- [`os\os_imp_time_put`](../../docs/core_catalog/bindings/os.lm2#L682)

  Поместите сжатое время в format APR.

  **Форма вызова:**

  ```lm2
  os\apr\os_imp_time_put(aprtime := input_aprtime; ostime := input_ostime; cont := input_cont)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_portable.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L459) · [apr_portable.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L465)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_1069d2a0e99e7c16).

- [`os\sleep_ms`](../../docs/core_catalog/bindings/os.lm2#L1717)

  **Форма вызова:**

  ```lm2
  os\gb\sleep_ms(ms := input_ms)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:2121](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2121)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_8e3e40488a5ab0b2).

- [`os\utc_time_now`](../../docs/core_catalog/bindings/os.lm2#L2251)

  **Форма вызова:**

  ```lm2
  os\gb\utc_time_now()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [gb.h:2120](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2120)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_21eb697661654123).

- [`os\yield`](../../docs/core_catalog/bindings/os.lm2#L2273)

  **Форма вызова:**

  ```lm2
  os\gb\yield()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [gb.h:2149](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2149)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_477df23ada38cdb7).

- [`os\yield_thread`](../../docs/core_catalog/bindings/os.lm2#L2279)

  Заборы

  **Форма вызова:**

  ```lm2
  os\gb\yield_thread()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [gb.h:913](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L913) · [gb.h:914](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L914)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_b8d5d5bcb3d52dc2).

<a id="purpose-hooks"></a>
## Сигналы, события и callback

Обработчик связывают с событием или изменением параметра и снимают регистрацию, когда его данные больше не доступны.

| Аргументы | Назначение и применение |
| --- | --- |
| `name`, `value`, `default_value`, `callback`, `userdata` | SDL hint выбирается по имени; `callback` получает изменения с пользовательскими данными, `default_value` используется при boolean lookup. |
| `fmt`, `varargs`, `ap`, `statcode`, `buf`, `bufsize` | SetError форматирует текст ошибки; `apr_strerror` преобразует `statcode` в строку с заданной ёмкость в байтах. |
| `szName`, `szHookName`, `pfn`, `nOrder`, `aszPre`, `aszSucc`, `aHooks` | APR hooks регистрируются по имени с функцией, порядком и зависимостями before/after; `aHooks` задаёт сортируемый набор. |

- [`os\AddHintCallback`](../../docs/core_catalog/bindings/os.lm2#L5780)

  Добавьте function для просмотра конкретной подсказки.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова:**

  ```lm2
  os\sdl\AddHintCallback(name := input_name; callback := input_callback; userdata := input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_hints.h:4996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hints.h#L4996) · [SDL_hints.h:5015](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hints.h#L5015)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_22cae20e06e2905e).

- [`os\GetHint`](../../docs/core_catalog/bindings/os.lm2#L5557)

  Получите значение подсказки.

  **Результат:** строковое значение подсказки или NULL, если подсказка не установлена.

  **Форма вызова:**

  ```lm2
  os\sdl\GetHint(name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_hints.h:4942](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hints.h#L4942) · [SDL_hints.h:4955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hints.h#L4955)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_94be8a349b936058).

- [`os\GetHintBoolean`](../../docs/core_catalog/bindings/os.lm2#L5842)

  Получите boolean значение переменной подсказки.

  **Результат:** boolean значение подсказки или предоставленное значение по умолчанию, если подсказка не существует.

  **Форма вызова:**

  ```lm2
  os\sdl\GetHintBoolean(name := input_name; default_value := input_default_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_hints.h:4957](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hints.h#L4957) · [SDL_hints.h:4972](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hints.h#L4972)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a023738841552e12).

- [`os\RemoveHintCallback`](../../docs/core_catalog/bindings/os.lm2#L5793)

  Удалить function, наблюдающую за конкретной подсказкой.

  **Форма вызова:**

  ```lm2
  os\sdl\RemoveHintCallback(name := input_name; callback := input_callback; userdata := input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_hints.h:5017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hints.h#L5017) · [SDL_hints.h:5031](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hints.h#L5031)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_10db4ea264fc1277).

- [`os\ResetHint`](../../docs/core_catalog/bindings/os.lm2#L5538)

  Сбросьте подсказку к значению по умолчанию.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова:**

  ```lm2
  os\sdl\ResetHint(name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_hints.h:4907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hints.h#L4907) · [SDL_hints.h:4925](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hints.h#L4925)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_32657fa205e68ea7).

- [`os\ResetHints`](../../docs/core_catalog/bindings/os.lm2#L6430)

  Сбросьте все подсказки к значениям по умолчанию.

  **Форма вызова:**

  ```lm2
  os\sdl\ResetHints()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_hints.h:4927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hints.h#L4927) · [SDL_hints.h:4940](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hints.h#L4940)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6d02cc445f8f2bc4).

- [`os\SetError`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4eb1dada236a9155)

  Установите сообщение об ошибке SDL для текущего thread.

  **Результат:** ложь.

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [SDL_error.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_error.h#L62) · [SDL_error.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_error.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4eb1dada236a9155).

- [`os\SetErrorV`](../../docs/core_catalog/bindings/os.lm2#L5764)

  Установите сообщение об ошибке SDL для текущего thread.

  **Результат:** ложь.

  **Форма вызова:**

  ```lm2
  os\sdl\SetErrorV(fmt := input_fmt; ap := input_ap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_error.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_error.h#L91) · [SDL_error.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_error.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1b7b6140197a0c24).

- [`os\SetHint`](../../docs/core_catalog/bindings/os.lm2#L5601)

  Установите подсказку с обычным приоритетом.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова:**

  ```lm2
  os\sdl\SetHint(name := input_name; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_hints.h:4885](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hints.h#L4885) · [SDL_hints.h:4905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hints.h#L4905)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_61d44efcce78c66a).

- [`os\hook_debug_show`](../../docs/core_catalog/bindings/os.lm2#L1452)

  Выведите всю информацию о текущем хуке. Это используется в целях отладки.

  **Форма вызова:**

  ```lm2
  os\apr_util\hook_debug_show(szName := input_szName; aszPre := input_aszPre; aszSucc := input_aszSucc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_hooks.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_hooks.h#L337) · [apr_hooks.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_hooks.h#L344)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_f2798b17fcef3bf4).

- [`os\hook_deregister_all`](../../docs/core_catalog/bindings/os.lm2#L1519)

  Удалить все зарегистрированные на данный момент function.

  **Форма вызова:**

  ```lm2
  os\apr_util\hook_deregister_all()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [apr_hooks.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_hooks.h#L348) · [apr_hooks.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_hooks.h#L351)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_bad3f18a02484903).

- [`os\hook_sort_all`](../../docs/core_catalog/bindings/os.lm2#L1525)

  Сортировка всех зарегистрированных function для данного хука.

  **Форма вызова:**

  ```lm2
  os\apr_util\hook_sort_all()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [apr_hooks.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_hooks.h#L332) · [apr_hooks.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_hooks.h#L335)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_3f57e94f41348b69).

- [`os\hook_sort_register`](../../docs/core_catalog/bindings/os.lm2#L1475)

  Зарегистрируйте function-перехватчик для сортировки.

  **Форма вызова:**

  ```lm2
  os\apr_util\hook_sort_register(szHookName := input_szHookName; aHooks := input_aHooks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_hooks.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_hooks.h#L325) · [apr_hooks.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_hooks.h#L330)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_140d5b89a8157590).

- [`os\optional_hook_add`](../../docs/core_catalog/bindings/os.lm2#L1438)

  function для реализации макроса APR_OPTIONAL_HOOK

  **Форма вызова:**

  ```lm2
  os\apr_util\optional_hook_add(szName := input_szName; pfn := input_pfn; aszPre := input_aszPre; aszSucc := input_aszSucc; nOrder := input_nOrder)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_optional_hooks.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_optional_hooks.h#L35) · [apr_optional_hooks.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_optional_hooks.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_9e37ab8e8043b221).

- [`os\optional_hook_get`](../../docs/core_catalog/bindings/os.lm2#L1386)

  **Результат:** structure хука для данного хука

  **Форма вызова:**

  ```lm2
  os\apr_util\optional_hook_get(szName := input_szName)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_optional_hooks.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_optional_hooks.h#L69) · [apr_optional_hooks.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_optional_hooks.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_46f0e26ed0b5aefd).

- [`os\strerror`](../../docs/core_catalog/bindings/os.lm2#L122)

  Возвращает удобочитаемую string, описывающую указанную ошибку.

  **Форма вызова:**

  ```lm2
  os\apr\strerror(statcode := input_statcode; buf := input_buf; bufsize := input_bufsize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_errno.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_errno.h#L46) · [apr_errno.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_errno.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_fcd46e3fceb303d0).

<a id="purpose-initialization"></a>
## Инициализация и завершение

Подготовка создаёт общие ресурсы приложения; завершение освобождает их после остановки использующих их операций.

### Окружение и свойства приложения

Именованные параметры хранят значения окружения, настройки и свойства приложения.

`appname`, `appversion`, `appidentifier` задают основные metadata приложения. Для отдельного свойства `name` выбирает ключ, `value` задаёт значение; операция чтения возвращает сохранённую строку.

- [`os\GetAppMetadataProperty`](../../docs/core_catalog/bindings/os.lm2#L5550)

  Получите метаданные о вашем приложении.

  **Результат:** текущее значение свойства метаданных или значение по умолчанию, если оно не установлено, NULL для свойств без значения по умолчанию.

  **Форма вызова:**

  ```lm2
  os\sdl\GetAppMetadataProperty(name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_init.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L479) · [SDL_init.h:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L500)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7dd0ba0b89583c9f).

- [`os\SetAppMetadata`](../../docs/core_catalog/bindings/os.lm2#L5527)

  Укажите основные метаданные о вашем приложении.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова:**

  ```lm2
  os\sdl\SetAppMetadata(appname := input_appname; appversion := input_appversion; appidentifier := input_appidentifier)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL.c:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/SDL.c#L121) · [SDL_init.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L369)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_00cb291fde5be83f).

- [`os\SetAppMetadataProperty`](../../docs/core_catalog/bindings/os.lm2#L5593)

  **Форма вызова:**

  ```lm2
  os\sdl\SetAppMetadataProperty(name := input_name; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_init.h:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L469)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_186b0da8a461c7ac).

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

| Аргументы | Назначение и применение |
| --- | --- |
| `flags`, `argc`, `argv`, `env` | SDL `flags` выбирает подсистемы; APR app init получает `argv`/environment и обновляет параметры согласно платформенному startup. |
| `a`, `core`, `thread` | GB affinity `a` хранит топологию CPU; `core`/`thread` выбирает доступный аппаратный поток для привязки. |

- [`os\Init`](../../docs/core_catalog/bindings/os.lm2#L5462)

  Инициализировать библиотеку SDL.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова:**

  ```lm2
  os\sdl\Init(flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_init.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L181) · [SDL_init.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L238)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2aa61475695e0c60).

- [`os\Quit`](../../docs/core_catalog/bindings/os.lm2#L6424)

  Завершить работу всех инициализированных подсистем и освободить их ресурсы.

  **Форма вызова:**

  ```lm2
  os\sdl\Quit()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_init.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L292) · [SDL_init.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L310)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_67dc2ab451e17925).

- [`os\WasInit`](../../docs/core_catalog/bindings/os.lm2#L5451)

  Получите mask указанных подсистем, которые в данный момент инициализированы.

  **Результат:** mask всех инициализированных подсистем, если `flags` равна 0, в противном случае возвращается статус инициализации указанных подсистем.

  **Форма вызова:**

  ```lm2
  os\sdl\WasInit(flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_init.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L276) · [SDL_init.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L290)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2714e745a6ad9e07).

- [`os\app_initialize`](../../docs/core_catalog/bindings/os.lm2#L732)

  Настройте приложение с нормализованными argc, argv (и, возможно, env), чтобы справиться со странностями, специфичными для платформы, такими как службы Win32, кодовые страницы и сигналы. Это должна быть первая function, вызываемая для любой программы APR. См. apr_initialize(), если это потребитель библиотеки апреля. В противном случае этот вызов идентичен apr_initialize() и должен быть закрыт вызовом apr_terminate() в конце выполнения программы.

  **Форма вызова:**

  ```lm2
  os\apr\app_initialize(argc := input_argc; argv := input_argv; env := input_env)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_general.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L186) · [apr_general.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L198)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_fce9271aefbeb732).

- [`os\initialize`](../../docs/core_catalog/bindings/os.lm2#L1094)

  Настройте любые внутренние structure данных APR. Это должна быть первая function, вызываемая для любой библиотеки APR. Безопасно вызывать apr_initialize несколько раз, пока apr_terminate() вызывается одинаковое количество раз. См. apr_app_initialize(), если это приложение, а не потребитель библиотеки апреля.

  **Форма вызова:**

  ```lm2
  os\apr\initialize()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [apr_general.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L177) · [apr_general.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L184)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ec6699cedc87f849).

- [`os\terminate`](../../docs/core_catalog/bindings/os.lm2#L1114)

  Уничтожьте все внутренние structure данных APR, которые не были удалены автоматически. apr_terminate необходимо вызывать один раз для каждого вызова apr_initialize() или apr_app_initialize(). Программа APR должна вызвать эту function при завершении работы после прекращения использования служб APR. Разработчики APR предлагают использовать atexit(apr_terminate) для обеспечения этого вызова. При использовании APR из языка, отличного от C, который имеет проблемы с calling convention, вместо этого используйте apr_terminate2().

  **Форма вызова:**

  ```lm2
  os\apr\terminate()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [apr_general.h:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L202) · [apr_general.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L213)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_e088ee009e819d70).

- [`os\terminate2`](../../docs/core_catalog/bindings/os.lm2#L1123)

  Уничтожьте все внутренние structure данных APR, которые не были удалены автоматически, аналогично apr_terminate(). Программа APR должна вызвать function apr_terminate() или apr_terminate2 после завершения использования сервисов APR. Разработчики APR предлагают использовать `atexit`(apr_terminate) , чтобы убедиться в этом. apr_terminate2 существует для того, чтобы разрешить приложениям на языке, отличном от C, удалять apr, а apr_terminate() рекомендуется для приложений на языке C.

  **Форма вызова:**

  ```lm2
  os\apr\terminate2()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [apr_general.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L215) · [apr_general.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L224)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_0e010497c34f7c33).

- [`os\affinity_init`](../../docs/core_catalog/bindings/os.lm2#L2295)

  важный TODO(счет): Этот gbAffinity для Linux нуждается в значительном улучшении! примечание (zangent): мне нужно прочитать /proc/cpuinfo, чтобы узнать количество thread на ядро.

  **Форма вызова:**

  ```lm2
  os\gb\affinity_init(a := input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:5081](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L5081) · [gb.h:1049](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1049)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_1322e1ba75833e44).

- [`os\affinity_set`](../../docs/core_catalog/bindings/os.lm2#L2039)

  **Форма вызова:**

  ```lm2
  os\gb\affinity_set(a := input_a; core := input_core; thread := input_thread)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1051](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1051)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_d5eef3bb6c109d34).

- [`os\affinity_thread_count_for_core`](../../docs/core_catalog/bindings/os.lm2#L2025)

  **Форма вызова:**

  ```lm2
  os\gb\affinity_thread_count_for_core(a := input_a; core := input_core)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1052](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1052)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_3fc1e303bcbf1768).

### Каталоги LDAP

Контекст и параметры LDAP подготавливают соединение и разбор адреса службы каталогов.

| Аргументы | Назначение и применение |
| --- | --- |
| `pool`, `ldap` | APR `pool` и соединение `ldap`. `init` записывает новое соединение через `ldap`; get/set-`option` читают существующий дескриптор. |
| `hostname`, `portno`, `secure` | Сервер, номер порта и режим защиты `APR_LDAP_*`. |
| `option`, `invalue`, `outvalue` | Номер настройки; set читает `invalue`, get записывает `outvalue`. Тип значения определяется настройкой. |
| `cert_auth_file`, `cert_file_type` | Файл доверенного CA и тип/формат сертификата для настройки TLS. |
| `result_err` | Выходное описание результата или ошибки, выделяемое из `pool`. |

- [`os\ldap_get_option`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_4aaa1548f62a4f22)

  APR LDAP получить function опции

  **Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  Источник: [apr_ldap_option.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_option.h#L205) · [apr_ldap_option.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_option.h#L217)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_4aaa1548f62a4f22).

- [`os\ldap_info`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_4b413b6d75915493)

  APR LDAP информационная function

  **Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  Источник: [apr_ldap_init.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_init.h#L146) · [apr_ldap_init.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_init.h#L154)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_4b413b6d75915493).

- [`os\ldap_init`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_48c47bb17372a2ab)

  APR LDAP инициализация function

  **Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  Источник: [apr_ldap_init.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_init.h#L105) · [apr_ldap_init.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_init.h#L139)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_48c47bb17372a2ab).

- [`os\ldap_rebind_init`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_4d00e96a31030c5e)

  APR LDAP Инициализировать повторную lock

  **Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  Источник: [apr_ldap_rebind.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_rebind.h#L45) · [apr_ldap_rebind.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_rebind.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_4d00e96a31030c5e).

- [`os\ldap_set_option`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_2d6016c025484b8a)

  APR LDAP установить function опции

  **Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  Источник: [apr_ldap_option.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_option.h#L223) · [apr_ldap_option.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_option.h#L239)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_2d6016c025484b8a).

- [`os\ldap_ssl_deinit`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_91fcfa5753909a00)

  APR LDAP SSL function деинициализации

  **Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  Источник: [apr_ldap_init.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_init.h#L94) · [apr_ldap_init.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_init.h#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_91fcfa5753909a00).

- [`os\ldap_ssl_init`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_7a3cacdf1c29c9b0)

  APR LDAP SSL Инициализация function

  **Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  Источник: [apr_ldap_init.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_init.h#L66) · [apr_ldap_init.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_init.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_7a3cacdf1c29c9b0).

### Упорядоченное хранение и поиск

Skip list хранит элементы в заданном порядке сравнения и поддерживает поиск, вставку и удаление.

| Аргументы | Назначение и применение |
| --- | --- |
| `sl`, `p`, `to` | `sl` — skiplist; init создаёт её в pool `p`, preheight задаётся целым `to`. |
| `XXX1`, `XXX2`, `myfree` | `XXX1`/`XXX2` — comparator-функции APR для порядка элементов и поиска; `myfree` вызывается для освобождаемого элемента. |

- [`os\skiplist_destroy`](../../docs/core_catalog/bindings/os.lm2#L393)

  Удалите каждый элемент из списка пропуска.

  **Форма вызова:**

  ```lm2
  os\apr\skiplist_destroy(sl := input_sl; myfree := input_myfree)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_skiplist.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L312) · [apr_skiplist.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L317)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_a05e3436021b76ad).

- [`os\skiplist_init`](../../docs/core_catalog/bindings/os.lm2#L949)

  Выделение нового списка пропуска. В отличие от большинства function APR, пул не является обязательным. Если пул не указан, вместо него будут использоваться function heap стандартной библиотеки C.

  **Форма вызова:**

  ```lm2
  os\apr\skiplist_init(sl := input_sl; p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_skiplist.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L90) · [apr_skiplist.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_21ca28a32df250ae).

- [`os\skiplist_set_compare`](../../docs/core_catalog/bindings/os.lm2#L368)

  Установите function сравнения, которые будут использоваться для поиска в списке пропуска. Если заменяются существующие function сравнения, index будет заменен во время этого вызова. Это потенциально дорогостоящая операция.

  **Форма вызова:**

  ```lm2
  os\apr\skiplist_set_compare(sl := input_sl; XXX1 := input_XXX1; XXX2 := input_XXX2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_skiplist.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L99) · [apr_skiplist.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d4d62e9ce62635d9).

- [`os\skiplist_set_preheight`](../../docs/core_catalog/bindings/os.lm2#L414)

  Установите предопределенную максимальную высоту для списка пропуска. Когда используется предварительная высота, высота каждого вставленного элемента вычисляется случайным образом до этой предварительной высоты вместо высоты текущего списка пропуска плюс высоты, используемой реализацией по умолчанию. Использование предварительной высоты, вероятно, может обеспечить большую справедливость с долгоживущими элементами (поскольку при адаптивной высоте предыдущие элементы могли быть созданы с низкой высотой, следовательно, самый длинный путь для достижения их, пока список пропуска растет). С другой стороны, поведение по умолчанию (предварительная высота <= 0) с увеличением и уменьшением максимальной высоты более адаптивно/подходит для значений с коротким сроком службы.

  **Форма вызова:**

  ```lm2
  os\apr\skiplist_set_preheight(sl := input_sl; to := input_to)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_skiplist.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L352) · [apr_skiplist.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L366)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_b22f932a198d4d51).

### Символы, строки и преобразования

Вспомогательные функции сравнивают и преобразуют текстовые значения.

`a` — gbAffinity, ресурсы которого освобождает `gb_affinity_destroy`.

- [`os\affinity_destroy`](../../docs/core_catalog/bindings/os.lm2#L2288)

  **Форма вызова:**

  ```lm2
  os\gb\affinity_destroy(a := input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1050](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1050)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_2f9649307cb2c4d9).

### Побайтовые и низкоуровневые операции

Методы преобразуют значения, адреса и диапазоны памяти, используемые системными службами.

`mask` — 64-битное целое; результат — количество единичных битов.

- [`os\count_set_bits`](../../docs/core_catalog/bindings/os.lm2#L1736)

  **Форма вызова:**

  ```lm2
  os\gb\count_set_bits(mask := input_mask)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:2157](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2157)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_4d253ce1e719ffe9).

### Выделение и изменение размера

Выделение задаёт размер блока; изменение размера учитывает допустимый способ сохранения его содержимого.

`s` — gbScratchMemory; `start` и `size` задают внешнюю область памяти и её длину в байтах для scratch allocator.

- [`os\scratch_memory_init`](../../docs/core_catalog/bindings/os.lm2#L2202)

  **Форма вызова:**

  ```lm2
  os\gb\scratch_memory_init(s := input_s; start := input_start; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1283](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1283)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_383a53f98977704b).

### Платформа и возможности процессора

Запросы возвращают свойства текущей платформы, устройств и доступных наборов инструкций.

`modes` — выходной массив gbVideoMode, `max_mode_count` — его ёмкость в элементах. `get_fullscreen_modes` возвращает число записанных режимов; get_desktop вызывается без аргументов и возвращает текущий режим.

- [`os\video_mode_get_desktop`](../../docs/core_catalog/bindings/os.lm2#L2237)

  **Форма вызова:**

  ```lm2
  os\gb\video_mode_get_desktop()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [gb.h:2497](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2497)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_8279e7a9a52a15c4).

- [`os\video_mode_get_fullscreen_modes`](../../docs/core_catalog/bindings/os.lm2#L2214)

  **Форма вызова:**

  ```lm2
  os\gb\video_mode_get_fullscreen_modes(modes := input_modes; max_mode_count := input_max_mode_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:2498](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2498)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_977c0a6eaee9a684).

<a id="purpose-support"></a>
## Системные вспомогательные операции

Дополнительные семейства обслуживают журнал, окружение и преобразования значений.

### Журнал и сообщения об ошибках

Категория и приоритет определяют запись журнала; сообщение об ошибке описывает последний отказ операции.

| Аргументы | Назначение и применение |
| --- | --- |
| `category`, `priority`, `fmt`, `varargs`, `ap` | Log получает категорию, уровень и строку формата с аргументами; SetLogPriority задаёт фильтр сообщений категории. |
| `prefix`, `callback`, `userdata` | `prefix` задаёт строку уровня; `callback`/`userdata` устанавливает либо получает функцию вывода журнала. |

- [`os\Log`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_03319629d92a113e)

  Зарегистрируйте сообщение с помощью SDL_LOG_CATEGORY_APPLICATION и SDL_LOG_PRIORITY_INFO.

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [SDL_log.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L227) · [SDL_log.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L248)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_03319629d92a113e).

- [`os\LogCritical`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dbe0efbfd7bde1a3)

  Зарегистрируйте сообщение с помощью SDL_LOG_PRIORITY_CRITICAL.

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [SDL_log.h:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L393) · [SDL_log.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L415)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dbe0efbfd7bde1a3).

- [`os\LogDebug`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a7c83708eee6fea1)

  Зарегистрируйте сообщение с помощью SDL_LOG_PRIORITY_DEBUG.

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [SDL_log.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L297) · [SDL_log.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L319)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a7c83708eee6fea1).

- [`os\LogInfo`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b17672d9fdc60ce9)

  Зарегистрируйте сообщение с помощью SDL_LOG_PRIORITY_INFO.

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [SDL_log.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L321) · [SDL_log.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L343)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b17672d9fdc60ce9).

- [`os\LogMessage`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2a2aaec18f6532e8)

  Зарегистрируйте сообщение с указанной категорией и приоритетом.

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [SDL_log.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L417) · [SDL_log.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L440)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2a2aaec18f6532e8).

- [`os\LogMessageV`](../../docs/core_catalog/bindings/os.lm2#L5923)

  Зарегистрируйте сообщение с указанной категорией и приоритетом.

  **Форма вызова:**

  ```lm2
  os\sdl\LogMessageV(category := input_category; priority := input_priority; fmt := input_fmt; ap := input_ap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_log.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L444) · [SDL_log.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L466)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_07e152253befec32).

- [`os\LogTrace`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_acd777fbb0962b24)

  Зарегистрируйте сообщение с помощью SDL_LOG_PRIORITY_TRACE.

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [SDL_log.h:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L250) · [SDL_log.h:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L272)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_acd777fbb0962b24).

- [`os\LogVerbose`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_93c5a19e10c5e37e)

  Зарегистрируйте сообщение с помощью SDL_LOG_PRIORITY_VERBOSE.

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [SDL_log.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L274) · [SDL_log.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L295)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_93c5a19e10c5e37e).

- [`os\LogWarn`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_79b174b0ec5c4b5b)

  Зарегистрируйте сообщение с помощью SDL_LOG_PRIORITY_WARN.

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [SDL_log.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L345) · [SDL_log.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L367)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_79b174b0ec5c4b5b).

- [`os\GetNumLogicalCPUCores`](../../docs/core_catalog/bindings/os.lm2#L6307)

  Получите количество доступных логических ядер CPU.

  **Результат:** общее количество логических ядер CPU. В процессорах, в которых используются такие технологии, как гиперпоточность, количество логических ядер может превышать количество физических ядер.

  **Форма вызова:**

  ```lm2
  os\sdl\GetNumLogicalCPUCores()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_cpuinfo.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L62) · [SDL_cpuinfo.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9d9cdddf02e8d36c).

- [`os\GetLogPriority`](../../docs/core_catalog/bindings/os.lm2#L5624)

  Получите приоритет определенной категории журнала.

  **Результат:** SDL_LogPriority для запрошенной категории.

  **Форма вызова:**

  ```lm2
  os\sdl\GetLogPriority(category := input_category)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_log.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L174) · [SDL_log.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L186)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8ab35f1945c1cf10).

- [`os\SetLogPriority`](../../docs/core_catalog/bindings/os.lm2#L5907)

  Установите приоритет определенной категории журнала.

  **Форма вызова:**

  ```lm2
  os\sdl\SetLogPriority(category := input_category; priority := input_priority)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_log.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L158) · [SDL_log.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L172)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5c9a339abddbdc0d).

- [`os\SetLogPriorityPrefix`](../../docs/core_catalog/bindings/os.lm2#L5666)

  Установите текст, добавляемый в начало, для регистрации сообщений с заданным приоритетом.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова:**

  ```lm2
  os\sdl\SetLogPriorityPrefix(priority := input_priority; prefix := input_prefix)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_log.h:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L202) · [SDL_log.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L225)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ae4227a432913277).

- [`os\ClearError`](../../docs/core_catalog/bindings/os.lm2#L6101)

  Удалите все предыдущие сообщения об ошибках для этого thread.

  **Результат:** правда.

  **Форма вызова:**

  ```lm2
  os\sdl\ClearError()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_error.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_error.h#L160) · [SDL_error.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_error.h#L172)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ee181ac0f24ca426).

- [`os\GetError`](../../docs/core_catalog/bindings/os.lm2#L6275)

  Получить сообщение о последней ошибке, произошедшей в текущем thread.

  **Результат:** сообщение с информацией о конкретной произошедшей ошибке или пустая string, если сообщение об ошибке не было установлено с момента последнего вызова SDL_ClearError().

  **Форма вызова:**

  ```lm2
  os\sdl\GetError()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_error.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_error.h#L123) · [SDL_error.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_error.h#L158)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_58a362bedd3f6501).

- [`os\LogError`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e03aba7bf5e45f79)

  Зарегистрируйте сообщение с помощью SDL_LOG_PRIORITY_ERROR.

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [SDL_log.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L369) · [SDL_log.h:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L391)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e03aba7bf5e45f79).

- [`os\OutOfMemory`](../../docs/core_catalog/bindings/os.lm2#L6241)

  Установите ошибку, указывающую, что memory allocation не удалось.

  **Результат:** ложь.

  **Форма вызова:**

  ```lm2
  os\sdl\OutOfMemory()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_error.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_error.h#L110) · [SDL_error.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_error.h#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0751845f66631d7a).

- [`os\GetDefaultLogOutputFunction`](../../docs/core_catalog/bindings/os.lm2#L6070)

  Получите function вывода журнала по умолчанию.

  **Результат:** callback вывода журнала по умолчанию. Его следует вызывать с NULL в качестве argument пользовательских данных.

  **Форма вызова:**

  ```lm2
  os\sdl\GetDefaultLogOutputFunction()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_log.h:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L487) · [SDL_log.h:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L500)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_98b82d2ba78262eb).

- [`os\GetLogOutputFunction`](../../docs/core_catalog/bindings/os.lm2#L6027)

  Получите текущую function вывода журнала.

  **Форма вызова:**

  ```lm2
  os\sdl\GetLogOutputFunction(callback := input_callback; userdata := input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_log.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L502) · [SDL_log.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L517)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c49dc98dcd21b67e).

- [`os\ResetLogPriorities`](../../docs/core_catalog/bindings/os.lm2#L6436)

  Сбросьте все приоритеты по умолчанию.

  **Форма вызова:**

  ```lm2
  os\sdl\ResetLogPriorities()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_log.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L188) · [SDL_log.h:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L200)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9d24cc31ddcd3450).

- [`os\SetLogOutputFunction`](../../docs/core_catalog/bindings/os.lm2#L5652)

  Замените function вывода журнала по умолчанию на свою собственную.

  **Форма вызова:**

  ```lm2
  os\sdl\SetLogOutputFunction(callback := input_callback; userdata := input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_log.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L519) · [SDL_log.h:532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L532)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4b05f6f68c14bc14).

- [`os\SetLogPriorities`](../../docs/core_catalog/bindings/os.lm2#L5488)

  Установите приоритет всех категорий журналов.

  **Форма вызова:**

  ```lm2
  os\sdl\SetLogPriorities(priority := input_priority)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_log.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L144) · [SDL_log.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L156)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1e94b0f8a8ae2ac9).

### Побайтовые и низкоуровневые операции

Методы преобразуют значения, адреса и диапазоны памяти, используемые системными службами.

| Аргументы | Назначение и применение |
| --- | --- |
| `szName`, `pfn`, `dll`, `filepath` | Имя выбирает зарегистрированную динамическую функцию; `dll` load/unload получает путь или handle. |
| `ptr`, `alignment`, `bytes`, `begin`, `end`, `lead_size`, `size` | Адресная арифметика и выравнивание используют смещения в байтах; операции с памятью/`vm` получают адрес и длину участка. |
| `base`, `count`, `key`, `compare_proc` | Binary search/reverse/shuffle получает массив, число элементов и размер элемента; search дополнительно получает ключ и comparator. |
| `a`, `old_size`, `new_size`, `buf`, `length`, `s`, `c`, `n` | Resize использует allocator `a` и старый/новый размер в байтах; random заполняет `buf`, `memchr` ищет байт `c` в `n` байтах `s`. |
| `i`, `is_down`, `prefix`, `condition`, `file`, `line`, `msg`, `varargs` | Endian swap получает целое `i`; key_state_update — новый признак нажатия. Assert handler получает условие, место и сообщение. |
| `vm` | Описание области виртуальной памяти gb для очистки или сокращения. `lead_size` и `size` задают отступ сохраняемой области и её размер в байтах. |

- [`os\dynamic_fn_register`](../../docs/core_catalog/bindings/os.lm2#L1463)

  **Форма вызова:**

  ```lm2
  os\apr_util\dynamic_fn_register(szName := input_szName; pfn := input_pfn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_optional.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_optional.h#L60) · [apr_optional.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_optional.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_f8d951be2bf15aaa).

- [`os\dynamic_fn_retrieve`](../../docs/core_catalog/bindings/os.lm2#L1396)

  Частная function! не используйте!

  **Форма вызова:**

  ```lm2
  os\apr_util\dynamic_fn_retrieve(szName := input_szName)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_optional.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_optional.h#L75) · [apr_optional.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_optional.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_574657af30eabda2).

- [`os\generate_random_bytes`](../../docs/core_catalog/bindings/os.lm2#L192)

  Генерировать случайные byte.

  **Форма вызова:**

  ```lm2
  os\apr\generate_random_bytes(buf := input_buf; length := input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_general.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L236) · [apr_general.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_83f41cb3509e3af4).

- [`os\align_forward`](../../docs/core_catalog/bindings/os.lm2#L1966)

  **Форма вызова:**

  ```lm2
  os\gb\align_forward(ptr := input_ptr; alignment := input_alignment)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:801](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L801)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_8d481e00ef323b37).

- [`os\assert_handler`](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_a1413e0e84d174cd)

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [gb.h:788](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L788)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_a1413e0e84d174cd).

- [`os\binary_search`](../../docs/core_catalog/bindings/os.lm2#L1908)

  Возвращает index или -1, если не найден.

  **Форма вызова:**

  ```lm2
  os\gb\binary_search(base := input_base; count := input_count; size := input_size; key := input_key; compare_proc := input_compare_proc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1336](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1336) · [gb.h:1338](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1338)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_b1663dc2275477d1).

- [`os\default_resize_align`](../../docs/core_catalog/bindings/os.lm2#L1814)

  Используйте это, если вам не нужно выделение размера "fancy".

  **Форма вызова:**

  ```lm2
  os\gb\default_resize_align(a := input_a; ptr := input_ptr; old_size := input_old_size; new_size := input_new_size; alignment := input_alignment)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1137](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1137) · [gb.h:1138](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1138)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_2c2bc6dfc6efea98).

- [`os\dll_load`](../../docs/core_catalog/bindings/os.lm2#L1641)

  /////////////////////////////////////////////////////////////

  **Форма вызова:**

  ```lm2
  os\gb\dll_load(filepath := input_filepath)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:8649](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L8649) · [gb.h:2107](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2107)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_d88fd549525bfec7).

- [`os\dll_unload`](../../docs/core_catalog/bindings/os.lm2#L1571)

  **Форма вызова:**

  ```lm2
  os\gb\dll_unload(dll := input_dll)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:2108](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2108)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_12a355d78bdb9ef9).

- [`os\endian_swap16`](../../docs/core_catalog/bindings/os.lm2#L1691)

  **Форма вызова:**

  ```lm2
  os\gb\endian_swap16(i := input_i)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:2153](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2153)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_8d61f29f29effb59).

- [`os\endian_swap32`](../../docs/core_catalog/bindings/os.lm2#L1709)

  **Форма вызова:**

  ```lm2
  os\gb\endian_swap32(i := input_i)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:2154](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2154)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_d8fdf168ab829d34).

- [`os\endian_swap64`](../../docs/core_catalog/bindings/os.lm2#L1727)

  **Форма вызова:**

  ```lm2
  os\gb\endian_swap64(i := input_i)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:2155](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2155)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_a8093d770ed9a73c).

- [`os\key_state_update`](../../docs/core_catalog/bindings/os.lm2#L2050)

  **Форма вызова:**

  ```lm2
  os\gb\key_state_update(s := input_s; is_down := input_is_down)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:2314](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2314)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_9b5564f03bb198ed).

- [`os\lfence`](../../docs/core_catalog/bindings/os.lm2#L2258)

  **Форма вызова:**

  ```lm2
  os\gb\lfence()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [gb.h:917](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L917)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_acc12f29d47aa774).

- [`os\mfence`](../../docs/core_catalog/bindings/os.lm2#L2263)

  **Форма вызова:**

  ```lm2
  os\gb\mfence()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [gb.h:915](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L915)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_5efe38b7599bceb1).

- [`os\pointer_add`](../../docs/core_catalog/bindings/os.lm2#L1977)

  **Форма вызова:**

  ```lm2
  os\gb\pointer_add(ptr := input_ptr; bytes := input_bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:803](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L803)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_7563bd2cbe8228e9).

- [`os\pointer_add_const`](../../docs/core_catalog/bindings/os.lm2#L1883)

  **Форма вызова:**

  ```lm2
  os\gb\pointer_add_const(ptr := input_ptr; bytes := input_bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:805](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L805)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_b47bbfd09d3e424e).

- [`os\pointer_diff`](../../docs/core_catalog/bindings/os.lm2#L1681)

  **Форма вызова:**

  ```lm2
  os\gb\pointer_diff(begin := input_begin; end := input_end)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:807](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L807)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_af22a50486b74cda).

- [`os\pointer_sub`](../../docs/core_catalog/bindings/os.lm2#L1983)

  **Форма вызова:**

  ```lm2
  os\gb\pointer_sub(ptr := input_ptr; bytes := input_bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:804](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L804)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_ea1650053f0e0ef6).

- [`os\pointer_sub_const`](../../docs/core_catalog/bindings/os.lm2#L1889)

  **Форма вызова:**

  ```lm2
  os\gb\pointer_sub_const(ptr := input_ptr; bytes := input_bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:806](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L806)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_4fdb629e8e8feb63).

- [`os\rdtsc`](../../docs/core_catalog/bindings/os.lm2#L2246)

  /////////////////////////////////////////////////////////////

  **Форма вызова:**

  ```lm2
  os\gb\rdtsc()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [gb.h:2112](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2112) · [gb.h:2118](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2118)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_7dd6c36530deb284).

- [`os\reverse`](../../docs/core_catalog/bindings/os.lm2#L2006)

  **Форма вызова:**

  ```lm2
  os\gb\reverse(base := input_base; count := input_count; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1344](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1344)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_9b13fd7ff7d20219).

- [`os\sfence`](../../docs/core_catalog/bindings/os.lm2#L2268)

  **Форма вызова:**

  ```lm2
  os\gb\sfence()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [gb.h:916](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L916)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_127fa273d07a6247).

- [`os\shuffle`](../../docs/core_catalog/bindings/os.lm2#L2013)

  **Форма вызова:**

  ```lm2
  os\gb\shuffle(base := input_base; count := input_count; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1341](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1341)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_faa3772da35ebc34).

- [`os\vm_purge`](../../docs/core_catalog/bindings/os.lm2#L1605)

  **Форма вызова:**

  ```lm2
  os\gb\vm_purge(vm := input_vm)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1072](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1072)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_0fcf26c63f7e15d9).

- [`os\vm_trim`](../../docs/core_catalog/bindings/os.lm2#L1840)

  **Форма вызова:**

  ```lm2
  os\gb\vm_trim(vm := input_vm; lead_size := input_lead_size; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1071](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1071)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_ac87d128fbbf118d).

- [`os\zero_size`](../../docs/core_catalog/bindings/os.lm2#L1993)

  **Форма вызова:**

  ```lm2
  os\gb\zero_size(ptr := input_ptr; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:810](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L810)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_6fdf7cd6b4b47109).

- [`os\memchr`](../../docs/core_catalog/bindings/os.lm2#L179)

  Вспомогательный макрос для APR_STRINGIFY

  **Форма вызова:**

  ```lm2
  os\apr\memchr(s := input_s; c := input_c; n := input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_general.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L158) · [apr_general.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L167)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2d197b9d1cdc1d36).

### Пользователи и группы

Идентификаторы и имена пользователя или группы преобразуются через сведения операционной системы.

| Аргументы | Назначение и применение |
| --- | --- |
| `userid`, `groupid`, `username`, `groupname` | Идентификаторы и имена пользователя/группы. `*_get` ищет ID по имени, `*_name_get` возвращает имя по ID; `uid_current` выдаёт текущие user ID и group ID. |
| `dirname`, `p` | `dirname` получает домашний каталог указанного пользователя; выходные строки выделяются из APR pool `p`. |
| `left`, `right` | Два идентификатора одного вида для сравнения. |

- [`os\gid_compare`](../../docs/core_catalog/bindings/os.lm2#L27)

  Сравните два идентификатора группы на предмет равенства. Эта function доступна только в том случае, если определен APR_HAS_USER.

  **Результат:** APR_SUCCESS, если structure apr_gid_t идентифицируют одну и ту же группу, APR_EMISMATCH, если нет, APR_BADARG, если apr_gid_t недействителен.

  **Форма вызова:**

  ```lm2
  os\apr\gid_compare(left := input_left; right := input_right)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_user.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L136) · [apr_user.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L145)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_af828884b3263df4).

- [`os\gid_get`](../../docs/core_catalog/bindings/os.lm2#L237)

  Получить идентификатор группы для указанного имени группы. Эта function доступна только в том случае, если определен APR_HAS_USER.

  **Форма вызова:**

  ```lm2
  os\apr\gid_get(groupid := input_groupid; groupname := input_groupname; p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_user.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L126) · [apr_user.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L133)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4bed8b3e6db7ab4d).

- [`os\gid_name_get`](../../docs/core_catalog/bindings/os.lm2#L1029)

  Получить имя группы для указанного идентификатора группы. Эта function доступна, только если определен APR_HAS_USER.

  **Форма вызова:**

  ```lm2
  os\apr\gid_name_get(groupname := input_groupname; groupid := input_groupid; p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_user.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L116) · [apr_user.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L123)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_dac79a01a564236f).

- [`os\uid_compare`](../../docs/core_catalog/bindings/os.lm2#L56)

  Сравните два идентификатора пользователя на предмет равенства. Эта function доступна только в том случае, если определен APR_HAS_USER.

  **Результат:** APR_SUCCESS, если structure apr_uid_t идентифицируют одного и того же пользователя, APR_EMISMATCH, если нет, APR_BADARG, если apr_uid_t недействителен.

  **Форма вызова:**

  ```lm2
  os\apr\uid_compare(left := input_left; right := input_right)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_user.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L102) · [apr_user.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_54bf12fa39f833ac).

- [`os\uid_current`](../../docs/core_catalog/bindings/os.lm2#L715)

  Получить идентификатор пользователя (и идентификатор группы) вызывающего процесса. Эта function доступна только в том случае, если определен APR_HAS_USER.

  **Форма вызова:**

  ```lm2
  os\apr\uid_current(userid := input_userid; groupid := input_groupid; p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_user.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L59) · [apr_user.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_9c32122c6786e730).

- [`os\uid_get`](../../docs/core_catalog/bindings/os.lm2#L700)

  Получить идентификатор пользователя (и идентификатор группы) для указанного имени пользователя. Эта function доступна только в том случае, если определен APR_HAS_USER.

  **Форма вызова:**

  ```lm2
  os\apr\uid_get(userid := input_userid; groupid := input_groupid; username := input_username; p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_user.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L80) · [apr_user.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L88)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_16bfe2587ea0333e).

- [`os\uid_homepath_get`](../../docs/core_catalog/bindings/os.lm2#L1059)

  Получить домашний каталог указанного пользователя. Эта function доступна только в том случае, если определен APR_HAS_USER.

  **Форма вызова:**

  ```lm2
  os\apr\uid_homepath_get(dirname := input_dirname; username := input_username; p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_user.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L91) · [apr_user.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_66f78dd68d01cb06).

- [`os\uid_name_get`](../../docs/core_catalog/bindings/os.lm2#L1044)

  Получить имя пользователя для указанного идентификатора пользователя. Эта function доступна только в том случае, если определен APR_HAS_USER.

  **Форма вызова:**

  ```lm2
  os\apr\uid_name_get(username := input_username; userid := input_userid; p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_user.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L70) · [apr_user.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_3dca7d36c50bc847).

### Каталоги LDAP

Контекст и параметры LDAP подготавливают соединение и разбор адреса службы каталогов.

| Аргументы | Назначение и применение |
| --- | --- |
| `url`, `url_in`, `ludpp` | Входной LDAP `url`; функции parse записывают разобранное описание через `ludpp`. |
| `ld`, `bindDN`, `bindPW` | Соединение LDAP и имя/пароль для повторного подключения при переходе по referral. |
| `pool`, `result_err` | APR `pool` для создаваемых данных и выходное описание результата/ошибки. |

- [`os\ldap_is_ldap_url`](../../docs/core_catalog/bindings/os.lm2#L1406)

  Это URL URL-адрес ldap? ldap://

  **Форма вызова:**

  ```lm2
  os\apr_util\ldap_is_ldap_url(url := input_url)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_ldap_url.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L70) · [apr_ldap_url.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_efbec99ade192405).

- [`os\ldap_is_ldapi_url`](../../docs/core_catalog/bindings/os.lm2#L1412)

  Это URL URL-адрес socket ldap? лдапи://

  **Форма вызова:**

  ```lm2
  os\apr_util\ldap_is_ldapi_url(url := input_url)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_ldap_url.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L82) · [apr_ldap_url.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_3ed1f46050fa5750).

- [`os\ldap_is_ldaps_url`](../../docs/core_catalog/bindings/os.lm2#L1418)

  Это URL URL-адрес SSL ldap? ldaps://

  **Форма вызова:**

  ```lm2
  os\apr_util\ldap_is_ldaps_url(url := input_url)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_ldap_url.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L76) · [apr_ldap_url.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_02b19af014b32af1).

- [`os\ldap_rebind_add`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_2024a8a47aa497c8)

  APR LDAP rebind_add function

  **Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  Источник: [apr_ldap_rebind.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_rebind.h#L54) · [apr_ldap_rebind.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_rebind.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_2024a8a47aa497c8).

- [`os\ldap_rebind_remove`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_e1f4fa297c19e7b4)

  APR LDAP rebind_remove function

  **Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  Источник: [apr_ldap_rebind.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_rebind.h#L80) · [apr_ldap_rebind.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_rebind.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_e1f4fa297c19e7b4).

- [`os\ldap_url_parse`](../../docs/core_catalog/bindings/os.lm2#L1492)

  Разобрать LDAP URL.

  **Форма вызова:**

  ```lm2
  os\apr_util\ldap_url_parse(pool := input_pool; url_in := input_url_in; ludpp := input_ludpp; result_err := input_result_err)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_ldap_url.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L100) · [apr_ldap_url.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_f9a39d891d8398ac).

- [`os\ldap_url_parse_ext`](../../docs/core_catalog/bindings/os.lm2#L1501)

  Разобрать LDAP URL.

  **Форма вызова:**

  ```lm2
  os\apr_util\ldap_url_parse_ext(pool := input_pool; url_in := input_url_in; ludpp := input_ludpp; result_err := input_result_err)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_ldap_url.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L88) · [apr_ldap_url.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_bec7663d376d29b6).

### Платформенные дескрипторы

Преобразования связывают переносимое представление ресурса с его платформенным дескриптором.

| Аргументы | Назначение и применение |
| --- | --- |
| `thedir`, `dir`, `thefile`, `file`, `thesock`, `sock`, `apr_sock`, `os_sock_info` | APR get/put преобразует `file`/directory/socket handles между APR и операционной системы. Make получает описание native socket. |
| `ospmutex`, `pmutex`, `osshm`, `shm`, `thethd`, `thd`, `thekey`, `key` | Аналогичные пары представляют process mutex, shared memory, thread и thread-local `key`. |
| `pool`, `cont`, `flags`, `register_cleanup` | `pool` владеет обёрткой; `flags` задаёт `file` режим, `register_cleanup` — очистку при завершении `pool`. |
| `tid1`, `tid2`, `uuid_data` | `thread_equal` сравнивает два системных ID потока; `uuid_data` принимает 16-байтовый UUID. |

- [`os\os_default_encoding`](../../docs/core_catalog/bindings/os.lm2#L1145)

  Получите имя системного набора символов по умолчанию.

  **Форма вызова:**

  ```lm2
  os\apr\os_default_encoding(pool := input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_portable.h:528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L528) · [apr_portable.h:532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L532)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4bcb529e3576d5b1).

- [`os\os_dir_get`](../../docs/core_catalog/bindings/os.lm2#L843)

  преобразовать каталог из type apr в type, специфичный для ОС.

  **Форма вызова:**

  ```lm2
  os\apr\os_dir_get(thedir := input_thedir; dir := input_dir)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_portable.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L234) · [apr_portable.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L239)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_da2abbbe615049f4).

- [`os\os_dir_put`](../../docs/core_catalog/bindings/os.lm2#L747)

  преобразовать каталог из type, специфичного для ОС, в type APR.

  **Форма вызова:**

  ```lm2
  os\apr\os_dir_put(dir := input_dir; thedir := input_thedir; cont := input_cont)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_portable.h:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L392) · [apr_portable.h:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L398)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_21b2a10c25aad6b2).

- [`os\os_file_get`](../../docs/core_catalog/bindings/os.lm2#L264)

  преобразовать файл из type APR в type, специфичный для ОС. В Unix можно получить file descriptor только из type файла apr.

  **Форма вызова:**

  ```lm2
  os\apr\os_file_get(thefile := input_thefile; file := input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_portable.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L224) · [apr_portable.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L231)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_63495d02455c9e5a).

- [`os\os_file_put`](../../docs/core_catalog/bindings/os.lm2#L796)

  преобразовать файл из type, специфичного для ОС, в type APR. В Unix можно поместить file descriptor только в type файла apr.

  **Форма вызова:**

  ```lm2
  os\apr\os_file_put(file := input_file; thefile := input_thefile; flags := input_flags; cont := input_cont)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_portable.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L352) · [apr_portable.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L361)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_7dc2d0b9efe37212).

- [`os\os_global_mutex_get`](../../docs/core_catalog/bindings/os.lm2#L276)

  **Форма вызова:**

  ```lm2
  os\apr\os_global_mutex_get(ospmutex := input_ospmutex; pmutex := input_pmutex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_portable.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L219)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ca489cd225ebd756).

- [`os\os_locale_encoding`](../../docs/core_catalog/bindings/os.lm2#L1152)

  Получите имя текущего набора символов локали. Отправляется к apr_os_default_encoding(), если данные текущей локали не могут быть получены в этой системе.

  **Форма вызова:**

  ```lm2
  os\apr\os_locale_encoding(pool := input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_portable.h:535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L535) · [apr_portable.h:541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L541)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_a3844acb91487cb2).

- [`os\os_pipe_put`](../../docs/core_catalog/bindings/os.lm2#L830)

  преобразовать файл из type, специфичного для ОС, в type APR. В Unix можно поместить file descriptor только в type файла apr.

  **Форма вызова:**

  ```lm2
  os\apr\os_pipe_put(file := input_file; thefile := input_thefile; cont := input_cont)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_portable.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L365) · [apr_portable.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L373)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_70414c2b6a6f2fd4).

- [`os\os_pipe_put_ex`](../../docs/core_catalog/bindings/os.lm2#L814)

  преобразовать файл из type, специфичного для ОС, в type APR. В Unix можно поместить file descriptor только в type файла apr.

  **Форма вызова:**

  ```lm2
  os\apr\os_pipe_put_ex(file := input_file; thefile := input_thefile; register_cleanup := input_register_cleanup; cont := input_cont)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_portable.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L377) · [apr_portable.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L387)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_1ce656e6b232e2fc).

- [`os\os_shm_get`](../../docs/core_catalog/bindings/os.lm2#L318)

  преобразовать shm из type apr в type, специфичный для ОС.

  **Форма вызова:**

  ```lm2
  os\apr\os_shm_get(osshm := input_osshm; shm := input_shm)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_portable.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L287) · [apr_portable.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L292)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_79b6ac03ba25b738).

- [`os\os_shm_put`](../../docs/core_catalog/bindings/os.lm2#L935)

  преобразовать общую memory из type, специфичного для ОС, в type APR. В архитектурах с разветвлением () это обычно не что иное, как сопоставленный блок memory. В архитектурах без разветвлений это обычно некий внутренний handle для передачи сопоставления от процесса к процессу.

  **Форма вызова:**

  ```lm2
  os\apr\os_shm_put(shm := input_shm; osshm := input_osshm; cont := input_cont)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_portable.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L479) · [apr_portable.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L488)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_b3088b1c0338e653).

- [`os\os_sock_get`](../../docs/core_catalog/bindings/os.lm2#L331)

  Преобразование socket из type apr в специальный socket OS.

  **Форма вызова:**

  ```lm2
  os\apr\os_sock_get(thesock := input_thesock; sock := input_sock)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_portable.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L242) · [apr_portable.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L247)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2d6b9c56693173de).

- [`os\os_sock_make`](../../docs/core_catalog/bindings/os.lm2#L966)

  Создайте socket из существующего дескриптора, а также локальных и удаленных address socket. Если вы знаете только дескриптор/дескриптор или если это не настоящий socket, используйте вместо него apr_os_sock_put().

  **Форма вызова:**

  ```lm2
  os\apr\os_sock_make(apr_sock := input_apr_sock; os_sock_info := input_os_sock_info; cont := input_cont)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_portable.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L417) · [apr_portable.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L427)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_0f878120e3651d19).

- [`os\os_sock_put`](../../docs/core_catalog/bindings/os.lm2#L984)

  Преобразуйте socket из type, специфичного для конкретной ОС, в type APR. Если sock указывает на NULL, socket будет создан из предоставленного пула. Если **sock не указывает на NULL, structure, на которую указывает sock, будет повторно использоваться и обновляться с использованием данного socket. Если это настоящий socket, лучше всего вызвать apr_os_sock_make() и предоставить APR дополнительную информацию о socket.

  **Форма вызова:**

  ```lm2
  os\apr\os_sock_put(sock := input_sock; thesock := input_thesock; cont := input_cont)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_portable.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L402) · [apr_portable.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L413)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_addce4698f2509eb).

- [`os\os_thread_current`](../../docs/core_catalog/bindings/os.lm2#L1083)

  Получить тему ID

  **Форма вызова:**

  ```lm2
  os\apr\os_thread_current()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [apr_portable.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L335) · [apr_portable.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L338)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c986fd177943dca4).

- [`os\os_thread_equal`](../../docs/core_catalog/bindings/os.lm2#L41)

  Сравните два идентификатора thread

  **Результат:** ненулевое значение, если два thread равны, ноль в противном случае

  **Форма вызова:**

  ```lm2
  os\apr\os_thread_equal(tid1 := input_tid1; tid2 := input_tid2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_portable.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L340) · [apr_portable.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L346)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_fe3003a3f58e26b1).

- [`os\os_thread_get`](../../docs/core_catalog/bindings/os.lm2#L882)

  преобразовать thread в type ОС из type APR.

  **Форма вызова:**

  ```lm2
  os\apr\os_thread_get(thethd := input_thethd; thd := input_thd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_portable.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L300) · [apr_portable.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L305)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_56457c4e03d0c586).

- [`os\os_thread_put`](../../docs/core_catalog/bindings/os.lm2#L999)

  преобразовать thread из type, специфичного для ОС, в type APR.

  **Форма вызова:**

  ```lm2
  os\apr\os_thread_put(thd := input_thd; thethd := input_thethd; cont := input_cont)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_portable.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L316) · [apr_portable.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L322)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_7e833a27ba316837).

- [`os\os_threadkey_get`](../../docs/core_catalog/bindings/os.lm2#L344)

  преобразовать ключ частной memory thread в type, специфичный для ОС, из type APR.

  **Форма вызова:**

  ```lm2
  os\apr\os_threadkey_get(thekey := input_thekey; key := input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_portable.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L308) · [apr_portable.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L313)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_3aebe013c1f5ae7c).

- [`os\os_threadkey_put`](../../docs/core_catalog/bindings/os.lm2#L1014)

  преобразовать ключ частной memory thread из type, специфичного для ОС, в type APR.

  **Форма вызова:**

  ```lm2
  os\apr\os_threadkey_put(key := input_key; thekey := input_thekey; cont := input_cont)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_portable.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L326) · [apr_portable.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L332)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_49cdbfa2a44f2147).

- [`os\os_uuid_get`](../../docs/core_catalog/bindings/os.lm2#L107)

  Частное: модуль apr_uuid от apr-util, если он поддерживается платформой.

  **Форма вызова:**

  ```lm2
  os\apr\os_uuid_get(uuid_data := input_uuid_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_portable.h:521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L521) · [apr_portable.h:524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L524)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_07485b534ce4c6c1).

### Упорядоченное хранение и поиск

Skip list хранит элементы в заданном порядке сравнения и поддерживает поиск, вставку и удаление.

| Аргументы | Назначение и применение |
| --- | --- |
| `sl`, `data` | Skip list и добавляемый элемент либо ключ поиска/удаления. Сравнение элементов задаётся функциями списка. |
| `comp`, `func`, `XXX1`, `XXX2` | Функции сравнения. `XXX1/XXX2` задают дополнительный индекс; `func` в `find_compare` выбирает сравнение для поиска. |
| `iter` | Узел списка; поиск записывает найденный узел через `iter`, next/previous изменяют текущую позицию. `element/remove_node` получают сам узел. |
| `myfree` | Callback освобождения данных удаляемого элемента. |
| `mem`, `size` | Блок памяти и размер в байтах для выделения/освобождения через skip list. |
| `sl1`, `sl2` | Два списка для merge: элементы переходят в `sl1`, `sl2` становится пустым. |

- [`os\skiplist_add`](../../docs/core_catalog/bindings/os.lm2#L428)

  Добавьте элемент в список пропуска, используя существующую function сравнения, допускающую дубликаты. Если для списка пропуска не задана function сравнения, элемент не будет вставлен и будет возвращен NULL.

  **Форма вызова:**

  ```lm2
  os\apr\skiplist_add(sl := input_sl; data := input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_skiplist.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L233) · [apr_skiplist.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_fc2536677cfcbb5d).

- [`os\skiplist_add_compare`](../../docs/core_catalog/bindings/os.lm2#L465)

  Добавьте элемент в список пропуска, используя указанную function сравнения, допускающую дубликаты.

  **Форма вызова:**

  ```lm2
  os\apr\skiplist_add_compare(sl := input_sl; data := input_data; comp := input_comp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_skiplist.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L223) · [apr_skiplist.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L230)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_df2b4e2888d2fcb5).

- [`os\skiplist_add_index`](../../docs/core_catalog/bindings/os.lm2#L359)

  Установите в качестве function индексирования указанные function сравнения и перестройте index. Если index уже существует, он не будет заменен и function сравнения не будут изменены.

  **Форма вызова:**

  ```lm2
  os\apr\skiplist_add_index(sl := input_sl; XXX1 := input_XXX1; XXX2 := input_XXX2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_skiplist.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L112) · [apr_skiplist.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_0bac282c926a8a72).

- [`os\skiplist_alloc`](../../docs/core_catalog/bindings/os.lm2#L652)

  Выделите memory, используя тот же механизм, что и для списка пропуска. Если для apr_skiplist_init() был предоставлен пул, memory будет выделена из пула или из списка свободных ресурсов, поддерживаемого списком пропуска. В противном случае memory будет выделена с использованием function heap стандартной библиотеки C.

  **Форма вызова:**

  ```lm2
  os\apr\skiplist_alloc(sl := input_sl; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_skiplist.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L67) · [apr_skiplist.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_24e99b44c16298b5).

- [`os\skiplist_element`](../../docs/core_catalog/bindings/os.lm2#L1197)

  Вернуть элемент узла списка пропуска

  **Форма вызова:**

  ```lm2
  os\apr\skiplist_element(iter := input_iter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_skiplist.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L197) · [apr_skiplist.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L201)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ee80e28f8c4b5c15).

- [`os\skiplist_find`](../../docs/core_catalog/bindings/os.lm2#L559)

  Верните следующий соответствующий элемент в списке пропуска, используя текущую function сравнения.

  **Форма вызова:**

  ```lm2
  os\apr\skiplist_find(sl := input_sl; data := input_data; iter := input_iter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_skiplist.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L145) · [apr_skiplist.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L153)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_f869fdb583a2d3b1).

- [`os\skiplist_find_compare`](../../docs/core_catalog/bindings/os.lm2#L600)

  Верните следующий соответствующий элемент в списке пропуска, используя указанную function сравнения.

  **Форма вызова:**

  ```lm2
  os\apr\skiplist_find_compare(sl := input_sl; data := input_data; iter := input_iter; func := input_func)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_skiplist.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L131) · [apr_skiplist.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_817768bcb84df6eb).

- [`os\skiplist_free`](../../docs/core_catalog/bindings/os.lm2#L450)

  Освободите memory, используя тот же механизм, что и список пропуска. Если для apr_skiplist_init() был предоставлен пул, memory будет добавлена ​​в свободный список, поддерживаемый списком пропуска, и будет доступна для операций в списке пропуска или для других вызовов apr_skiplist_alloc(). В противном случае memory будет освобождена с помощью function heap стандартной библиотеки C.

  **Форма вызова:**

  ```lm2
  os\apr\skiplist_free(sl := input_sl; mem := input_mem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_skiplist.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L78) · [apr_skiplist.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L88)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_cb8814c0e4c1d123).

- [`os\skiplist_getlist`](../../docs/core_catalog/bindings/os.lm2#L1186)

  Возвращает список, поддерживаемый абстракцией списка пропуска.

  **Форма вызова:**

  ```lm2
  os\apr\skiplist_getlist(sl := input_sl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_skiplist.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L125) · [apr_skiplist.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L129)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_5e3d2b0d4304015e).

- [`os\skiplist_height`](../../docs/core_catalog/bindings/os.lm2#L67)

  Возвращает высоту списка (количество путей пропуска) в O(1).

  **Форма вызова:**

  ```lm2
  os\apr\skiplist_height(sl := input_sl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_skiplist.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L340) · [apr_skiplist.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L344)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_5c8b710c41614701).

- [`os\skiplist_insert`](../../docs/core_catalog/bindings/os.lm2#L436)

  Вставить элемент в skip list, если такого элемента в нём ещё нет, используя существующую function сравнения. Если function сравнения для списка не задана, элемент не вставляется и возвращается NULL.

  **Форма вызова:**

  ```lm2
  os\apr\skiplist_insert(sl := input_sl; data := input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_skiplist.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L213) · [apr_skiplist.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L221)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_6a9b950114caf5c0).

- [`os\skiplist_insert_compare`](../../docs/core_catalog/bindings/os.lm2#L473)

  Вставьте элемент в список пропуска, используя указанную function сравнения, если он еще не существует.

  **Форма вызова:**

  ```lm2
  os\apr\skiplist_insert_compare(sl := input_sl; data := input_data; comp := input_comp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_skiplist.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L203) · [apr_skiplist.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L210)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_620e1ef06441c747).

- [`os\skiplist_last`](../../docs/core_catalog/bindings/os.lm2#L567)

  Верните последний соответствующий элемент в списке пропуска, используя текущую function сравнения.

  **Форма вызова:**

  ```lm2
  os\apr\skiplist_last(sl := input_sl; data := input_data; iter := input_iter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_skiplist.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L168) · [apr_skiplist.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L176)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_92d72ea72b5439b8).

- [`os\skiplist_last_compare`](../../docs/core_catalog/bindings/os.lm2#L584)

  Верните последний соответствующий элемент в списке пропуска, используя указанную function сравнения.

  **Форма вызова:**

  ```lm2
  os\apr\skiplist_last_compare(sl := input_sl; data := input_data; iter := input_iter; comp := input_comp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_skiplist.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L155) · [apr_skiplist.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L164)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_80a7b3bf158061a3).

- [`os\skiplist_merge`](../../docs/core_catalog/bindings/os.lm2#L1165)

  Объедините два списка пропуска. XXX SEMANTICS

  **Форма вызова:**

  ```lm2
  os\apr\skiplist_merge(sl1 := input_sl1; sl2 := input_sl2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_skiplist.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L368) · [apr_skiplist.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L373)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_64102e55fd811d81).

- [`os\skiplist_next`](../../docs/core_catalog/bindings/os.lm2#L629)

  Возвращает следующий элемент в списке пропуска. Если iter указывает на значение NULL при записи, будет возвращен NULL.

  **Форма вызова:**

  ```lm2
  os\apr\skiplist_next(sl := input_sl; iter := input_iter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_skiplist.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L179) · [apr_skiplist.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L186)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_f648c139ab3a4f71).

- [`os\skiplist_peek`](../../docs/core_catalog/bindings/os.lm2#L1176)

  Верните первый элемент в списке пропуска, оставив элемент в списке пропуска. NULL будет возвращен, если элементов нет.

  **Форма вызова:**

  ```lm2
  os\apr\skiplist_peek(sl := input_sl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_skiplist.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L327) · [apr_skiplist.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L332)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_51fba7ba690bfc8a).

- [`os\skiplist_pop`](../../docs/core_catalog/bindings/os.lm2#L382)

  Возвращает первый элемент в списке пропуска, удаляя элемент из списка пропуска. NULL будет возвращен, если элементов нет.

  **Форма вызова:**

  ```lm2
  os\apr\skiplist_pop(sl := input_sl; myfree := input_myfree)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_skiplist.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L319) · [apr_skiplist.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L325)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_043797c40684c978).

- [`os\skiplist_preheight`](../../docs/core_catalog/bindings/os.lm2#L73)

  Возвращает предопределенную максимальную высоту списка пропуска.

  **Форма вызова:**

  ```lm2
  os\apr\skiplist_preheight(sl := input_sl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_skiplist.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L346) · [apr_skiplist.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L350)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2c93d4ebb5b045b7).

- [`os\skiplist_previous`](../../docs/core_catalog/bindings/os.lm2#L637)

  Вернуть предыдущий элемент в списке пропуска. Если iter указывает на значение NULL при записи, будет возвращен NULL.

  **Форма вызова:**

  ```lm2
  os\apr\skiplist_previous(sl := input_sl; iter := input_iter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_skiplist.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L188) · [apr_skiplist.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L195)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_fe42934ba09fcd6c).

- [`os\skiplist_remove`](../../docs/core_catalog/bindings/os.lm2#L491)

  Удалите элемент из списка пропуска, используя существующую function сравнения для поиска элемента. В случае дубликатов первая запись будет удалена. Если элемент не найден, будет возвращен 0. В противном случае будет возвращен heightXXX. Если для списка пропуска не задана function сравнения, элемент не будет удален и будет возвращен 0.

  **Форма вызова:**

  ```lm2
  os\apr\skiplist_remove(sl := input_sl; data := input_data; myfree := input_myfree)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_skiplist.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L292) · [apr_skiplist.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L303)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2c834201de754cbc).

- [`os\skiplist_remove_all`](../../docs/core_catalog/bindings/os.lm2#L400)

  Удалите все элементы из списка пропуска.

  **Форма вызова:**

  ```lm2
  os\apr\skiplist_remove_all(sl := input_sl; myfree := input_myfree)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_skiplist.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L305) · [apr_skiplist.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L310)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c00c04170f05d87a).

- [`os\skiplist_remove_compare`](../../docs/core_catalog/bindings/os.lm2#L526)

  Удалите элемент из списка пропуска, используя указанную function сравнения для поиска элемента. В случае дубликатов первая запись будет удалена. Если элемент не найден, будет возвращен 0. В противном случае будет возвращен heightXXX.

  **Форма вызова:**

  ```lm2
  os\apr\skiplist_remove_compare(sl := input_sl; data := input_data; myfree := input_myfree; comp := input_comp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_skiplist.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L279) · [apr_skiplist.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L289)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_50c47cb3e95e2f9a).

- [`os\skiplist_remove_node`](../../docs/core_catalog/bindings/os.lm2#L615)

  Удалить узел из списка пропуска.

  **Форма вызова:**

  ```lm2
  os\apr\skiplist_remove_node(sl := input_sl; iter := input_iter; myfree := input_myfree)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_skiplist.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L269) · [apr_skiplist.h:275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L275)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_801e2b4b717d26fa).

- [`os\skiplist_replace`](../../docs/core_catalog/bindings/os.lm2#L507)

  Добавьте элемент в список пропуска, используя существующую function сравнения, удалив существующие дубликаты. Если для списка пропуска не задана function сравнения, элемент не будет вставлен, не будет заменен и будет возвращен NULL.

  **Форма вызова:**

  ```lm2
  os\apr\skiplist_replace(sl := input_sl; data := input_data; myfree := input_myfree)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_skiplist.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L257) · [apr_skiplist.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L266)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_7ffec6ccde8ab614).

- [`os\skiplist_replace_compare`](../../docs/core_catalog/bindings/os.lm2#L544)

  Добавьте элемент в список пропуска, используя указанную function сравнения, удалив существующие дубликаты. Если для списка пропуска не задана function сравнения, элемент не будет вставлен, не будет заменен и будет возвращен NULL.

  **Форма вызова:**

  ```lm2
  os\apr\skiplist_replace_compare(sl := input_sl; data := input_data; myfree := input_myfree; comp := input_comp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_skiplist.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L243) · [apr_skiplist.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L253)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_b18dff08a1e78bca).

- [`os\skiplist_size`](../../docs/core_catalog/bindings/os.lm2#L83)

  Возвращает размер списка (количество элементов) в O(1).

  **Форма вызова:**

  ```lm2
  os\apr\skiplist_size(sl := input_sl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_skiplist.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L334) · [apr_skiplist.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L338)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_22aaadfb0d4800eb).

### Символы, строки и преобразования

Вспомогательные функции сравнивают и преобразуют текстовые значения.

| Аргументы | Назначение и применение |
| --- | --- |
| `str`, `string`, `c`, `value`, `base` | Character helpers получают код символа; first/last occurrence ищет `c` в `str`. Integer-to-`string` получает число и систему счисления `base`. |
| `buffer`, `len` | UCS-2 → UTF-8 пишет `buffer` с заданной ёмкость в байтах `len`. |
| `a`, `b`, `n` | Case-insensitive compare получает две строки; `n` ограничивает сравнение первыми `n` байтами. |

- [`os\char_first_occurence`](../../docs/core_catalog/bindings/os.lm2#L1865)

  **Форма вызова:**

  ```lm2
  os\gb\char_first_occurence(str := input_str; c := input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1381](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1381)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_0a3ec27a5f0de4c9).

- [`os\char_is_alpha`](../../docs/core_catalog/bindings/os.lm2#L1761)

  **Форма вызова:**

  ```lm2
  os\gb\char_is_alpha(c := input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1357](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1357)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_79d4dc89deacd6e8).

- [`os\char_is_alphanumeric`](../../docs/core_catalog/bindings/os.lm2#L1766)

  **Форма вызова:**

  ```lm2
  os\gb\char_is_alphanumeric(c := input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1358](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1358)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_b9545684c2539ab4).

- [`os\char_is_digit`](../../docs/core_catalog/bindings/os.lm2#L1771)

  **Форма вызова:**

  ```lm2
  os\gb\char_is_digit(c := input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1355](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1355)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_90e1c678f2d290b2).

- [`os\char_is_hex_digit`](../../docs/core_catalog/bindings/os.lm2#L1776)

  **Форма вызова:**

  ```lm2
  os\gb\char_is_hex_digit(c := input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1356](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1356)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_8d0622a2860cb52c).

- [`os\char_is_space`](../../docs/core_catalog/bindings/os.lm2#L1781)

  **Форма вызова:**

  ```lm2
  os\gb\char_is_space(c := input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1354](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1354)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_753a3e0d92b56f2c).

- [`os\char_last_occurence`](../../docs/core_catalog/bindings/os.lm2#L1871)

  **Форма вызова:**

  ```lm2
  os\gb\char_last_occurence(str := input_str; c := input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1382](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1382)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_fe1614ca8209e761).

- [`os\char_to_lower`](../../docs/core_catalog/bindings/os.lm2#L1747)

  /////////////////////////////////////////////////////////////

  **Форма вызова:**

  ```lm2
  os\gb\char_to_lower(c := input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1346](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1346) · [gb.h:1352](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1352)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_c74dca6e262e96e0).

- [`os\char_to_upper`](../../docs/core_catalog/bindings/os.lm2#L1752)

  **Форма вызова:**

  ```lm2
  os\gb\char_to_upper(c := input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1353](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1353)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_44b76cc98929ab3d).

- [`os\digit_to_int`](../../docs/core_catalog/bindings/os.lm2#L1790)

  **Форма вызова:**

  ```lm2
  os\gb\digit_to_int(c := input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1359](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1359)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_897f8836c285c580).

- [`os\hex_digit_to_int`](../../docs/core_catalog/bindings/os.lm2#L1795)

  **Форма вызова:**

  ```lm2
  os\gb\hex_digit_to_int(c := input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1360](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1360)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_be538fc6bd3a4758).

- [`os\i64_to_str`](../../docs/core_catalog/bindings/os.lm2#L1853)

  **Форма вызова:**

  ```lm2
  os\gb\i64_to_str(value := input_value; string := input_string; base := input_base)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1392](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1392)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_390abbf68a7bc06a).

- [`os\u64_to_str`](../../docs/core_catalog/bindings/os.lm2#L1921)

  **Форма вызова:**

  ```lm2
  os\gb\u64_to_str(value := input_value; string := input_string; base := input_base)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1393](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1393)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_fd31bd3085212627).

- [`os\ucs2_to_utf8`](../../docs/core_catalog/bindings/os.lm2#L2228)

  **Форма вызова:**

  ```lm2
  os\gb\ucs2_to_utf8(buffer := input_buffer; len := input_len; str := input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1408](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1408)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_e830254c2dc3628b).

- [`os\ucs2_to_utf8_buf`](../../docs/core_catalog/bindings/os.lm2#L1669)

  **Форма вызова:**

  ```lm2
  os\gb\ucs2_to_utf8_buf(str := input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1410](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1410)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_17c6a93c9c3793df).

- [`os\strcasecmp`](../../docs/core_catalog/bindings/os.lm2#L96)

  Пара прототипов function на случай, если на какой-то платформе их нет.

  **Форма вызова:**

  ```lm2
  os\apr\strcasecmp(a := input_a; b := input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_cpystrn.c:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/strings/apr_cpystrn.c#L246) · [apr_general.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_bb9748c98bd1db26).

- [`os\strncasecmp`](../../docs/core_catalog/bindings/os.lm2#L151)

  **Форма вызова:**

  ```lm2
  os\apr\strncasecmp(a := input_a; b := input_b; n := input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_general.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L133)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2fdef6af28758033).

<a id="example-capi_c74dca6e262e96e0"></a>
#### Шаблон вызова: `os\char_to_lower`

Преобразование ASCII-буквы A в код строчной буквы.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        char: c
        return: char
        run:
            return: os\char_to_lower(c := c)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `c` | `65` — The native char value 65, ASCII A. |

Условия этого примера:

- This fixture uses the ASCII execution character set of the supported build profile.

Проверка ожидает нативный результат: `97`.

[Пример LMX](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2#L47) · [Проверка LMX](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2#L60)

Статус исполнения проверок: `NOT_RUN`.

### Выделение и изменение размера

Выделение задаёт размер блока; изменение размера учитывает допустимый способ сохранения его содержимого.

| Аргументы | Назначение и применение |
| --- | --- |
| `s`, `arena`, `tmp_mem` | Scratch memory или `arena` выбирает источник временной памяти; begin возвращает checkpoint `tmp_mem`, end освобождает созданное после него. |
| `allocator_data`, `type`, `size`, `alignment`, `old_memory`, `old_size`, `flags` | Allocator callback получает тип операции, размер и выравнивание в байтах и прежний участок для resize. |
| `addr`, `vm`, `ptr` | `vm` alloc/free получает желаемый адрес/описание отображения; scratch is_in_use проверяет принадлежность `ptr` активной scratch allocation. |

- [`os\scratch_allocator`](../../docs/core_catalog/bindings/os.lm2#L2364)

  type распределения: выделить, бесплатно, free_all, изменить размер.

  **Форма вызова:**

  ```lm2
  os\gb\scratch_allocator(s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1287](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1287) · [gb.h:1288](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1288)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_9ae8f54c876bbf9a).

- [`os\scratch_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L1943)

  **Форма вызова:**

  ```lm2
  os\gb\scratch_allocator_proc(allocator_data := input_allocator_data; type := input_type; size := input_size; alignment := input_alignment; old_memory := input_old_memory; old_size := input_old_size; flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1289](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1289)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_816fd9b4a53d7376).

- [`os\scratch_memory_is_in_use`](../../docs/core_catalog/bindings/os.lm2#L2189)

  **Форма вызова:**

  ```lm2
  os\gb\scratch_memory_is_in_use(s := input_s; ptr := input_ptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1284](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1284)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_32dfc451a0b98b17).

- [`os\temp_arena_memory_begin`](../../docs/core_catalog/bindings/os.lm2#L2305)

  **Форма вызова:**

  ```lm2
  os\gb\temp_arena_memory_begin(arena := input_arena)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1187](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1187)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_f14fc4a2feff298c).

- [`os\temp_arena_memory_end`](../../docs/core_catalog/bindings/os.lm2#L1580)

  **Форма вызова:**

  ```lm2
  os\gb\temp_arena_memory_end(tmp_mem := input_tmp_mem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1188](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1188)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_10f36c3774c9eb99).

- [`os\vm_alloc`](../../docs/core_catalog/bindings/os.lm2#L1955)

  **Форма вызова:**

  ```lm2
  os\gb\vm_alloc(addr := input_addr; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1069](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1069)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_afb4501447584fdf).

- [`os\vm_free`](../../docs/core_catalog/bindings/os.lm2#L1600)

  **Форма вызова:**

  ```lm2
  os\gb\vm_free(vm := input_vm)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1070](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1070)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_f2960eb1fea78028).

### Платформа и возможности процессора

Запросы возвращают свойства текущей платформы, устройств и доступных наборов инструкций.

| Аргументы | Назначение и применение |
| --- | --- |
| `width`, `height`, `bits_per_pixel` | Размеры в пикселях и число битов на пиксель формируют значение gbVideoMode. |
| `mode` | Готовое gbVideoMode передаётся проверке доступности выбранного режима. |

- [`os\video_mode`](../../docs/core_catalog/bindings/os.lm2#L1619)

  **Форма вызова:**

  ```lm2
  os\gb\video_mode(width := input_width; height := input_height; bits_per_pixel := input_bits_per_pixel)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:2495](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2495)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_d43d557636583d92).

- [`os\video_mode_is_valid`](../../docs/core_catalog/bindings/os.lm2#L1590)

  **Форма вызова:**

  ```lm2
  os\gb\video_mode_is_valid(mode := input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:2496](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2496)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_c9110a952cdb67a9).

[Все группы операторов](../operators.ru.md)
