# Операционная система

Операционная система — библиотеки Apache APR, Apache APR-util, gb и SDL 3.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `os`.

Системные операции дают доступ к процессам, окружению, платформе и общим ресурсам приложения. Выбирайте раздел по ресурсу: загрузка модуля, запуск процесса, журналирование и время имеют собственный порядок подготовки и завершения.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) | Память, строки, контейнеры, файлы и системные службы. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`os\SDL_AppEvent`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43534) — Задать реализуемую приложением точку обработки событий для `SDL_MAIN_USE_CALLBACKS`.
- [`os\SDL_AppInit`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43547) — Задать реализуемую приложением начальную точку входа для `SDL_MAIN_USE_CALLBACKS`.
- [`os\SDL_AppIterate`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43561) — Задать реализуемую приложением точку выполнения итерации для `SDL_MAIN_USE_CALLBACKS`.
- [`os\SDL_AppQuit`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43573) — Задать реализуемую приложением точку завершения для `SDL_MAIN_USE_CALLBACKS`.
- [`os\SDL_EnterAppMainCallbacks`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45738) — Предоставить SDL точку входа для `SDL_MAIN_USE_CALLBACKS`.
- [`os\SDL_IsMainThread`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51379)
- [`os\SDL_RegisterApp`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52907) — Зарегистрировать класс окон Win32 для SDL.
- [`os\SDL_RunApp`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53734) — Запустить приложение SDL через `mainFunction`, при необходимости выполнив до вызова инициализацию для платформы, а после возврата — очистку.
- [`os\SDL_RunOnMainThread`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53763) — Вызвать функцию в главном потоке при обработке событий.
- [`os\SDL_SetMainReady`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41846) — Подготовить инициализацию через `SDL_Init()`, когда точкой входа служит не `SDL_main()`.
- [`os\SDL_UnregisterApp`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41864) — Отменить регистрацию класса окон Win32, выполненную через `SDL_RegisterApp`.
- [`os\SDL_main`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57820) — Задать реализуемую приложением функцию входа в программу.

### Окружение и свойства приложения

Именованные параметры хранят значения окружения, настройки и свойства приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `env`, `populated` | SDL environment хранит набор переменных; `populated` выбирает копирование текущего process environment при создании. |
| `name`, `envvar`, `value`, `overwrite` | Имя выбирает переменную; setter записывает `value`, `overwrite` разрешает замену. APR env_get записывает найденное значение через выходной `value`. |
| `pool` | APR `pool` владеет возвращённой копией строкового значения. |

- [`os\SDL_CreateEnvironment`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44612) — Создать набор переменных окружения.
- [`os\SDL_DestroyEnvironment`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45270) — Уничтожить набор переменных окружения.
- [`os\SDL_GetEnvironment`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47186) — Получить окружение процесса.
- [`os\SDL_GetEnvironmentVariable`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47197) — Получить значение переменной окружения.
- [`os\SDL_GetEnvironmentVariables`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47210) — Получить все переменные окружения.
- [`os\SDL_SetEnvironmentVariable`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54250) — Задать значение переменной окружения.
- [`os\SDL_UnsetEnvironmentVariable`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56517) — Удалить переменную окружения.
- [`os\SDL_getenv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57395) — Получить значение переменной окружения.
- [`os\SDL_getenv_unsafe`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57407) — Получить значение переменной окружения.
- [`os\SDL_setenv_unsafe`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58059) — Задать значение переменной окружения.
- [`os\SDL_unsetenv_unsafe`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58557) — Удалить переменную окружения.
- [`os\apr_env_delete`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6140) — Удалить переменную окружения.
- [`os\apr_env_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6153) — Получить значение переменной окружения.
- [`os\apr_env_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6167) — Задать значение переменной окружения.
- [`os\gb_set_env`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5377)
- [`os\gb_unset_env`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6217)

### Платформа и возможности процессора

Запросы возвращают свойства текущей платформы, устройств и доступных наборов инструкций.

Аргументов нет: `SDL_GDKSuspendComplete` сообщает системе о завершении подготовки к suspend; `SDL_GetAndroidJNIEnv` возвращает JNI environment текущего потока.

- [`os\SDL_GDKSuspendComplete`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41639) — Уведомить через callback приложения, что приостановку можно продолжить.
- [`os\SDL_GetAndroidJNIEnv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46343) — Получить окружение Java Native Interface текущего потока Android.

### Создание и завершение процессов

Процесс запускают с аргументами и окружением; отдельные методы читают его потоки и ожидают завершения.

| Аргументы | Назначение и применение |
| --- | --- |
| `ospmutex`, `pmutex`, `mech`, `cont`, `register_cleanup` | APR преобразует системный межпроцессный mutex и APR mutex; `mech` задаёт механизм, `cont` — pool, `register_cleanup` — регистрацию очистки. |
| `dll`, `proc_name` | GB `dll` handle и имя экспортируемой функции; результат — адрес найденной функции. |

- [`os\apr_os_proc_mutex_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8102) — Преобразовать mutex процессов из типа APR в тип ОС.
- [`os\apr_os_proc_mutex_get_ex`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8115) — Преобразовать mutex процессов из типа APR в тип ОС и получить используемый APR механизм.
- [`os\apr_os_proc_mutex_put`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8129) — Преобразовать mutex процессов из типа ОС в тип APR.
- [`os\apr_os_proc_mutex_put_ex`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8143) — Преобразовать mutex процессов из типа ОС в тип APR с указанным механизмом.
- [`os\gb_dll_proc_address`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3594)

### Побайтовые и низкоуровневые операции

Методы преобразуют значения, адреса и диапазоны памяти, используемые системными службами.

`code` — код завершения процесса, передаваемый `gb_exit`.

- [`os\gb_exit`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3655)

<a id="purpose-libraries"></a>
## Динамические модули

Модуль загружают, находят в нём именованный символ и удерживают загруженным на время использования найденного адреса.

| Аргументы | Назначение и применение |
| --- | --- |
| `handle`, `name`, `sofile`, `path`, `ctx`, `pool` | Load открывает dynamic module по пути; symbol lookup получает `handle` и имя export. `pool`/`ctx` владеет APR module. |
| `dso`, `res_handle`, `ressym`, `symname`, `aprdso`, `thedso` | Выходы получают module/symbol; get/put преобразует APR `dso` `handle` в native `handle` и обратно. |
| `buf`, `bufsize` | `dso_error` записывает текст ошибки в буфер указанной ёмкость в байтах. |

- [`os\SDL_LoadFunction`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51525) — Найти адрес функции по имени в разделяемом объекте.
- [`os\SDL_LoadObject`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51538) — Динамически загрузить разделяемый объект.
- [`os\SDL_UnloadObject`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56408) — Выгрузить разделяемый объект из памяти.
- [`os\apr_dso_error`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5990) — Получить дополнительные сведения об ошибке функции DSO.
- [`os\apr_dso_load`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6004) — Загрузить динамическую библиотеку DSO.
- [`os\apr_dso_sym`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6018) — Загрузить символ по дескриптору DSO.
- [`os\apr_dso_unload`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6032) — Закрыть динамически загруженную библиотеку DSO.
- [`os\apr_os_dso_handle_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7939) — Преобразовать дескриптор DSO из типа APR в тип ОС.
- [`os\apr_os_dso_handle_put`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7952) — Преобразовать дескриптор DSO из типа ОС в тип APR.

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

- [`os\SDL_GetAndroidActivity`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46288) — Получить Java-экземпляр класса Activity приложения Android.
- [`os\SDL_GetAndroidCachePath`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46299) — Получить путь к кешу данных приложения Android.
- [`os\SDL_GetAndroidExternalStoragePath`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46310) — Получить путь к внешнему хранилищу приложения Android.
- [`os\SDL_GetAndroidExternalStorageState`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46321) — Получить текущее состояние внешнего хранилища приложения Android.
- [`os\SDL_GetAndroidInternalStoragePath`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46332) — Получить путь к внутреннему хранилищу приложения Android.
- [`os\SDL_GetAndroidSDKVersion`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41654) — Получить уровень API Android текущего устройства.
- [`os\SDL_GetCPUCacheLineSize`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41660) — Определить размер строки кеша L1 процессора.
- [`os\SDL_GetDXGIOutputInfo`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46979) — Получить индексы адаптера и выхода DXGI для указанного дисплея.
- [`os\SDL_GetDirect3D9AdapterIndex`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47064) — Получить индекс адаптера D3D9 для указанного дисплея.
- [`os\SDL_GetGDKDefaultUser`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47287) — Получить ссылку на дескриптор пользователя GDK по умолчанию.
- [`os\SDL_GetGDKTaskQueue`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47299) — Получить ссылку на дескриптор глобальной очереди асинхронных задач GDK, при необходимости инициализировав её.
- [`os\SDL_GetPowerInfo`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49007) — Получить текущие сведения об электропитании.
- [`os\SDL_GetRevision`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49594) — Получить редакцию кода библиотеки SDL, с которой скомпонована программа.
- [`os\SDL_GetSIMDAlignment`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41737) — Получить выравнивание, необходимое системе для выделения памяти SIMD.
- [`os\SDL_GetSystemPageSize`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41743) — Получить размер страницы памяти.
- [`os\SDL_GetSystemRAM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41749) — Получить объём оперативной памяти системы.
- [`os\SDL_GetVersion`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41755) — Получить версию SDL, с которой скомпонована программа.
- [`os\SDL_HasARMSIMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50813) — Проверить поддержку ARM SIMD (ARMv6) процессором.
- [`os\SDL_HasAVX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50824) — Проверить поддержку AVX процессором.
- [`os\SDL_HasAVX2`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50835) — Проверить поддержку AVX2 процессором.
- [`os\SDL_HasAVX512F`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50846) — Проверить поддержку базового набора AVX-512F процессором.
- [`os\SDL_HasAltiVec`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50857) — Проверить поддержку AltiVec процессором.
- [`os\SDL_HasLASX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50961) — Проверить поддержку LASX (LOONGARCH SIMD) процессором.
- [`os\SDL_HasLSX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50972) — Проверить поддержку LSX (LOONGARCH SIMD) процессором.
- [`os\SDL_HasMMX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50983) — Проверить поддержку MMX процессором.
- [`os\SDL_HasNEON`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51005) — Проверить поддержку NEON (ARM SIMD) процессором.
- [`os\SDL_HasSSE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51066) — Проверить поддержку SSE процессором.
- [`os\SDL_HasSSE2`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51077) — Проверить поддержку SSE2 процессором.
- [`os\SDL_HasSSE3`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51088) — Проверить поддержку SSE3 процессором.
- [`os\SDL_HasSSE41`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51099) — Проверить поддержку SSE4.1 процессором.
- [`os\SDL_HasSSE42`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51110) — Проверить поддержку SSE4.2 процессором.
- [`os\SDL_RequestAndroidPermission`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53587) — Асинхронно запросить разрешения во время выполнения.
- [`os\SDL_SendAndroidBackButton`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41841) — Выполнить системное действие кнопки «Назад» Android.
- [`os\SDL_SendAndroidMessage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53912) — Отправить пользовательскую команду в `SDLActivity`.
- [`os\SDL_ShowAndroidToast`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55814) — Показать всплывающее уведомление Android.
- [`os\gb_platform_destroy`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4614)
- [`os\gb_platform_display`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4626)
- [`os\gb_platform_get_clipboard_text`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4638)
- [`os\gb_platform_has_clipboard_text`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4651)
- [`os\gb_platform_hide_window`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4663)
- [`os\gb_platform_init_with_opengl`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4675)
- [`os\gb_platform_init_with_software`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4695)
- [`os\gb_platform_make_opengl_context_current`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4711)
- [`os\gb_platform_set_clipboard_text`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4723)
- [`os\gb_platform_set_controller_vibration`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4736)
- [`os\gb_platform_set_mouse_position`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4751)
- [`os\gb_platform_set_window_position`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4765)
- [`os\gb_platform_set_window_title`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4779)
- [`os\gb_platform_show_cursor`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4793)
- [`os\gb_platform_show_window`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4806)
- [`os\gb_platform_toggle_borderless`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4818)
- [`os\gb_platform_toggle_fullscreen`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4830)
- [`os\gb_platform_update`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4843)

### Побайтовые и низкоуровневые операции

Методы преобразуют значения, адреса и диапазоны памяти, используемые системными службами.

| Аргументы | Назначение и применение |
| --- | --- |
| `threadID`, `priority`, `sdlPriority`, `schedPolicy` | Linux thread ID выбирает поток; `priority`/policy задаёт native scheduler, `sdlPriority` — приоритет SDL для соответствующей функции. |
| `callback`, `userdata`, `window`, `interval`, `callbackParam`, `enabled` | Платформенные hooks получают `callback` и пользовательскими данными; iOS animation `callback` связан с `window` и интервалом кадров. `enabled` управляет iOS event pump. |
| `pvsn`, `x` | APR version записывает версию в `pvsn`; `gb_is_power_of_two` проверяет целое `x`. |

- [`os\SDL_GetSandbox`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49605) — Получить сведения о среде песочницы приложения, если она есть.
- [`os\SDL_IsChromebook`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51321) — Проверить, работает ли приложение на Chromebook.
- [`os\SDL_IsDeXMode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51332) — Проверить, работает ли приложение на док-станции Samsung DeX.
- [`os\SDL_IsTV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51401) — Проверить, является ли текущее устройство телевизором.
- [`os\SDL_IsTablet`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51412) — Проверить, является ли текущее устройство планшетом.
- [`os\SDL_SetLinuxThreadPriority`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54715) — Задать значение UNIX `nice` для потока.
- [`os\SDL_SetLinuxThreadPriorityAndPolicy`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54728) — Задать приоритет планирования потока, отличный от уровня `nice`, и политику планирования.
- [`os\SDL_SetWindowsMessageHook`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55737) — Задать callback для каждого сообщения Windows, вызываемый перед `TranslateMessage()`.
- [`os\SDL_SetX11EventHook`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55750) — Задать callback для каждого события X11.
- [`os\SDL_SetiOSAnimationCallback`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55763)
- [`os\SDL_SetiOSEventPump`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55778) — Включить или выключить обработку очереди событий SDL в Apple iOS.
- [`os\apr_version`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12477)
- [`os\apu_version`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L7198)
- [`os\gb_is_power_of_two`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4282)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

`flags` — битовая маска SDL_INIT_*; выбранные подсистемы инициализируются или завершаются.

- [`os\SDL_InitSubSystem`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51257) — Инициализировать библиотеку SDL.
- [`os\SDL_QuitSubSystem`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52528) — Завершить работу указанных подсистем SDL.

### Цикл жизни приложения

Точки входа и уведомления связывают запуск приложения, обработку событий и завершение.

Аргументов нет: каждая функция сообщает SDL о названном в её имени событии жизненного цикла приложения.

- [`os\SDL_OnApplicationDidChangeStatusBarOrientation`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41776) — Сообщить об `onApplicationDidChangeStatusBarOrientation` из приложения iOS с внешней обработкой событий.
- [`os\SDL_OnApplicationDidEnterBackground`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41781) — Сообщить об `onApplicationDidEnterBackground` из приложения iOS с внешней обработкой событий.
- [`os\SDL_OnApplicationDidEnterForeground`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41786) — Сообщить об `onApplicationDidBecomeActive` из приложения iOS с внешней обработкой событий.
- [`os\SDL_OnApplicationDidReceiveMemoryWarning`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41791) — Сообщить об `onApplicationDidReceiveMemoryWarning` из приложения iOS с внешней обработкой событий.
- [`os\SDL_OnApplicationWillEnterBackground`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41796) — Сообщить об `onApplicationWillResignActive` из приложения iOS с внешней обработкой событий.
- [`os\SDL_OnApplicationWillEnterForeground`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41801) — Сообщить об `onApplicationWillEnterForeground` из приложения iOS с внешней обработкой событий.
- [`os\SDL_OnApplicationWillTerminate`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41806) — Сообщить об `onApplicationWillTerminate` из приложения iOS с внешней обработкой событий.

### Символы, строки и преобразования

Вспомогательные функции сравнивают и преобразуют текстовые значения.

Аргументов нет: результат — строка версии APR или APR-util.

- [`os\apr_version_string`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12489)
- [`os\apu_version_string`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L7210)

<a id="purpose-timing"></a>
## Время, задержки и планирование

Эти функции работают со временем и ожиданием; единицы и вид часов задаются контрактом конкретного метода.

| Аргументы | Назначение и применение |
| --- | --- |
| `name`, `value`, `priority` | SDL hint получает имя, значение и приоритет замены. |
| `ostime`, `aprtime`, `cont` | APR native-time get/put преобразует системное время и время APR; `cont` владеет созданным представлением. |
| `ms` | `gb_sleep_ms` задаёт задержку в миллисекундах; yield и utc_time_now вызываются без аргументов. |

- [`os\SDL_SetHintWithPriority`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54573) — Задать `hint` с указанным приоритетом.
- [`os\apr_os_exp_time_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7966) — Получить календарные компоненты времени в формате платформы.
- [`os\apr_os_exp_time_put`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7979) — Преобразовать календарные компоненты времени в формат APR.
- [`os\apr_os_imp_time_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8034) — Получить числовое значение времени в формате платформы.
- [`os\apr_os_imp_time_put`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8047) — Преобразовать числовое значение времени в формат APR.
- [`os\gb_sleep_ms`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5415)
- [`os\gb_utc_time_now`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6229)
- [`os\gb_yield`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6457)
- [`os\gb_yield_thread`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6468)

<a id="purpose-hooks"></a>
## Сигналы, события и callback

Обработчик связывают с событием или изменением параметра и снимают регистрацию, когда его данные больше не доступны.

| Аргументы | Назначение и применение |
| --- | --- |
| `name`, `value`, `default_value`, `callback`, `userdata` | SDL hint выбирается по имени; `callback` получает изменения с пользовательскими данными, `default_value` используется при boolean lookup. |
| `fmt`, `varargs`, `ap`, `statcode`, `buf`, `bufsize` | SetError форматирует текст ошибки; `apr_strerror` преобразует `statcode` в строку с заданной ёмкость в байтах. |
| `szName`, `szHookName`, `pfn`, `nOrder`, `aszPre`, `aszSucc`, `aHooks` | APR hooks регистрируются по имени с функцией, порядком и зависимостями before/after; `aHooks` задаёт сортируемый набор. |

- [`os\SDL_AddHintCallback`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43464) — Добавить функцию наблюдения за указанным `hint`.
- [`os\SDL_GetHint`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48086) — Получить значение `hint`.
- [`os\SDL_GetHintBoolean`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48098) — Получить булево значение параметра `hint`.
- [`os\SDL_RemoveHintCallback`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53087) — Удалить функцию наблюдения за указанным `hint`.
- [`os\SDL_ResetHint`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53601) — Сбросить `hint` к значению по умолчанию.
- [`os\SDL_ResetHints`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41826) — Сбросить все `hint` к значениям по умолчанию.
- [`os\SDL_SetError`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54265) — Задать сообщение об ошибке SDL для текущего потока.
- [`os\SDL_SetErrorV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54278) — Задать сообщение об ошибке SDL для текущего потока.
- [`os\SDL_SetHint`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54560) — Задать `hint` с обычным приоритетом.
- [`os\apr_hook_debug_show`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4783) — Вывести все сведения о текущем обработчике.
- [`os\apr_hook_deregister_all`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4797) — Удалить все зарегистрированные функции.
- [`os\apr_hook_sort_all`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4808) — Упорядочить все функции, зарегистрированные для указанного обработчика.
- [`os\apr_hook_sort_register`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4819) — Зарегистрировать обработчик для последующего упорядочивания.
- [`os\apr_optional_hook_add`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5497)
- [`os\apr_optional_hook_get`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5513)
- [`os\apr_strerror`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11336)

<a id="purpose-initialization"></a>
## Инициализация и завершение

Подготовка создаёт общие ресурсы приложения; завершение освобождает их после остановки использующих их операций.

### Окружение и свойства приложения

Именованные параметры хранят значения окружения, настройки и свойства приложения.

`appname`, `appversion`, `appidentifier` задают основные metadata приложения. Для отдельного свойства `name` выбирает ключ, `value` задаёт значение; операция чтения возвращает сохранённую строку.

- [`os\SDL_GetAppMetadataProperty`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46354) — Получить метаданные приложения.
- [`os\SDL_SetAppMetadata`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53969) — Задать основные метаданные приложения.
- [`os\SDL_SetAppMetadataProperty`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53983) — Задать метаданные приложения набором свойств.

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

| Аргументы | Назначение и применение |
| --- | --- |
| `flags`, `argc`, `argv`, `env` | SDL `flags` выбирает подсистемы; APR app init получает `argv`/environment и обновляет параметры согласно платформенному startup. |
| `a`, `core`, `thread` | GB affinity `a` хранит топологию CPU; `core`/`thread` выбирает доступный аппаратный поток для привязки. |

- [`os\SDL_Init`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51233) — Инициализировать библиотеку SDL.
- [`os\SDL_Quit`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41816) — Завершить работу всех инициализированных подсистем.
- [`os\SDL_WasInit`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56930) — Получить маску указанных подсистем, которые сейчас инициализированы.
- [`os\apr_app_initialize`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5157) — Подготовить нормализованные `argc`, `argv` и при необходимости `env` с учётом особенностей платформы: служб Win32, кодовых страниц и сигналов.
- [`os\apr_initialize`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7658) — Инициализировать внутренние структуры данных APR.
- [`os\apr_terminate`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11719) — Освободить внутренние структуры APR, которые не освобождаются автоматически. После работы с APR нужно вызвать `apr_terminate` по одному разу на каждый вызов `apr_initialize()` или `apr_app_initialize()`.
- [`os\apr_terminate2`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11730) — Освободить внутренние структуры APR, которые не освобождаются автоматически, как в `apr_terminate()`; после работы с APR нужно вызвать `apr_terminate()` или `apr_terminate2`.
- [`os\gb_affinity_init`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2680)
- [`os\gb_affinity_set`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2692)
- [`os\gb_affinity_thread_count_for_core`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2706)

### Каталоги LDAP

Контекст и параметры LDAP подготавливают соединение и разбор адреса службы каталогов.

| Аргументы | Назначение и применение |
| --- | --- |
| `pool`, `ldap` | APR `pool` и соединение `ldap`. `init` записывает новое соединение через `ldap`; get/set-`option` читают существующий дескриптор. |
| `hostname`, `portno`, `secure` | Сервер, номер порта и режим защиты `APR_LDAP_*`. |
| `option`, `invalue`, `outvalue` | Номер настройки; set читает `invalue`, get записывает `outvalue`. Тип значения определяется настройкой. |
| `cert_auth_file`, `cert_file_type` | Файл доверенного CA и тип/формат сертификата для настройки TLS. |
| `result_err` | Выходное описание результата или ошибки, выделяемое из `pool`. |

- [`os\apr_ldap_get_option`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4832) — Получить параметр LDAP в APR.
- [`os\apr_ldap_info`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4848) — Получить сведения о LDAP в APR.
- [`os\apr_ldap_init`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4861) — Инициализировать LDAP в APR.
- [`os\apr_ldap_rebind_init`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4929) — Инициализировать блокировку повторной привязки LDAP в APR.
- [`os\apr_ldap_set_option`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4953) — Задать параметр LDAP в APR.
- [`os\apr_ldap_ssl_deinit`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4969) — Завершить работу SSL для LDAP в APR.
- [`os\apr_ldap_ssl_init`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4980)

### Упорядоченное хранение и поиск

Skip list хранит элементы в заданном порядке сравнения и поддерживает поиск, вставку и удаление.

| Аргументы | Назначение и применение |
| --- | --- |
| `sl`, `p`, `to` | `sl` — skiplist; init создаёт её в pool `p`, preheight задаётся целым `to`. |
| `XXX1`, `XXX2`, `myfree` | `XXX1`/`XXX2` — comparator-функции APR для порядка элементов и поиска; `myfree` вызывается для освобождаемого элемента. |

- [`os\apr_skiplist_destroy`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10474) — Удалить каждый элемент списка с пропусками.
- [`os\apr_skiplist_init`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10565) — Создать новый список с пропусками.
- [`os\apr_skiplist_set_compare`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10795) — Задать функции сравнения для поиска в списке с пропусками.
- [`os\apr_skiplist_set_preheight`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10809) — Задать максимальную высоту списка с пропусками.

### Символы, строки и преобразования

Вспомогательные функции сравнивают и преобразуют текстовые значения.

`a` — gbAffinity, ресурсы которого освобождает `gb_affinity_destroy`.

- [`os\gb_affinity_destroy`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2668)

### Побайтовые и низкоуровневые операции

Методы преобразуют значения, адреса и диапазоны памяти, используемые системными службами.

`mask` — 64-битное целое; результат — количество единичных битов.

- [`os\gb_count_set_bits`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3516)

### Выделение и изменение размера

Выделение задаёт размер блока; изменение размера учитывает допустимый способ сохранения его содержимого.

`s` — gbScratchMemory; `start` и `size` задают внешнюю область памяти и её длину в байтах для scratch allocator.

- [`os\gb_scratch_memory_init`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5289)

### Платформа и возможности процессора

Запросы возвращают свойства текущей платформы, устройств и доступных наборов инструкций.

`modes` — выходной массив gbVideoMode, `max_mode_count` — его ёмкость в элементах. `get_fullscreen_modes` возвращает число записанных режимов; get_desktop вызывается без аргументов и возвращает текущий режим.

- [`os\gb_video_mode_get_desktop`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6345)
- [`os\gb_video_mode_get_fullscreen_modes`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6356)

<a id="purpose-support"></a>
## Системные вспомогательные операции

Дополнительные семейства обслуживают журнал, окружение и преобразования значений.

### Журнал и сообщения об ошибках

Категория и приоритет определяют запись журнала; сообщение об ошибке описывает последний отказ операции.

| Аргументы | Назначение и применение |
| --- | --- |
| `category`, `priority`, `fmt`, `varargs`, `ap` | Log получает категорию, уровень и строку формата с аргументами; SetLogPriority задаёт фильтр сообщений категории. |
| `prefix`, `callback`, `userdata` | `prefix` задаёт строку уровня; `callback`/`userdata` устанавливает либо получает функцию вывода журнала. |

- [`os\SDL_Log`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51744) — Записать сообщение с категорией `SDL_LOG_CATEGORY_APPLICATION` и приоритетом `SDL_LOG_PRIORITY_INFO`.
- [`os\SDL_LogCritical`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51757) — Записать сообщение с приоритетом `SDL_LOG_PRIORITY_CRITICAL`.
- [`os\SDL_LogDebug`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51771) — Записать сообщение с приоритетом `SDL_LOG_PRIORITY_DEBUG`.
- [`os\SDL_LogInfo`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51799) — Записать сообщение с приоритетом `SDL_LOG_PRIORITY_INFO`.
- [`os\SDL_LogMessage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51813) — Записать сообщение с указанными категорией и приоритетом.
- [`os\SDL_LogMessageV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51828) — Записать сообщение с указанными категорией и приоритетом.
- [`os\SDL_LogTrace`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51843) — Записать сообщение с приоритетом `SDL_LOG_PRIORITY_TRACE`.
- [`os\SDL_LogVerbose`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51857) — Записать сообщение с приоритетом `SDL_LOG_PRIORITY_VERBOSE`.
- [`os\SDL_LogWarn`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51871) — Записать сообщение с приоритетом `SDL_LOG_PRIORITY_WARN`.
- [`os\SDL_GetNumLogicalCPUCores`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41719) — Получить число доступных логических ядер процессора.
- [`os\SDL_GetLogPriority`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48630) — Получить приоритет указанной категории журнала.
- [`os\SDL_SetLogPriority`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54767) — Задать приоритет указанной категории журнала.
- [`os\SDL_SetLogPriorityPrefix`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54780) — Задать префикс сообщений журнала указанного приоритета.
- [`os\SDL_ClearError`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44122) — Очистить предыдущее сообщение об ошибке этого потока.
- [`os\SDL_GetError`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47222) — Получить сообщение о последней ошибке текущего потока.
- [`os\SDL_LogError`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51785) — Записать сообщение с приоритетом `SDL_LOG_PRIORITY_ERROR`.
- [`os\SDL_OutOfMemory`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52240) — Установить ошибку выделения памяти.
- [`os\SDL_GetDefaultLogOutputFunction`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47028) — Получить функцию вывода журнала по умолчанию.
- [`os\SDL_GetLogOutputFunction`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48617) — Получить текущую функцию вывода журнала.
- [`os\SDL_ResetLogPriorities`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41836) — Сбросить все приоритеты к значениям по умолчанию.
- [`os\SDL_SetLogOutputFunction`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54742) — Заменить функцию вывода журнала по умолчанию своей функцией.
- [`os\SDL_SetLogPriorities`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54755) — Задать приоритет всех категорий журнала.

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

- [`os\apr_dynamic_fn_register`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4758)
- [`os\apr_dynamic_fn_retrieve`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4771)
- [`os\apr_generate_random_bytes`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7168)
- [`os\gb_align_forward`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2719)
- [`os\gb_assert_handler`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2963)
- [`os\gb_binary_search`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3364)
- [`os\gb_default_resize_align`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3554)
- [`os\gb_dll_load`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3582)
- [`os\gb_dll_unload`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3607)
- [`os\gb_endian_swap16`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3619)
- [`os\gb_endian_swap32`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3631)
- [`os\gb_endian_swap64`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3643)
- [`os\gb_key_state_update`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4294)
- [`os\gb_lfence`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4307)
- [`os\gb_mfence`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4416)
- [`os\gb_pointer_add`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4855)
- [`os\gb_pointer_add_const`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4868)
- [`os\gb_pointer_diff`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4881)
- [`os\gb_pointer_sub`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4894)
- [`os\gb_pointer_sub_const`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4907)
- [`os\gb_rdtsc`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5203)
- [`os\gb_reverse`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5245)
- [`os\gb_sfence`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5390)
- [`os\gb_shuffle`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5401)
- [`os\gb_vm_purge`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6431)
- [`os\gb_vm_trim`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6443)
- [`os\gb_zero_size`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6479)
- [`os\memchr`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12544)

### Пользователи и группы

Идентификаторы и имена пользователя или группы преобразуются через сведения операционной системы.

| Аргументы | Назначение и применение |
| --- | --- |
| `userid`, `groupid`, `username`, `groupname` | Идентификаторы и имена пользователя/группы. `*_get` ищет ID по имени, `*_name_get` возвращает имя по ID; `uid_current` выдаёт текущие user ID и group ID. |
| `dirname`, `p` | `dirname` получает домашний каталог указанного пользователя; выходные строки выделяются из APR pool `p`. |
| `left`, `right` | Два идентификатора одного вида для сравнения. |

- [`os\apr_gid_compare`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7267)
- [`os\apr_gid_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7280) — Получить `groupid` по имени группы.
- [`os\apr_gid_name_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7294) — Получить имя группы по `groupid`.
- [`os\apr_uid_compare`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12358)
- [`os\apr_uid_current`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12371) — Получить `userid` и `groupid` вызывающего процесса.
- [`os\apr_uid_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12385) — Получить `userid` и `groupid` по имени пользователя.
- [`os\apr_uid_homepath_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12400) — Получить домашний каталог указанного пользователя.
- [`os\apr_uid_name_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12414) — Получить имя пользователя по `userid`.

### Каталоги LDAP

Контекст и параметры LDAP подготавливают соединение и разбор адреса службы каталогов.

| Аргументы | Назначение и применение |
| --- | --- |
| `url`, `url_in`, `ludpp` | Входной LDAP `url`; функции parse записывают разобранное описание через `ludpp`. |
| `ld`, `bindDN`, `bindPW` | Соединение LDAP и имя/пароль для повторного подключения при переходе по referral. |
| `pool`, `result_err` | APR `pool` для создаваемых данных и выходное описание результата/ошибки. |

- [`os\apr_ldap_is_ldap_url`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4878) — Проверить, является ли URL адресом LDAP: `ldap://`.
- [`os\apr_ldap_is_ldapi_url`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4890) — Проверить, является ли URL адресом LDAP через сокет: `ldapi://`.
- [`os\apr_ldap_is_ldaps_url`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4902) — Проверить, является ли URL адресом LDAP через SSL: `ldaps://`.
- [`os\apr_ldap_rebind_add`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4914) — Добавить запись повторной привязки LDAP через `rebind_add` в APR.
- [`os\apr_ldap_rebind_remove`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4941) — Удалить запись повторной привязки LDAP через `rebind_remove` в APR.
- [`os\apr_ldap_url_parse`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4995) — Разобрать URL LDAP.
- [`os\apr_ldap_url_parse_ext`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5010) — Разобрать URL LDAP.

### Платформенные дескрипторы

Преобразования связывают переносимое представление ресурса с его платформенным дескриптором.

| Аргументы | Назначение и применение |
| --- | --- |
| `thedir`, `dir`, `thefile`, `file`, `thesock`, `sock`, `apr_sock`, `os_sock_info` | APR get/put преобразует `file`/directory/socket handles между APR и операционной системы. Make получает описание native socket. |
| `ospmutex`, `pmutex`, `osshm`, `shm`, `thethd`, `thd`, `thekey`, `key` | Аналогичные пары представляют process mutex, shared memory, thread и thread-local `key`. |
| `pool`, `cont`, `flags`, `register_cleanup` | `pool` владеет обёрткой; `flags` задаёт `file` режим, `register_cleanup` — очистку при завершении `pool`. |
| `tid1`, `tid2`, `uuid_data` | `thread_equal` сравнивает два системных ID потока; `uuid_data` принимает 16-байтовый UUID. |

- [`os\apr_os_default_encoding`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7900) — Получить имя системной кодировки по умолчанию.
- [`os\apr_os_dir_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7912) — Преобразовать каталог из типа APR в тип ОС.
- [`os\apr_os_dir_put`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7925) — Преобразовать каталог из типа ОС в тип APR.
- [`os\apr_os_file_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7993) — Преобразовать файл из типа APR в тип ОС.
- [`os\apr_os_file_put`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8006)
- [`os\apr_os_global_mutex_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8021)
- [`os\apr_os_locale_encoding`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8061) — Получить имя кодировки текущей локали.
- [`os\apr_os_pipe_put`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8073) — Преобразовать файл из типа ОС в тип APR.
- [`os\apr_os_pipe_put_ex`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8087) — Преобразовать файл из типа ОС в тип APR.
- [`os\apr_os_shm_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8159) — Преобразовать общую память из типа APR в тип ОС.
- [`os\apr_os_shm_put`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8172) — Преобразовать общую память из типа ОС в тип APR.
- [`os\apr_os_sock_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8186) — Преобразовать сокет из типа APR в тип ОС.
- [`os\apr_os_sock_make`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8199) — Создать сокет из существующего дескриптора, локального и удалённого адресов.
- [`os\apr_os_sock_put`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8213) — Преобразовать сокет из типа ОС в тип APR.
- [`os\apr_os_thread_current`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8227) — Получить идентификатор потока.
- [`os\apr_os_thread_equal`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8238) — Сравнить два идентификатора потоков.
- [`os\apr_os_thread_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8251) — Преобразовать поток из типа APR в тип ОС.
- [`os\apr_os_thread_put`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8264) — Преобразовать поток из типа ОС в тип APR.
- [`os\apr_os_threadkey_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8278)
- [`os\apr_os_threadkey_put`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8291)
- [`os\apr_os_uuid_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8305)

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

- [`os\apr_skiplist_add`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10420) — Добавить элемент в список с пропусками с текущей функцией сравнения, разрешая дубликаты.
- [`os\apr_skiplist_add_compare`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10433) — Добавить элемент в список с пропусками с указанной функцией сравнения, разрешая дубликаты.
- [`os\apr_skiplist_add_index`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10447) — Задать функции сравнения для индексации и перестроить индекс.
- [`os\apr_skiplist_alloc`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10461) — Выделить память тем же способом, что и список с пропусками.
- [`os\apr_skiplist_element`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10487)
- [`os\apr_skiplist_find`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10499)
- [`os\apr_skiplist_find_compare`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10513)
- [`os\apr_skiplist_free`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10528) — Освободить память тем же способом, что и список с пропусками.
- [`os\apr_skiplist_getlist`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10541)
- [`os\apr_skiplist_height`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10553)
- [`os\apr_skiplist_insert`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10578) — Вставить элемент в список с пропусками с текущей функцией сравнения, если такого элемента ещё нет.
- [`os\apr_skiplist_insert_compare`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10591) — Вставить элемент в список с пропусками с указанной функцией сравнения, если такого элемента ещё нет.
- [`os\apr_skiplist_last`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10605)
- [`os\apr_skiplist_last_compare`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10619)
- [`os\apr_skiplist_merge`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10634) — Объединить два списка с пропусками.
- [`os\apr_skiplist_next`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10647)
- [`os\apr_skiplist_peek`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10660)
- [`os\apr_skiplist_pop`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10672)
- [`os\apr_skiplist_preheight`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10685)
- [`os\apr_skiplist_previous`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10697)
- [`os\apr_skiplist_remove`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10710)
- [`os\apr_skiplist_remove_all`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10724) — Удалить все элементы списка с пропусками.
- [`os\apr_skiplist_remove_compare`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10737)
- [`os\apr_skiplist_remove_node`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10752) — Удалить узел из списка с пропусками.
- [`os\apr_skiplist_replace`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10766) — Добавить элемент в список с пропусками с текущей функцией сравнения, удаляя существующие дубликаты.
- [`os\apr_skiplist_replace_compare`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10780) — Добавить элемент в список с пропусками с указанной функцией сравнения, удаляя существующие дубликаты.
- [`os\apr_skiplist_size`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10822)

### Символы, строки и преобразования

Вспомогательные функции сравнивают и преобразуют текстовые значения.

| Аргументы | Назначение и применение |
| --- | --- |
| `str`, `string`, `c`, `value`, `base` | Character helpers получают код символа; first/last occurrence ищет `c` в `str`. Integer-to-`string` получает число и систему счисления `base`. |
| `buffer`, `len` | UCS-2 → UTF-8 пишет `buffer` с заданной ёмкость в байтах `len`. |
| `a`, `b`, `n` | Case-insensitive compare получает две строки; `n` ограничивает сравнение первыми `n` байтами. |

- [`os\gb_char_first_occurence`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3406)
- [`os\gb_char_is_alpha`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3419)
- [`os\gb_char_is_alphanumeric`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3431)
- [`os\gb_char_is_digit`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3443)
- [`os\gb_char_is_hex_digit`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3455)
- [`os\gb_char_is_space`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3467)
- [`os\gb_char_last_occurence`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3479)
- [`os\gb_char_to_lower`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3492)
- [`os\gb_char_to_upper`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3504)
- [`os\gb_digit_to_int`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3570)
- [`os\gb_hex_digit_to_int`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4216)
- [`os\gb_i64_to_str`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4228)
- [`os\gb_u64_to_str`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6177)
- [`os\gb_ucs2_to_utf8`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6191)
- [`os\gb_ucs2_to_utf8_buf`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6205)
- [`os\strcasecmp`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12558)
- [`os\strncasecmp`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12571)

<a id="example-capi_c74dca6e262e96e0"></a>
#### Пример: `os\gb_char_to_lower`

Преобразование ASCII-буквы A в код строчной буквы.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_bundles_extra_gb\capi_c74dca6e262e96e0(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `c` | `65` — Нативное значение `char` 65, ASCII `A`. |

Условия примера:

- Пример использует исполняемый набор символов ASCII поддерживаемого профиля сборки.

В проверке примера ожидается: `97`.

[Пример на LMX](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx#L45) · [Тест на LMX](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx#L62)


### Выделение и изменение размера

Выделение задаёт размер блока; изменение размера учитывает допустимый способ сохранения его содержимого.

| Аргументы | Назначение и применение |
| --- | --- |
| `s`, `arena`, `tmp_mem` | Scratch memory или `arena` выбирает источник временной памяти; begin возвращает checkpoint `tmp_mem`, end освобождает созданное после него. |
| `allocator_data`, `type`, `size`, `alignment`, `old_memory`, `old_size`, `flags` | Allocator callback получает тип операции, размер и выравнивание в байтах и прежний участок для resize. |
| `addr`, `vm`, `ptr` | `vm` alloc/free получает желаемый адрес/описание отображения; scratch is_in_use проверяет принадлежность `ptr` активной scratch allocation. |

- [`os\gb_scratch_allocator`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5259)
- [`os\gb_scratch_allocator_proc`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5271)
- [`os\gb_scratch_memory_is_in_use`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5303)
- [`os\gb_temp_arena_memory_begin`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6041)
- [`os\gb_temp_arena_memory_end`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6053)
- [`os\gb_vm_alloc`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6406)
- [`os\gb_vm_free`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6419)

### Платформа и возможности процессора

Запросы возвращают свойства текущей платформы, устройств и доступных наборов инструкций.

| Аргументы | Назначение и применение |
| --- | --- |
| `width`, `height`, `bits_per_pixel` | Размеры в пикселях и число битов на пиксель формируют значение gbVideoMode. |
| `mode` | Готовое gbVideoMode передаётся проверке доступности выбранного режима. |

- [`os\gb_video_mode`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6331)
- [`os\gb_video_mode_is_valid`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6369)

[Все группы операторов](../operators.ru.md)
