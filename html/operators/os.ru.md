# Операционная система

Операционная система — библиотеки Apache APR, Apache APR-util, gb и SDL 3.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `os`.

Системные операции дают доступ к процессам, окружению, платформе и общим ресурсам приложения. Выбирайте раздел по ресурсу: загрузка модуля, запуск процесса, журналирование и время имеют собственный порядок подготовки и завершения.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L2139) | Память, строки, контейнеры, файлы и системные службы. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L16) | Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L1683) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L7492) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`os\AppEvent`](../../docs/core_catalog/bindings/os.lm2#L8163) — Задать реализуемую приложением точку обработки событий для `SDL_MAIN_USE_CALLBACKS`.
- [`os\AppInit`](../../docs/core_catalog/bindings/os.lm2#L7811) — Задать реализуемую приложением начальную точку входа для `SDL_MAIN_USE_CALLBACKS`.
- [`os\AppIterate`](../../docs/core_catalog/bindings/os.lm2#L8152) — Задать реализуемую приложением точку выполнения итерации для `SDL_MAIN_USE_CALLBACKS`.
- [`os\AppQuit`](../../docs/core_catalog/bindings/os.lm2#L7853) — Задать реализуемую приложением точку завершения для `SDL_MAIN_USE_CALLBACKS`.
- [`os\EnterAppMainCallbacks`](../../docs/core_catalog/bindings/os.lm2#L7547) — Предоставить SDL точку входа для `SDL_MAIN_USE_CALLBACKS`.
- [`os\IsMainThread`](../../docs/core_catalog/bindings/os.lm2#L8068)
- [`os\RegisterApp`](../../docs/core_catalog/bindings/os.lm2#L7866) — Зарегистрировать класс окон Win32 для SDL.
- [`os\RunApp`](../../docs/core_catalog/bindings/os.lm2#L7561) — Запустить приложение SDL через `mainFunction`, при необходимости выполнив до вызова инициализацию для платформы, а после возврата — очистку.
- [`os\RunOnMainThread`](../../docs/core_catalog/bindings/os.lm2#L7679) — Вызвать функцию в главном потоке при обработке событий.
- [`os\SetMainReady`](../../docs/core_catalog/bindings/os.lm2#L8370) — Подготовить инициализацию через `SDL_Init()`, когда точкой входа служит не `SDL_main()`.
- [`os\UnregisterApp`](../../docs/core_catalog/bindings/os.lm2#L8372) — Отменить регистрацию класса окон Win32, выполненную через `SDL_RegisterApp`.
- [`os\main`](../../docs/core_catalog/bindings/os.lm2#L7531) — Задать реализуемую приложением функцию входа в программу.

### Окружение и свойства приложения

Именованные параметры хранят значения окружения, настройки и свойства приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `env`, `populated` | SDL environment хранит набор переменных; `populated` выбирает копирование текущего process environment при создании. |
| `name`, `envvar`, `value`, `overwrite` | Имя выбирает переменную; setter записывает `value`, `overwrite` разрешает замену. APR env_get записывает найденное значение через выходной `value`. |
| `pool` | APR `pool` владеет возвращённой копией строкового значения. |

- [`os\CreateEnvironment`](../../docs/core_catalog/bindings/os.lm2#L7508) — Создать набор переменных окружения.
- [`os\DestroyEnvironment`](../../docs/core_catalog/bindings/os.lm2#L8184) — Уничтожить набор переменных окружения.
- [`os\GetEnvironment`](../../docs/core_catalog/bindings/os.lm2#L7968) — Получить окружение процесса.
- [`os\GetEnvironmentVariable`](../../docs/core_catalog/bindings/os.lm2#L8200) — Получить значение переменной окружения.
- [`os\GetEnvironmentVariables`](../../docs/core_catalog/bindings/os.lm2#L8189) — Получить все переменные окружения.
- [`os\SetEnvironmentVariable`](../../docs/core_catalog/bindings/os.lm2#L7906) — Задать значение переменной окружения.
- [`os\UnsetEnvironmentVariable`](../../docs/core_catalog/bindings/os.lm2#L8205) — Удалить переменную окружения.
- [`os\getenv`](../../docs/core_catalog/bindings/os.lm2#L8251) — Получить значение переменной окружения.
- [`os\getenv_unsafe`](../../docs/core_catalog/bindings/os.lm2#L8256) — Получить значение переменной окружения.
- [`os\setenv_unsafe`](../../docs/core_catalog/bindings/os.lm2#L7879) — Задать значение переменной окружения.
- [`os\unsetenv_unsafe`](../../docs/core_catalog/bindings/os.lm2#L8261) — Удалить переменную окружения.
- [`os\env_delete`](../../docs/core_catalog/bindings/os.lm2#L469) — Удалить переменную окружения.
- [`os\env_get`](../../docs/core_catalog/bindings/os.lm2#L903) — Получить значение переменной окружения.
- [`os\env_set`](../../docs/core_catalog/bindings/os.lm2#L481) — Задать значение переменной окружения.
- [`os\set_env`](../../docs/core_catalog/bindings/os.lm2#L2802)
- [`os\unset_env`](../../docs/core_catalog/bindings/os.lm2#L2791)

### Платформа и возможности процессора

Запросы возвращают свойства текущей платформы, устройств и доступных наборов инструкций.

Аргументов нет: `SDL_GDKSuspendComplete` сообщает системе о завершении подготовки к suspend; `SDL_GetAndroidJNIEnv` возвращает JNI environment текущего потока.

- [`os\GDKSuspendComplete`](../../docs/core_catalog/bindings/os.lm2#L8346) — Уведомить через callback приложения, что приостановку можно продолжить.
- [`os\GetAndroidJNIEnv`](../../docs/core_catalog/bindings/os.lm2#L7958) — Получить окружение Java Native Interface текущего потока Android.

### Создание и завершение процессов

Процесс запускают с аргументами и окружением; отдельные методы читают его потоки и ожидают завершения.

| Аргументы | Назначение и применение |
| --- | --- |
| `ospmutex`, `pmutex`, `mech`, `cont`, `register_cleanup` | APR преобразует системный межпроцессный mutex и APR mutex; `mech` задаёт механизм, `cont` — pool, `register_cleanup` — регистрацию очистки. |
| `dll`, `proc_name` | GB `dll` handle и имя экспортируемой функции; результат — адрес найденной функции. |

- [`os\os_proc_mutex_get`](../../docs/core_catalog/bindings/os.lm2#L553) — Преобразовать mutex процессов из типа APR в тип ОС.
- [`os\os_proc_mutex_get_ex`](../../docs/core_catalog/bindings/os.lm2#L565) — Преобразовать mutex процессов из типа APR в тип ОС и получить используемый APR механизм.
- [`os\os_proc_mutex_put`](../../docs/core_catalog/bindings/os.lm2#L604) — Преобразовать mutex процессов из типа ОС в тип APR.
- [`os\os_proc_mutex_put_ex`](../../docs/core_catalog/bindings/os.lm2#L273) — Преобразовать mutex процессов из типа ОС в тип APR с указанным механизмом.
- [`os\dll_proc_address`](../../docs/core_catalog/bindings/os.lm2#L2210)

### Побайтовые и низкоуровневые операции

Методы преобразуют значения, адреса и диапазоны памяти, используемые системными службами.

`code` — код завершения процесса, передаваемый `gb_exit`.

- [`os\exit`](../../docs/core_catalog/bindings/os.lm2#L2637)

<a id="purpose-libraries"></a>
## Динамические модули

Модуль загружают, находят в нём именованный символ и удерживают загруженным на время использования найденного адреса.

| Аргументы | Назначение и применение |
| --- | --- |
| `handle`, `name`, `sofile`, `path`, `ctx`, `pool` | Load открывает dynamic module по пути; symbol lookup получает `handle` и имя export. `pool`/`ctx` владеет APR module. |
| `dso`, `res_handle`, `ressym`, `symname`, `aprdso`, `thedso` | Выходы получают module/symbol; get/put преобразует APR `dso` `handle` в native `handle` и обратно. |
| `buf`, `bufsize` | `dso_error` записывает текст ошибки в буфер указанной ёмкость в байтах. |

- [`os\LoadFunction`](../../docs/core_catalog/bindings/os.lm2#L8226) — Найти адрес функции по имени в разделяемом объекте.
- [`os\LoadObject`](../../docs/core_catalog/bindings/os.lm2#L8318) — Динамически загрузить разделяемый объект.
- [`os\UnloadObject`](../../docs/core_catalog/bindings/os.lm2#L8215) — Выгрузить разделяемый объект из памяти.
- [`os\dso_error`](../../docs/core_catalog/bindings/os.lm2#L212) — Получить дополнительные сведения об ошибке функции DSO.
- [`os\dso_load`](../../docs/core_catalog/bindings/os.lm2#L641) — Загрузить динамическую библиотеку DSO.
- [`os\dso_sym`](../../docs/core_catalog/bindings/os.lm2#L653) — Загрузить символ по дескриптору DSO.
- [`os\dso_unload`](../../docs/core_catalog/bindings/os.lm2#L515) — Закрыть динамически загруженную библиотеку DSO.
- [`os\os_dso_handle_get`](../../docs/core_catalog/bindings/os.lm2#L458) — Преобразовать дескриптор DSO из типа APR в тип ОС.
- [`os\os_dso_handle_put`](../../docs/core_catalog/bindings/os.lm2#L114) — Преобразовать дескриптор DSO из типа ОС в тип APR.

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

- [`os\GetAndroidActivity`](../../docs/core_catalog/bindings/os.lm2#L7933) — Получить Java-экземпляр класса Activity приложения Android.
- [`os\GetAndroidCachePath`](../../docs/core_catalog/bindings/os.lm2#L7938) — Получить путь к кешу данных приложения Android.
- [`os\GetAndroidExternalStoragePath`](../../docs/core_catalog/bindings/os.lm2#L7943) — Получить путь к внешнему хранилищу приложения Android.
- [`os\GetAndroidExternalStorageState`](../../docs/core_catalog/bindings/os.lm2#L7948) — Получить текущее состояние внешнего хранилища приложения Android.
- [`os\GetAndroidInternalStoragePath`](../../docs/core_catalog/bindings/os.lm2#L7953) — Получить путь к внутреннему хранилищу приложения Android.
- [`os\GetAndroidSDKVersion`](../../docs/core_catalog/bindings/os.lm2#L8327) — Получить уровень API Android текущего устройства.
- [`os\GetCPUCacheLineSize`](../../docs/core_catalog/bindings/os.lm2#L8329) — Определить размер строки кеша L1 процессора.
- [`os\GetDXGIOutputInfo`](../../docs/core_catalog/bindings/os.lm2#L7740) — Получить индексы адаптера и выхода DXGI для указанного дисплея.
- [`os\GetDirect3D9AdapterIndex`](../../docs/core_catalog/bindings/os.lm2#L8094) — Получить индекс адаптера D3D9 для указанного дисплея.
- [`os\GetGDKDefaultUser`](../../docs/core_catalog/bindings/os.lm2#L8297) — Получить ссылку на дескриптор пользователя GDK по умолчанию.
- [`os\GetGDKTaskQueue`](../../docs/core_catalog/bindings/os.lm2#L8287) — Получить ссылку на дескриптор глобальной очереди асинхронных задач GDK, при необходимости инициализировав её.
- [`os\GetPowerInfo`](../../docs/core_catalog/bindings/os.lm2#L8308) — Получить текущие сведения об электропитании.
- [`os\GetRevision`](../../docs/core_catalog/bindings/os.lm2#L7978) — Получить редакцию кода библиотеки SDL, с которой скомпонована программа.
- [`os\GetSIMDAlignment`](../../docs/core_catalog/bindings/os.lm2#L8342) — Получить выравнивание, необходимое системе для выделения памяти SIMD.
- [`os\GetSystemPageSize`](../../docs/core_catalog/bindings/os.lm2#L8333) — Получить размер страницы памяти.
- [`os\GetSystemRAM`](../../docs/core_catalog/bindings/os.lm2#L8335) — Получить объём оперативной памяти системы.
- [`os\GetVersion`](../../docs/core_catalog/bindings/os.lm2#L8337) — Получить версию SDL, с которой скомпонована программа.
- [`os\HasARMSIMD`](../../docs/core_catalog/bindings/os.lm2#L7988) — Проверить поддержку ARM SIMD (ARMv6) процессором.
- [`os\HasAVX`](../../docs/core_catalog/bindings/os.lm2#L7993) — Проверить поддержку AVX процессором.
- [`os\HasAVX2`](../../docs/core_catalog/bindings/os.lm2#L7998) — Проверить поддержку AVX2 процессором.
- [`os\HasAVX512F`](../../docs/core_catalog/bindings/os.lm2#L8003) — Проверить поддержку базового набора AVX-512F процессором.
- [`os\HasAltiVec`](../../docs/core_catalog/bindings/os.lm2#L8008) — Проверить поддержку AltiVec процессором.
- [`os\HasLASX`](../../docs/core_catalog/bindings/os.lm2#L8013) — Проверить поддержку LASX (LOONGARCH SIMD) процессором.
- [`os\HasLSX`](../../docs/core_catalog/bindings/os.lm2#L8018) — Проверить поддержку LSX (LOONGARCH SIMD) процессором.
- [`os\HasMMX`](../../docs/core_catalog/bindings/os.lm2#L8023) — Проверить поддержку MMX процессором.
- [`os\HasNEON`](../../docs/core_catalog/bindings/os.lm2#L8028) — Проверить поддержку NEON (ARM SIMD) процессором.
- [`os\HasSSE`](../../docs/core_catalog/bindings/os.lm2#L8033) — Проверить поддержку SSE процессором.
- [`os\HasSSE2`](../../docs/core_catalog/bindings/os.lm2#L8038) — Проверить поддержку SSE2 процессором.
- [`os\HasSSE3`](../../docs/core_catalog/bindings/os.lm2#L8043) — Проверить поддержку SSE3 процессором.
- [`os\HasSSE41`](../../docs/core_catalog/bindings/os.lm2#L8048) — Проверить поддержку SSE4.1 процессором.
- [`os\HasSSE42`](../../docs/core_catalog/bindings/os.lm2#L8053) — Проверить поддержку SSE4.2 процессором.
- [`os\RequestAndroidPermission`](../../docs/core_catalog/bindings/os.lm2#L7841) — Асинхронно запросить разрешения во время выполнения.
- [`os\SendAndroidBackButton`](../../docs/core_catalog/bindings/os.lm2#L8368) — Выполнить системное действие кнопки «Назад» Android.
- [`os\SendAndroidMessage`](../../docs/core_catalog/bindings/os.lm2#L7691) — Отправить пользовательскую команду в `SDLActivity`.
- [`os\ShowAndroidToast`](../../docs/core_catalog/bindings/os.lm2#L7784) — Показать всплывающее уведомление Android.
- [`os\platform_destroy`](../../docs/core_catalog/bindings/os.lm2#L2812)
- [`os\platform_display`](../../docs/core_catalog/bindings/os.lm2#L2817)
- [`os\platform_get_clipboard_text`](../../docs/core_catalog/bindings/os.lm2#L2426)
- [`os\platform_has_clipboard_text`](../../docs/core_catalog/bindings/os.lm2#L2822)
- [`os\platform_hide_window`](../../docs/core_catalog/bindings/os.lm2#L2827)
- [`os\platform_init_with_opengl`](../../docs/core_catalog/bindings/os.lm2#L2555)
- [`os\platform_init_with_software`](../../docs/core_catalog/bindings/os.lm2#L2570)
- [`os\platform_make_opengl_context_current`](../../docs/core_catalog/bindings/os.lm2#L2832)
- [`os\platform_set_clipboard_text`](../../docs/core_catalog/bindings/os.lm2#L2858)
- [`os\platform_set_controller_vibration`](../../docs/core_catalog/bindings/os.lm2#L2356)
- [`os\platform_set_mouse_position`](../../docs/core_catalog/bindings/os.lm2#L2489)
- [`os\platform_set_window_position`](../../docs/core_catalog/bindings/os.lm2#L2494)
- [`os\platform_set_window_title`](../../docs/core_catalog/bindings/os.lm2#L2507)
- [`os\platform_show_cursor`](../../docs/core_catalog/bindings/os.lm2#L2448)
- [`os\platform_show_window`](../../docs/core_catalog/bindings/os.lm2#L2837)
- [`os\platform_toggle_borderless`](../../docs/core_catalog/bindings/os.lm2#L2842)
- [`os\platform_toggle_fullscreen`](../../docs/core_catalog/bindings/os.lm2#L2437)
- [`os\platform_update`](../../docs/core_catalog/bindings/os.lm2#L2847)

### Побайтовые и низкоуровневые операции

Методы преобразуют значения, адреса и диапазоны памяти, используемые системными службами.

| Аргументы | Назначение и применение |
| --- | --- |
| `threadID`, `priority`, `sdlPriority`, `schedPolicy` | Linux thread ID выбирает поток; `priority`/policy задаёт native scheduler, `sdlPriority` — приоритет SDL для соответствующей функции. |
| `callback`, `userdata`, `window`, `interval`, `callbackParam`, `enabled` | Платформенные hooks получают `callback` и пользовательскими данными; iOS animation `callback` связан с `window` и интервалом кадров. `enabled` управляет iOS event pump. |
| `pvsn`, `x` | APR version записывает версию в `pvsn`; `gb_is_power_of_two` проверяет целое `x`. |

- [`os\GetSandbox`](../../docs/core_catalog/bindings/os.lm2#L7983) — Получить сведения о среде песочницы приложения, если она есть.
- [`os\IsChromebook`](../../docs/core_catalog/bindings/os.lm2#L8058) — Проверить, работает ли приложение на Chromebook.
- [`os\IsDeXMode`](../../docs/core_catalog/bindings/os.lm2#L8063) — Проверить, работает ли приложение на док-станции Samsung DeX.
- [`os\IsTV`](../../docs/core_catalog/bindings/os.lm2#L8073) — Проверить, является ли текущее устройство телевизором.
- [`os\IsTablet`](../../docs/core_catalog/bindings/os.lm2#L8078) — Проверить, является ли текущее устройство планшетом.
- [`os\SetLinuxThreadPriority`](../../docs/core_catalog/bindings/os.lm2#L7702) — Задать значение UNIX `nice` для потока.
- [`os\SetLinuxThreadPriorityAndPolicy`](../../docs/core_catalog/bindings/os.lm2#L7715) — Задать приоритет планирования потока, отличный от уровня `nice`, и политику планирования.
- [`os\SetWindowsMessageHook`](../../docs/core_catalog/bindings/os.lm2#L7661) — Задать callback для каждого сообщения Windows, вызываемый перед `TranslateMessage()`.
- [`os\SetX11EventHook`](../../docs/core_catalog/bindings/os.lm2#L7666) — Задать callback для каждого события X11.
- [`os\SetiOSAnimationCallback`](../../docs/core_catalog/bindings/os.lm2#L7798)
- [`os\SetiOSEventPump`](../../docs/core_catalog/bindings/os.lm2#L7498) — Включить или выключить обработку очереди событий SDL в Apple iOS.
- [`os\version`](../../docs/core_catalog/bindings/os.lm2#L629)
- [`os\apu_version`](../../docs/core_catalog/bindings/os.lm2#L1862)
- [`os\is_power_of_two`](../../docs/core_catalog/bindings/os.lm2#L2626)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

`flags` — битовая маска SDL_INIT_*; выбранные подсистемы инициализируются или завершаются.

- [`os\InitSubSystem`](../../docs/core_catalog/bindings/os.lm2#L8109) — Инициализировать библиотеку SDL.
- [`os\QuitSubSystem`](../../docs/core_catalog/bindings/os.lm2#L8114) — Завершить работу указанных подсистем SDL.

### Цикл жизни приложения

Точки входа и уведомления связывают запуск приложения, обработку событий и завершение.

Аргументов нет: каждая функция сообщает SDL о названном в её имени событии жизненного цикла приложения.

- [`os\OnApplicationDidChangeStatusBarOrientation`](../../docs/core_catalog/bindings/os.lm2#L8348) — Сообщить об `onApplicationDidChangeStatusBarOrientation` из приложения iOS с внешней обработкой событий.
- [`os\OnApplicationDidEnterBackground`](../../docs/core_catalog/bindings/os.lm2#L8350) — Сообщить об `onApplicationDidEnterBackground` из приложения iOS с внешней обработкой событий.
- [`os\OnApplicationDidEnterForeground`](../../docs/core_catalog/bindings/os.lm2#L8352) — Сообщить об `onApplicationDidBecomeActive` из приложения iOS с внешней обработкой событий.
- [`os\OnApplicationDidReceiveMemoryWarning`](../../docs/core_catalog/bindings/os.lm2#L8354) — Сообщить об `onApplicationDidReceiveMemoryWarning` из приложения iOS с внешней обработкой событий.
- [`os\OnApplicationWillEnterBackground`](../../docs/core_catalog/bindings/os.lm2#L8356) — Сообщить об `onApplicationWillResignActive` из приложения iOS с внешней обработкой событий.
- [`os\OnApplicationWillEnterForeground`](../../docs/core_catalog/bindings/os.lm2#L8358) — Сообщить об `onApplicationWillEnterForeground` из приложения iOS с внешней обработкой событий.
- [`os\OnApplicationWillTerminate`](../../docs/core_catalog/bindings/os.lm2#L8360) — Сообщить об `onApplicationWillTerminate` из приложения iOS с внешней обработкой событий.

### Символы, строки и преобразования

Вспомогательные функции сравнивают и преобразуют текстовые значения.

Аргументов нет: результат — строка версии APR или APR-util.

- [`os\version_string`](../../docs/core_catalog/bindings/os.lm2#L342)
- [`os\apu_version_string`](../../docs/core_catalog/bindings/os.lm2#L1774)

<a id="purpose-timing"></a>
## Время, задержки и планирование

Эти функции работают со временем и ожиданием; единицы и вид часов задаются контрактом конкретного метода.

| Аргументы | Назначение и применение |
| --- | --- |
| `name`, `value`, `priority` | SDL hint получает имя, значение и приоритет замены. |
| `ostime`, `aprtime`, `cont` | APR native-time get/put преобразует системное время и время APR; `cont` владеет созданным представлением. |
| `ms` | `gb_sleep_ms` задаёт задержку в миллисекундах; yield и utc_time_now вызываются без аргументов. |

- [`os\SetHintWithPriority`](../../docs/core_catalog/bindings/os.lm2#L7892) — Задать `hint` с указанным приоритетом.
- [`os\os_exp_time_get`](../../docs/core_catalog/bindings/os.lm2#L587) — Получить календарные компоненты времени в формате платформы.
- [`os\os_exp_time_put`](../../docs/core_catalog/bindings/os.lm2#L406) — Преобразовать календарные компоненты времени в формат APR.
- [`os\os_imp_time_get`](../../docs/core_catalog/bindings/os.lm2#L592) — Получить числовое значение времени в формате платформы.
- [`os\os_imp_time_put`](../../docs/core_catalog/bindings/os.lm2#L411) — Преобразовать числовое значение времени в формат APR.
- [`os\sleep_ms`](../../docs/core_catalog/bindings/os.lm2#L2697)
- [`os\utc_time_now`](../../docs/core_catalog/bindings/os.lm2#L2600)
- [`os\yield`](../../docs/core_catalog/bindings/os.lm2#L2610)
- [`os\yield_thread`](../../docs/core_catalog/bindings/os.lm2#L2615)

<a id="purpose-hooks"></a>
## Сигналы, события и callback

Обработчик связывают с событием или изменением параметра и снимают регистрацию, когда его данные больше не доступны.

| Аргументы | Назначение и применение |
| --- | --- |
| `name`, `value`, `default_value`, `callback`, `userdata` | SDL hint выбирается по имени; `callback` получает изменения с пользовательскими данными, `default_value` используется при boolean lookup. |
| `fmt`, `varargs`, `ap`, `statcode`, `buf`, `bufsize` | SetError форматирует текст ошибки; `apr_strerror` преобразует `statcode` в строку с заданной ёмкость в байтах. |
| `szName`, `szHookName`, `pfn`, `nOrder`, `aszPre`, `aszSucc`, `aHooks` | APR hooks регистрируются по имени с функцией, порядком и зависимостями before/after; `aHooks` задаёт сортируемый набор. |

- [`os\AddHintCallback`](../../docs/core_catalog/bindings/os.lm2#L7824) — Добавить функцию наблюдения за указанным `hint`.
- [`os\GetHint`](../../docs/core_catalog/bindings/os.lm2#L8241) — Получить значение `hint`.
- [`os\GetHintBoolean`](../../docs/core_catalog/bindings/os.lm2#L7752) — Получить булево значение параметра `hint`.
- [`os\RemoveHintCallback`](../../docs/core_catalog/bindings/os.lm2#L7829) — Удалить функцию наблюдения за указанным `hint`.
- [`os\ResetHint`](../../docs/core_catalog/bindings/os.lm2#L8246) — Сбросить `hint` к значению по умолчанию.
- [`os\ResetHints`](../../docs/core_catalog/bindings/os.lm2#L8364) — Сбросить все `hint` к значениям по умолчанию.
- [`os\SetError`](../../docs/core_catalog/bindings/os.lm2#L7769) — Задать сообщение об ошибке SDL для текущего потока.
- [`os\SetErrorV`](../../docs/core_catalog/bindings/os.lm2#L7918) — Задать сообщение об ошибке SDL для текущего потока.
- [`os\SetHint`](../../docs/core_catalog/bindings/os.lm2#L8277) — Задать `hint` с обычным приоритетом.
- [`os\hook_debug_show`](../../docs/core_catalog/bindings/os.lm2#L1900) — Вывести все сведения о текущем обработчике.
- [`os\hook_deregister_all`](../../docs/core_catalog/bindings/os.lm2#L1779) — Удалить все зарегистрированные функции.
- [`os\hook_sort_all`](../../docs/core_catalog/bindings/os.lm2#L1784) — Упорядочить все функции, зарегистрированные для указанного обработчика.
- [`os\hook_sort_register`](../../docs/core_catalog/bindings/os.lm2#L1873) — Зарегистрировать обработчик для последующего упорядочивания.
- [`os\optional_hook_add`](../../docs/core_catalog/bindings/os.lm2#L1705)
- [`os\optional_hook_get`](../../docs/core_catalog/bindings/os.lm2#L1888)
- [`os\strerror`](../../docs/core_catalog/bindings/os.lm2#L24)

<a id="purpose-initialization"></a>
## Инициализация и завершение

Подготовка создаёт общие ресурсы приложения; завершение освобождает их после остановки использующих их операций.

### Окружение и свойства приложения

Именованные параметры хранят значения окружения, настройки и свойства приложения.

`appname`, `appversion`, `appidentifier` задают основные metadata приложения. Для отдельного свойства `name` выбирает ключ, `value` задаёт значение; операция чтения возвращает сохранённую строку.

- [`os\GetAppMetadataProperty`](../../docs/core_catalog/bindings/os.lm2#L8236) — Получить метаданные приложения.
- [`os\SetAppMetadata`](../../docs/core_catalog/bindings/os.lm2#L8142) — Задать основные метаданные приложения.
- [`os\SetAppMetadataProperty`](../../docs/core_catalog/bindings/os.lm2#L8272) — Задать метаданные приложения набором свойств.

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

| Аргументы | Назначение и применение |
| --- | --- |
| `flags`, `argc`, `argv`, `env` | SDL `flags` выбирает подсистемы; APR app init получает `argv`/environment и обновляет параметры согласно платформенному startup. |
| `a`, `core`, `thread` | GB affinity `a` хранит топологию CPU; `core`/`thread` выбирает доступный аппаратный поток для привязки. |

- [`os\Init`](../../docs/core_catalog/bindings/os.lm2#L8104) — Инициализировать библиотеку SDL.
- [`os\Quit`](../../docs/core_catalog/bindings/os.lm2#L8362) — Завершить работу всех инициализированных подсистем.
- [`os\WasInit`](../../docs/core_catalog/bindings/os.lm2#L8119) — Получить маску указанных подсистем, которые сейчас инициализированы.
- [`os\app_initialize`](../../docs/core_catalog/bindings/os.lm2#L423) — Подготовить нормализованные `argc`, `argv` и при необходимости `env` с учётом особенностей платформы: служб Win32, кодовых страниц и сигналов.
- [`os\initialize`](../../docs/core_catalog/bindings/os.lm2#L322) — Инициализировать внутренние структуры данных APR.
- [`os\terminate`](../../docs/core_catalog/bindings/os.lm2#L332) — Освободить внутренние структуры APR, которые не освобождаются автоматически. После работы с APR нужно вызвать `apr_terminate` по одному разу на каждый вызов `apr_initialize()` или `apr_app_initialize()`.
- [`os\terminate2`](../../docs/core_catalog/bindings/os.lm2#L337) — Освободить внутренние структуры APR, которые не освобождаются автоматически, как в `apr_terminate()`; после работы с APR нужно вызвать `apr_terminate()` или `apr_terminate2`.
- [`os\affinity_init`](../../docs/core_catalog/bindings/os.lm2#L2750)
- [`os\affinity_set`](../../docs/core_catalog/bindings/os.lm2#L2369)
- [`os\affinity_thread_count_for_core`](../../docs/core_catalog/bindings/os.lm2#L2272)

### Каталоги LDAP

Контекст и параметры LDAP подготавливают соединение и разбор адреса службы каталогов.

| Аргументы | Назначение и применение |
| --- | --- |
| `pool`, `ldap` | APR `pool` и соединение `ldap`. `init` записывает новое соединение через `ldap`; get/set-`option` читают существующий дескриптор. |
| `hostname`, `portno`, `secure` | Сервер, номер порта и режим защиты `APR_LDAP_*`. |
| `option`, `invalue`, `outvalue` | Номер настройки; set читает `invalue`, get записывает `outvalue`. Тип значения определяется настройкой. |
| `cert_auth_file`, `cert_file_type` | Файл доверенного CA и тип/формат сертификата для настройки TLS. |
| `result_err` | Выходное описание результата или ошибки, выделяемое из `pool`. |

- [`os\ldap_get_option`](../../docs/core_catalog/bindings/os.lm2#L1734) — Получить параметр LDAP в APR.
- [`os\ldap_info`](../../docs/core_catalog/bindings/os.lm2#L1834) — Получить сведения о LDAP в APR.
- [`os\ldap_init`](../../docs/core_catalog/bindings/os.lm2#L1764) — Инициализировать LDAP в APR.
- [`os\ldap_rebind_init`](../../docs/core_catalog/bindings/os.lm2#L1810) — Инициализировать блокировку повторной привязки LDAP в APR.
- [`os\ldap_set_option`](../../docs/core_catalog/bindings/os.lm2#L1720) — Задать параметр LDAP в APR.
- [`os\ldap_ssl_deinit`](../../docs/core_catalog/bindings/os.lm2#L1789) — Завершить работу SSL для LDAP в APR.
- [`os\ldap_ssl_init`](../../docs/core_catalog/bindings/os.lm2#L1748)

### Упорядоченное хранение и поиск

Skip list хранит элементы в заданном порядке сравнения и поддерживает поиск, вставку и удаление.

| Аргументы | Назначение и применение |
| --- | --- |
| `sl`, `p`, `to` | `sl` — skiplist; init создаёт её в pool `p`, preheight задаётся целым `to`. |
| `XXX1`, `XXX2`, `myfree` | `XXX1`/`XXX2` — comparator-функции APR для порядка элементов и поиска; `myfree` вызывается для освобождаемого элемента. |

- [`os\skiplist_destroy`](../../docs/core_catalog/bindings/os.lm2#L61) — Удалить каждый элемент списка с пропусками.
- [`os\skiplist_init`](../../docs/core_catalog/bindings/os.lm2#L777) — Создать новый список с пропусками.
- [`os\skiplist_set_compare`](../../docs/core_catalog/bindings/os.lm2#L89) — Задать функции сравнения для поиска в списке с пропусками.
- [`os\skiplist_set_preheight`](../../docs/core_catalog/bindings/os.lm2#L36) — Задать максимальную высоту списка с пропусками.

### Символы, строки и преобразования

Вспомогательные функции сравнивают и преобразуют текстовые значения.

`a` — gbAffinity, ресурсы которого освобождает `gb_affinity_destroy`.

- [`os\affinity_destroy`](../../docs/core_catalog/bindings/os.lm2#L2745)

### Побайтовые и низкоуровневые операции

Методы преобразуют значения, адреса и диапазоны памяти, используемые системными службами.

`mask` — 64-битное целое; результат — количество единичных битов.

- [`os\count_set_bits`](../../docs/core_catalog/bindings/os.lm2#L2677)

### Выделение и изменение размера

Выделение задаёт размер блока; изменение размера учитывает допустимый способ сохранения его содержимого.

`s` — gbScratchMemory; `start` и `size` задают внешнюю область памяти и её длину в байтах для scratch allocator.

- [`os\scratch_memory_init`](../../docs/core_catalog/bindings/os.lm2#L2520)

### Платформа и возможности процессора

Запросы возвращают свойства текущей платформы, устройств и доступных наборов инструкций.

`modes` — выходной массив gbVideoMode, `max_mode_count` — его ёмкость в элементах. `get_fullscreen_modes` возвращает число записанных режимов; get_desktop вызывается без аргументов и возвращает текущий режим.

- [`os\video_mode_get_desktop`](../../docs/core_catalog/bindings/os.lm2#L2605)
- [`os\video_mode_get_fullscreen_modes`](../../docs/core_catalog/bindings/os.lm2#L2294)

<a id="purpose-support"></a>
## Системные вспомогательные операции

Дополнительные семейства обслуживают журнал, окружение и преобразования значений.

### Журнал и сообщения об ошибках

Категория и приоритет определяют запись журнала; сообщение об ошибке описывает последний отказ операции.

| Аргументы | Назначение и применение |
| --- | --- |
| `category`, `priority`, `fmt`, `varargs`, `ap` | Log получает категорию, уровень и строку формата с аргументами; SetLogPriority задаёт фильтр сообщений категории. |
| `prefix`, `callback`, `userdata` | `prefix` задаёт строку уровня; `callback`/`userdata` устанавливает либо получает функцию вывода журнала. |

- [`os\Log`](../../docs/core_catalog/bindings/os.lm2#L7764) — Записать сообщение с категорией `SDL_LOG_CATEGORY_APPLICATION` и приоритетом `SDL_LOG_PRIORITY_INFO`.
- [`os\LogCritical`](../../docs/core_catalog/bindings/os.lm2#L7614) — Записать сообщение с приоритетом `SDL_LOG_PRIORITY_CRITICAL`.
- [`os\LogDebug`](../../docs/core_catalog/bindings/os.lm2#L7619) — Записать сообщение с приоритетом `SDL_LOG_PRIORITY_DEBUG`.
- [`os\LogInfo`](../../docs/core_catalog/bindings/os.lm2#L7629) — Записать сообщение с приоритетом `SDL_LOG_PRIORITY_INFO`.
- [`os\LogMessage`](../../docs/core_catalog/bindings/os.lm2#L7587) — Записать сообщение с указанными категорией и приоритетом.
- [`os\LogMessageV`](../../docs/core_catalog/bindings/os.lm2#L7601) — Записать сообщение с указанными категорией и приоритетом.
- [`os\LogTrace`](../../docs/core_catalog/bindings/os.lm2#L7634) — Записать сообщение с приоритетом `SDL_LOG_PRIORITY_TRACE`.
- [`os\LogVerbose`](../../docs/core_catalog/bindings/os.lm2#L7639) — Записать сообщение с приоритетом `SDL_LOG_PRIORITY_VERBOSE`.
- [`os\LogWarn`](../../docs/core_catalog/bindings/os.lm2#L7644) — Записать сообщение с приоритетом `SDL_LOG_PRIORITY_WARN`.
- [`os\GetNumLogicalCPUCores`](../../docs/core_catalog/bindings/os.lm2#L8331) — Получить число доступных логических ядер процессора.
- [`os\GetLogPriority`](../../docs/core_catalog/bindings/os.lm2#L7519) — Получить приоритет указанной категории журнала.
- [`os\SetLogPriority`](../../docs/core_catalog/bindings/os.lm2#L7573) — Задать приоритет указанной категории журнала.
- [`os\SetLogPriorityPrefix`](../../docs/core_catalog/bindings/os.lm2#L7727) — Задать префикс сообщений журнала указанного приоритета.
- [`os\ClearError`](../../docs/core_catalog/bindings/os.lm2#L7928) — Очистить предыдущее сообщение об ошибке этого потока.
- [`os\GetError`](../../docs/core_catalog/bindings/os.lm2#L7973) — Получить сообщение о последней ошибке текущего потока.
- [`os\LogError`](../../docs/core_catalog/bindings/os.lm2#L7624) — Записать сообщение с приоритетом `SDL_LOG_PRIORITY_ERROR`.
- [`os\OutOfMemory`](../../docs/core_catalog/bindings/os.lm2#L8083) — Установить ошибку выделения памяти.
- [`os\GetDefaultLogOutputFunction`](../../docs/core_catalog/bindings/os.lm2#L7963) — Получить функцию вывода журнала по умолчанию.
- [`os\GetLogOutputFunction`](../../docs/core_catalog/bindings/os.lm2#L8174) — Получить текущую функцию вывода журнала.
- [`os\ResetLogPriorities`](../../docs/core_catalog/bindings/os.lm2#L8366) — Сбросить все приоритеты к значениям по умолчанию.
- [`os\SetLogOutputFunction`](../../docs/core_catalog/bindings/os.lm2#L7656) — Заменить функцию вывода журнала по умолчанию своей функцией.
- [`os\SetLogPriorities`](../../docs/core_catalog/bindings/os.lm2#L8129) — Задать приоритет всех категорий журнала.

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

- [`os\dynamic_fn_register`](../../docs/core_catalog/bindings/os.lm2#L1690)
- [`os\dynamic_fn_retrieve`](../../docs/core_catalog/bindings/os.lm2#L1883)
- [`os\generate_random_bytes`](../../docs/core_catalog/bindings/os.lm2#L101)
- [`os\align_forward`](../../docs/core_catalog/bindings/os.lm2#L2305)
- [`os\assert_handler`](../../docs/core_catalog/bindings/os.lm2#L2536)
- [`os\binary_search`](../../docs/core_catalog/bindings/os.lm2#L2414)
- [`os\default_resize_align`](../../docs/core_catalog/bindings/os.lm2#L2225)
- [`os\dll_load`](../../docs/core_catalog/bindings/os.lm2#L2781)
- [`os\dll_unload`](../../docs/core_catalog/bindings/os.lm2#L2647)
- [`os\endian_swap16`](../../docs/core_catalog/bindings/os.lm2#L2657)
- [`os\endian_swap32`](../../docs/core_catalog/bindings/os.lm2#L2662)
- [`os\endian_swap64`](../../docs/core_catalog/bindings/os.lm2#L2667)
- [`os\key_state_update`](../../docs/core_catalog/bindings/os.lm2#L2459)
- [`os\lfence`](../../docs/core_catalog/bindings/os.lm2#L2580)
- [`os\mfence`](../../docs/core_catalog/bindings/os.lm2#L2585)
- [`os\pointer_add`](../../docs/core_catalog/bindings/os.lm2#L2316)
- [`os\pointer_add_const`](../../docs/core_catalog/bindings/os.lm2#L2321)
- [`os\pointer_diff`](../../docs/core_catalog/bindings/os.lm2#L2771)
- [`os\pointer_sub`](../../docs/core_catalog/bindings/os.lm2#L2326)
- [`os\pointer_sub_const`](../../docs/core_catalog/bindings/os.lm2#L2331)
- [`os\rdtsc`](../../docs/core_catalog/bindings/os.lm2#L2590)
- [`os\reverse`](../../docs/core_catalog/bindings/os.lm2#L2381)
- [`os\sfence`](../../docs/core_catalog/bindings/os.lm2#L2595)
- [`os\shuffle`](../../docs/core_catalog/bindings/os.lm2#L2386)
- [`os\vm_purge`](../../docs/core_catalog/bindings/os.lm2#L2722)
- [`os\vm_trim`](../../docs/core_catalog/bindings/os.lm2#L2198)
- [`os\zero_size`](../../docs/core_catalog/bindings/os.lm2#L2342)
- [`os\memchr`](../../docs/core_catalog/bindings/os.lm2#L49)

### Пользователи и группы

Идентификаторы и имена пользователя или группы преобразуются через сведения операционной системы.

| Аргументы | Назначение и применение |
| --- | --- |
| `userid`, `groupid`, `username`, `groupname` | Идентификаторы и имена пользователя/группы. `*_get` ищет ID по имени, `*_name_get` возвращает имя по ID; `uid_current` выдаёт текущие user ID и group ID. |
| `dirname`, `p` | `dirname` получает домашний каталог указанного пользователя; выходные строки выделяются из APR pool `p`. |
| `left`, `right` | Два идентификатора одного вида для сравнения. |

- [`os\gid_compare`](../../docs/core_catalog/bindings/os.lm2#L354)
- [`os\gid_get`](../../docs/core_catalog/bindings/os.lm2#L505) — Получить `groupid` по имени группы.
- [`os\gid_name_get`](../../docs/core_catalog/bindings/os.lm2#L126) — Получить имя группы по `groupid`.
- [`os\uid_compare`](../../docs/core_catalog/bindings/os.lm2#L359)
- [`os\uid_current`](../../docs/core_catalog/bindings/os.lm2#L868) — Получить `userid` и `groupid` вызывающего процесса.
- [`os\uid_get`](../../docs/core_catalog/bindings/os.lm2#L881) — Получить `userid` и `groupid` по имени пользователя.
- [`os\uid_homepath_get`](../../docs/core_catalog/bindings/os.lm2#L447) — Получить домашний каталог указанного пользователя.
- [`os\uid_name_get`](../../docs/core_catalog/bindings/os.lm2#L138) — Получить имя пользователя по `userid`.

### Каталоги LDAP

Контекст и параметры LDAP подготавливают соединение и разбор адреса службы каталогов.

| Аргументы | Назначение и применение |
| --- | --- |
| `url`, `url_in`, `ludpp` | Входной LDAP `url`; функции parse записывают разобранное описание через `ludpp`. |
| `ld`, `bindDN`, `bindPW` | Соединение LDAP и имя/пароль для повторного подключения при переходе по referral. |
| `pool`, `result_err` | APR `pool` для создаваемых данных и выходное описание результата/ошибки. |

- [`os\ldap_is_ldap_url`](../../docs/core_catalog/bindings/os.lm2#L1910) — Проверить, является ли URL адресом LDAP: `ldap://`.
- [`os\ldap_is_ldapi_url`](../../docs/core_catalog/bindings/os.lm2#L1915) — Проверить, является ли URL адресом LDAP через сокет: `ldapi://`.
- [`os\ldap_is_ldaps_url`](../../docs/core_catalog/bindings/os.lm2#L1920) — Проверить, является ли URL адресом LDAP через SSL: `ldaps://`.
- [`os\ldap_rebind_add`](../../docs/core_catalog/bindings/os.lm2#L1823) — Добавить запись повторной привязки LDAP через `rebind_add` в APR.
- [`os\ldap_rebind_remove`](../../docs/core_catalog/bindings/os.lm2#L1800) — Удалить запись повторной привязки LDAP через `rebind_remove` в APR.
- [`os\ldap_url_parse`](../../docs/core_catalog/bindings/os.lm2#L1847) — Разобрать URL LDAP.
- [`os\ldap_url_parse_ext`](../../docs/core_catalog/bindings/os.lm2#L1852) — Разобрать URL LDAP.

### Платформенные дескрипторы

Преобразования связывают переносимое представление ресурса с его платформенным дескриптором.

| Аргументы | Назначение и применение |
| --- | --- |
| `thedir`, `dir`, `thefile`, `file`, `thesock`, `sock`, `apr_sock`, `os_sock_info` | APR get/put преобразует `file`/directory/socket handles между APR и операционной системы. Make получает описание native socket. |
| `ospmutex`, `pmutex`, `osshm`, `shm`, `thethd`, `thd`, `thekey`, `key` | Аналогичные пары представляют process mutex, shared memory, thread и thread-local `key`. |
| `pool`, `cont`, `flags`, `register_cleanup` | `pool` владеет обёрткой; `flags` задаёт `file` режим, `register_cleanup` — очистку при завершении `pool`. |
| `tid1`, `tid2`, `uuid_data` | `thread_equal` сравнивает два системных ID потока; `uuid_data` принимает 16-байтовый UUID. |

- [`os\os_default_encoding`](../../docs/core_catalog/bindings/os.lm2#L614) — Получить имя системной кодировки по умолчанию.
- [`os\os_dir_get`](../../docs/core_catalog/bindings/os.lm2#L812) — Преобразовать каталог из типа APR в тип ОС.
- [`os\os_dir_put`](../../docs/core_catalog/bindings/os.lm2#L435) — Преобразовать каталог из типа ОС в тип APR.
- [`os\os_file_get`](../../docs/core_catalog/bindings/os.lm2#L823) — Преобразовать файл из типа APR в тип ОС.
- [`os\os_file_put`](../../docs/core_catalog/bindings/os.lm2#L287)
- [`os\os_global_mutex_get`](../../docs/core_catalog/bindings/os.lm2#L548)
- [`os\os_locale_encoding`](../../docs/core_catalog/bindings/os.lm2#L619) — Получить имя кодировки текущей локали.
- [`os\os_pipe_put`](../../docs/core_catalog/bindings/os.lm2#L493) — Преобразовать файл из типа ОС в тип APR.
- [`os\os_pipe_put_ex`](../../docs/core_catalog/bindings/os.lm2#L152) — Преобразовать файл из типа ОС в тип APR.
- [`os\os_shm_get`](../../docs/core_catalog/bindings/os.lm2#L576) — Преобразовать общую память из типа APR в тип ОС.
- [`os\os_shm_put`](../../docs/core_catalog/bindings/os.lm2#L665) — Преобразовать общую память из типа ОС в тип APR.
- [`os\os_sock_get`](../../docs/core_catalog/bindings/os.lm2#L845) — Преобразовать сокет из типа APR в тип ОС.
- [`os\os_sock_make`](../../docs/core_catalog/bindings/os.lm2#L394) — Создать сокет из существующего дескриптора, локального и удалённого адресов.
- [`os\os_sock_put`](../../docs/core_catalog/bindings/os.lm2#L789) — Преобразовать сокет из типа ОС в тип APR.
- [`os\os_thread_current`](../../docs/core_catalog/bindings/os.lm2#L327) — Получить идентификатор потока.
- [`os\os_thread_equal`](../../docs/core_catalog/bindings/os.lm2#L370) — Сравнить два идентификатора потоков.
- [`os\os_thread_get`](../../docs/core_catalog/bindings/os.lm2#L856) — Преобразовать поток из типа APR в тип ОС.
- [`os\os_thread_put`](../../docs/core_catalog/bindings/os.lm2#L801) — Преобразовать поток из типа ОС в тип APR.
- [`os\os_threadkey_get`](../../docs/core_catalog/bindings/os.lm2#L834)
- [`os\os_threadkey_put`](../../docs/core_catalog/bindings/os.lm2#L537)
- [`os\os_uuid_get`](../../docs/core_catalog/bindings/os.lm2#L891)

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

- [`os\skiplist_add`](../../docs/core_catalog/bindings/os.lm2#L717) — Добавить элемент в список с пропусками с текущей функцией сравнения, разрешая дубликаты.
- [`os\skiplist_add_compare`](../../docs/core_catalog/bindings/os.lm2#L165) — Добавить элемент в список с пропусками с указанной функцией сравнения, разрешая дубликаты.
- [`os\skiplist_add_index`](../../docs/core_catalog/bindings/os.lm2#L84) — Задать функции сравнения для индексации и перестроить индекс.
- [`os\skiplist_alloc`](../../docs/core_catalog/bindings/os.lm2#L312) — Выделить память тем же способом, что и список с пропусками.
- [`os\skiplist_element`](../../docs/core_catalog/bindings/os.lm2#L525)
- [`os\skiplist_find`](../../docs/core_catalog/bindings/os.lm2#L734)
- [`os\skiplist_find_compare`](../../docs/core_catalog/bindings/os.lm2#L258)
- [`os\skiplist_free`](../../docs/core_catalog/bindings/os.lm2#L766) — Освободить память тем же способом, что и список с пропусками.
- [`os\skiplist_getlist`](../../docs/core_catalog/bindings/os.lm2#L675)
- [`os\skiplist_height`](../../docs/core_catalog/bindings/os.lm2#L680)
- [`os\skiplist_insert`](../../docs/core_catalog/bindings/os.lm2#L722) — Вставить элемент в список с пропусками с текущей функцией сравнения, если такого элемента ещё нет.
- [`os\skiplist_insert_compare`](../../docs/core_catalog/bindings/os.lm2#L170) — Вставить элемент в список с пропусками с указанной функцией сравнения, если такого элемента ещё нет.
- [`os\skiplist_last`](../../docs/core_catalog/bindings/os.lm2#L739)
- [`os\skiplist_last_compare`](../../docs/core_catalog/bindings/os.lm2#L245)
- [`os\skiplist_merge`](../../docs/core_catalog/bindings/os.lm2#L706) — Объединить два списка с пропусками.
- [`os\skiplist_next`](../../docs/core_catalog/bindings/os.lm2#L750)
- [`os\skiplist_peek`](../../docs/core_catalog/bindings/os.lm2#L685)
- [`os\skiplist_pop`](../../docs/core_catalog/bindings/os.lm2#L66)
- [`os\skiplist_preheight`](../../docs/core_catalog/bindings/os.lm2#L690)
- [`os\skiplist_previous`](../../docs/core_catalog/bindings/os.lm2#L755)
- [`os\skiplist_remove`](../../docs/core_catalog/bindings/os.lm2#L182)
- [`os\skiplist_remove_all`](../../docs/core_catalog/bindings/os.lm2#L71) — Удалить все элементы списка с пропусками.
- [`os\skiplist_remove_compare`](../../docs/core_catalog/bindings/os.lm2#L226)
- [`os\skiplist_remove_node`](../../docs/core_catalog/bindings/os.lm2#L199) — Удалить узел из списка с пропусками.
- [`os\skiplist_replace`](../../docs/core_catalog/bindings/os.lm2#L187) — Добавить элемент в список с пропусками с текущей функцией сравнения, удаляя существующие дубликаты.
- [`os\skiplist_replace_compare`](../../docs/core_catalog/bindings/os.lm2#L231) — Добавить элемент в список с пропусками с указанной функцией сравнения, удаляя существующие дубликаты.
- [`os\skiplist_size`](../../docs/core_catalog/bindings/os.lm2#L695)

### Символы, строки и преобразования

Вспомогательные функции сравнивают и преобразуют текстовые значения.

| Аргументы | Назначение и применение |
| --- | --- |
| `str`, `string`, `c`, `value`, `base` | Character helpers получают код символа; first/last occurrence ищет `c` в `str`. Integer-to-`string` получает число и систему счисления `base`. |
| `buffer`, `len` | UCS-2 → UTF-8 пишет `buffer` с заданной ёмкость в байтах `len`. |
| `a`, `b`, `n` | Case-insensitive compare получает две строки; `n` ограничивает сравнение первыми `n` байтами. |

- [`os\char_first_occurence`](../../docs/core_catalog/bindings/os.lm2#L2255)
- [`os\char_is_alpha`](../../docs/core_catalog/bindings/os.lm2#L2145)
- [`os\char_is_alphanumeric`](../../docs/core_catalog/bindings/os.lm2#L2150)
- [`os\char_is_digit`](../../docs/core_catalog/bindings/os.lm2#L2155)
- [`os\char_is_hex_digit`](../../docs/core_catalog/bindings/os.lm2#L2160)
- [`os\char_is_space`](../../docs/core_catalog/bindings/os.lm2#L2165)
- [`os\char_last_occurence`](../../docs/core_catalog/bindings/os.lm2#L2260)
- [`os\char_to_lower`](../../docs/core_catalog/bindings/os.lm2#L2170)
- [`os\char_to_upper`](../../docs/core_catalog/bindings/os.lm2#L2175)
- [`os\digit_to_int`](../../docs/core_catalog/bindings/os.lm2#L2180)
- [`os\hex_digit_to_int`](../../docs/core_catalog/bindings/os.lm2#L2185)
- [`os\i64_to_str`](../../docs/core_catalog/bindings/os.lm2#L2238)
- [`os\u64_to_str`](../../docs/core_catalog/bindings/os.lm2#L2243)
- [`os\ucs2_to_utf8`](../../docs/core_catalog/bindings/os.lm2#L2399)
- [`os\ucs2_to_utf8_buf`](../../docs/core_catalog/bindings/os.lm2#L2889)
- [`os\strcasecmp`](../../docs/core_catalog/bindings/os.lm2#L382)
- [`os\strncasecmp`](../../docs/core_catalog/bindings/os.lm2#L300)

<a id="example-capi_c74dca6e262e96e0"></a>
#### Пример: `os\char_to_lower`

Преобразование ASCII-буквы A в код строчной буквы.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: os\gb\prepared\char_to_lower(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `c` | `65` — Нативное значение `char` 65, ASCII `A`. |

Условия примера:

- Пример использует исполняемый набор символов ASCII поддерживаемого профиля сборки.

В проверке примера ожидается: `97`.

[Пример на LMX](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx#L47) · [Тест на LMX](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx#L63)


### Выделение и изменение размера

Выделение задаёт размер блока; изменение размера учитывает допустимый способ сохранения его содержимого.

| Аргументы | Назначение и применение |
| --- | --- |
| `s`, `arena`, `tmp_mem` | Scratch memory или `arena` выбирает источник временной памяти; begin возвращает checkpoint `tmp_mem`, end освобождает созданное после него. |
| `allocator_data`, `type`, `size`, `alignment`, `old_memory`, `old_size`, `flags` | Allocator callback получает тип операции, размер и выравнивание в байтах и прежний участок для resize. |
| `addr`, `vm`, `ptr` | `vm` alloc/free получает желаемый адрес/описание отображения; scratch is_in_use проверяет принадлежность `ptr` активной scratch allocation. |

- [`os\scratch_allocator`](../../docs/core_catalog/bindings/os.lm2#L2868)
- [`os\scratch_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L2476)
- [`os\scratch_memory_is_in_use`](../../docs/core_catalog/bindings/os.lm2#L2879)
- [`os\temp_arena_memory_begin`](../../docs/core_catalog/bindings/os.lm2#L2760)
- [`os\temp_arena_memory_end`](../../docs/core_catalog/bindings/os.lm2#L2707)
- [`os\vm_alloc`](../../docs/core_catalog/bindings/os.lm2#L2283)
- [`os\vm_free`](../../docs/core_catalog/bindings/os.lm2#L2717)

### Платформа и возможности процессора

Запросы возвращают свойства текущей платформы, устройств и доступных наборов инструкций.

| Аргументы | Назначение и применение |
| --- | --- |
| `width`, `height`, `bits_per_pixel` | Размеры в пикселях и число битов на пиксель формируют значение gbVideoMode. |
| `mode` | Готовое gbVideoMode передаётся проверке доступности выбранного режима. |

- [`os\video_mode`](../../docs/core_catalog/bindings/os.lm2#L2734)
- [`os\video_mode_is_valid`](../../docs/core_catalog/bindings/os.lm2#L2687)

[Все группы операторов](../operators.ru.md)
