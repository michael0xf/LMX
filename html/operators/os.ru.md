# Операционная система

Операционная система — библиотеки Apache APR, Apache APR-util, gb и SDL 3.

[Все группы операторов](../operators.ru.md)

Группа: `os`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) | [Каталог](../../docs/core_catalog/catalog/bundles_extra_gb.lmx) |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_apr.lmx) |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx) |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |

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

- [`os\SDL_AppEvent`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4657) — Задать реализуемую приложением точку обработки событий для `SDL_MAIN_USE_CALLBACKS`.
- [`os\SDL_AppInit`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4659) — Задать реализуемую приложением начальную точку входа для `SDL_MAIN_USE_CALLBACKS`.
- [`os\SDL_AppIterate`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4661) — Задать реализуемую приложением точку выполнения итерации для `SDL_MAIN_USE_CALLBACKS`.
- [`os\SDL_AppQuit`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4663) — Задать реализуемую приложением точку завершения для `SDL_MAIN_USE_CALLBACKS`.
- [`os\SDL_CreateEnvironment`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4789) — Создать набор переменных окружения.
- [`os\SDL_DestroyEnvironment`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4862) — Уничтожить набор переменных окружения.
- [`os\SDL_EnterAppMainCallbacks`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4909) — Предоставить SDL точку входа для `SDL_MAIN_USE_CALLBACKS`.
- [`os\SDL_GDKSuspendComplete`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4942) — Уведомить через callback приложения, что приостановку можно продолжить.
- [`os\SDL_GetAndroidJNIEnv`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5025) — Получить окружение Java Native Interface текущего потока Android.
- [`os\SDL_GetEnvironment`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5104) — Получить окружение процесса.
- [`os\SDL_GetEnvironmentVariable`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5105) — Получить значение переменной окружения.
- [`os\SDL_GetEnvironmentVariables`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5106) — Получить все переменные окружения.
- [`os\SDL_IsMainThread`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5508)
- [`os\SDL_RegisterApp`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5743) — Зарегистрировать класс окон Win32 для SDL.
- [`os\SDL_RunApp`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5841) — Запустить приложение SDL через `mainFunction`, при необходимости выполнив до вызова инициализацию для платформы, а после возврата — очистку.
- [`os\SDL_RunOnMainThread`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5843) — Вызвать функцию в главном потоке при обработке событий.
- [`os\SDL_SetEnvironmentVariable`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5904) — Задать значение переменной окружения.
- [`os\SDL_SetMainReady`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5944) — Подготовить инициализацию через `SDL_Init()`, когда точкой входа служит не `SDL_main()`.
- [`os\SDL_UnregisterApp`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6107) — Отменить регистрацию класса окон Win32, выполненную через `SDL_RegisterApp`.
- [`os\SDL_UnsetEnvironmentVariable`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6108) — Удалить переменную окружения.
- [`os\SDL_getenv`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6234) — Получить значение переменной окружения.
- [`os\SDL_getenv_unsafe`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6235) — Получить значение переменной окружения.
- [`os\SDL_main`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6297) — Задать реализуемую приложением функцию входа в программу.
- [`os\SDL_setenv_unsafe`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6328) — Задать значение переменной окружения.
- [`os\SDL_unsetenv_unsafe`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6387) — Удалить переменную окружения.
- [`os\apr_env_delete`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L331) — Удалить переменную окружения.
- [`os\apr_env_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L332) — Получить значение переменной окружения.
- [`os\apr_env_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L333) — Задать значение переменной окружения.
- [`os\apr_os_proc_mutex_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L504) — Преобразовать mutex процессов из типа APR в тип ОС.
- [`os\apr_os_proc_mutex_get_ex`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L505) — Преобразовать mutex процессов из типа APR в тип ОС и получить используемый APR механизм.
- [`os\apr_os_proc_mutex_put`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L506) — Преобразовать mutex процессов из типа ОС в тип APR.
- [`os\apr_os_proc_mutex_put_ex`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L507) — Преобразовать mutex процессов из типа ОС в тип APR с указанным механизмом.
- [`os\gb_dll_proc_address`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L453)
- [`os\gb_exit`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L458)
- [`os\gb_set_env`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L609)
- [`os\gb_unset_env`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L680)

<a id="purpose-libraries"></a>
## Динамические модули

- [`os\SDL_LoadFunction`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5566) — Найти адрес функции по имени в разделяемом объекте.
- [`os\SDL_LoadObject`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5567) — Динамически загрузить разделяемый объект.
- [`os\SDL_UnloadObject`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6097) — Выгрузить разделяемый объект из памяти.
- [`os\apr_dso_error`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L321) — Получить дополнительные сведения об ошибке функции DSO.
- [`os\apr_dso_load`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L322) — Загрузить динамическую библиотеку DSO.
- [`os\apr_dso_sym`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L323) — Загрузить символ по дескриптору DSO.
- [`os\apr_dso_unload`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L324) — Закрыть динамически загруженную библиотеку DSO.
- [`os\apr_os_dso_handle_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L491) — Преобразовать дескриптор DSO из типа APR в тип ОС.
- [`os\apr_os_dso_handle_put`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L492) — Преобразовать дескриптор DSO из типа ОС в тип APR.

<a id="purpose-platform"></a>
## Сведения о платформе

- [`os\SDL_GetAndroidActivity`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5020) — Получить Java-экземпляр класса Activity приложения Android.
- [`os\SDL_GetAndroidCachePath`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5021) — Получить путь к кешу данных приложения Android.
- [`os\SDL_GetAndroidExternalStoragePath`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5022) — Получить путь к внешнему хранилищу приложения Android.
- [`os\SDL_GetAndroidExternalStorageState`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5023) — Получить текущее состояние внешнего хранилища приложения Android.
- [`os\SDL_GetAndroidInternalStoragePath`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5024) — Получить путь к внутреннему хранилищу приложения Android.
- [`os\SDL_GetAndroidSDKVersion`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5026) — Получить уровень API Android текущего устройства.
- [`os\SDL_GetCPUCacheLineSize`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5055) — Определить размер строки кеша L1 процессора.
- [`os\SDL_GetDXGIOutputInfo`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5083) — Получить индексы адаптера и выхода DXGI для указанного дисплея.
- [`os\SDL_GetDirect3D9AdapterIndex`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5093) — Получить индекс адаптера D3D9 для указанного дисплея.
- [`os\SDL_GetGDKDefaultUser`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5112) — Получить ссылку на дескриптор пользователя GDK по умолчанию.
- [`os\SDL_GetGDKTaskQueue`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5113) — Получить ссылку на дескриптор глобальной очереди асинхронных задач GDK, при необходимости инициализировав её.
- [`os\SDL_GetNumLogicalCPUCores`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5243) — Получить число доступных логических ядер процессора.
- [`os\SDL_GetPowerInfo`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5259) — Получить текущие сведения об электропитании.
- [`os\SDL_GetRevision`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5305) — Получить редакцию кода библиотеки SDL, с которой скомпонована программа.
- [`os\SDL_GetSIMDAlignment`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5306) — Получить выравнивание, необходимое системе для выделения памяти SIMD.
- [`os\SDL_GetSandbox`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5307) — Получить сведения о среде песочницы приложения, если она есть.
- [`os\SDL_GetSystemPageSize`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5337) — Получить размер страницы памяти.
- [`os\SDL_GetSystemRAM`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5338) — Получить объём оперативной памяти системы.
- [`os\SDL_GetVersion`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5371) — Получить версию SDL, с которой скомпонована программа.
- [`os\SDL_HasARMSIMD`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5432) — Проверить поддержку ARM SIMD (ARMv6) процессором.
- [`os\SDL_HasAVX`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5433) — Проверить поддержку AVX процессором.
- [`os\SDL_HasAVX2`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5434) — Проверить поддержку AVX2 процессором.
- [`os\SDL_HasAVX512F`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5435) — Проверить поддержку базового набора AVX-512F процессором.
- [`os\SDL_HasAltiVec`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5436) — Проверить поддержку AltiVec процессором.
- [`os\SDL_HasLASX`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5448) — Проверить поддержку LASX (LOONGARCH SIMD) процессором.
- [`os\SDL_HasLSX`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5449) — Проверить поддержку LSX (LOONGARCH SIMD) процессором.
- [`os\SDL_HasMMX`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5450) — Проверить поддержку MMX процессором.
- [`os\SDL_HasNEON`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5452) — Проверить поддержку NEON (ARM SIMD) процессором.
- [`os\SDL_HasSSE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5457) — Проверить поддержку SSE процессором.
- [`os\SDL_HasSSE2`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5458) — Проверить поддержку SSE2 процессором.
- [`os\SDL_HasSSE3`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5459) — Проверить поддержку SSE3 процессором.
- [`os\SDL_HasSSE41`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5460) — Проверить поддержку SSE4.1 процессором.
- [`os\SDL_HasSSE42`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5461) — Проверить поддержку SSE4.2 процессором.
- [`os\SDL_InitSubSystem`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5492) — Инициализировать библиотеку SDL.
- [`os\SDL_IsChromebook`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5502) — Проверить, работает ли приложение на Chromebook.
- [`os\SDL_IsDeXMode`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5503) — Проверить, работает ли приложение на док-станции Samsung DeX.
- [`os\SDL_IsTV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5512) — Проверить, является ли текущее устройство телевизором.
- [`os\SDL_IsTablet`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5513) — Проверить, является ли текущее устройство планшетом.
- [`os\SDL_OnApplicationDidChangeStatusBarOrientation`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5637) — Сообщить об `onApplicationDidChangeStatusBarOrientation` из приложения iOS с внешней обработкой событий.
- [`os\SDL_OnApplicationDidEnterBackground`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5638) — Сообщить об `onApplicationDidEnterBackground` из приложения iOS с внешней обработкой событий.
- [`os\SDL_OnApplicationDidEnterForeground`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5639) — Сообщить об `onApplicationDidBecomeActive` из приложения iOS с внешней обработкой событий.
- [`os\SDL_OnApplicationDidReceiveMemoryWarning`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5640) — Сообщить об `onApplicationDidReceiveMemoryWarning` из приложения iOS с внешней обработкой событий.
- [`os\SDL_OnApplicationWillEnterBackground`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5641) — Сообщить об `onApplicationWillResignActive` из приложения iOS с внешней обработкой событий.
- [`os\SDL_OnApplicationWillEnterForeground`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5642) — Сообщить об `onApplicationWillEnterForeground` из приложения iOS с внешней обработкой событий.
- [`os\SDL_OnApplicationWillTerminate`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5644) — Сообщить об `onApplicationWillTerminate` из приложения iOS с внешней обработкой событий.
- [`os\SDL_QuitSubSystem`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5693) — Завершить работу указанных подсистем SDL.
- [`os\SDL_RequestAndroidPermission`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5825) — Асинхронно запросить разрешения во время выполнения.
- [`os\SDL_SendAndroidBackButton`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5867) — Выполнить системное действие кнопки «Назад» Android.
- [`os\SDL_SendAndroidMessage`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5868) — Отправить пользовательскую команду в `SDLActivity`.
- [`os\SDL_SetLinuxThreadPriority`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5938) — Задать значение UNIX `nice` для потока.
- [`os\SDL_SetLinuxThreadPriorityAndPolicy`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5939) — Задать приоритет планирования потока, отличный от уровня `nice`, и политику планирования.
- [`os\SDL_SetWindowsMessageHook`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6017) — Задать callback для каждого сообщения Windows, вызываемый перед `TranslateMessage()`.
- [`os\SDL_SetX11EventHook`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6018) — Задать callback для каждого события X11.
- [`os\SDL_SetiOSAnimationCallback`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6019)
- [`os\SDL_SetiOSEventPump`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6020) — Включить или выключить обработку очереди событий SDL в Apple iOS.
- [`os\SDL_ShowAndroidToast`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6023) — Показать всплывающее уведомление Android.
- [`os\apr_version`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L860)
- [`os\apr_version_string`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L861)
- [`os\apu_version`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L474)
- [`os\apu_version_string`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L475)
- [`os\gb_is_power_of_two`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L512)
- [`os\gb_platform_destroy`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L550)
- [`os\gb_platform_display`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L551)
- [`os\gb_platform_get_clipboard_text`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L552)
- [`os\gb_platform_has_clipboard_text`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L553)
- [`os\gb_platform_hide_window`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L554)
- [`os\gb_platform_init_with_opengl`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L555)
- [`os\gb_platform_init_with_software`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L556)
- [`os\gb_platform_make_opengl_context_current`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L557)
- [`os\gb_platform_set_clipboard_text`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L558)
- [`os\gb_platform_set_controller_vibration`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L559)
- [`os\gb_platform_set_mouse_position`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L560)
- [`os\gb_platform_set_window_position`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L561)
- [`os\gb_platform_set_window_title`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L562)
- [`os\gb_platform_show_cursor`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L563)
- [`os\gb_platform_show_window`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L564)
- [`os\gb_platform_toggle_borderless`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L565)
- [`os\gb_platform_toggle_fullscreen`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L566)
- [`os\gb_platform_update`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L567)

<a id="purpose-timing"></a>
## Время, задержки и планирование

- [`os\SDL_GetLogPriority`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5221) — Получить приоритет указанной категории журнала.
- [`os\SDL_SetHintWithPriority`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5928) — Задать `hint` с указанным приоритетом.
- [`os\SDL_SetLogPriority`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5942) — Задать приоритет указанной категории журнала.
- [`os\SDL_SetLogPriorityPrefix`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5943) — Задать префикс сообщений журнала указанного приоритета.
- [`os\apr_os_exp_time_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L493) — Получить календарные компоненты времени в формате платформы.
- [`os\apr_os_exp_time_put`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L494) — Преобразовать календарные компоненты времени в формат APR.
- [`os\apr_os_imp_time_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L499) — Получить числовое значение времени в формате платформы.
- [`os\apr_os_imp_time_put`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L500) — Преобразовать числовое значение времени в формат APR.
- [`os\gb_sleep_ms`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L614)
- [`os\gb_utc_time_now`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L682)
- [`os\gb_yield`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L700)
- [`os\gb_yield_thread`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L701)

<a id="purpose-hooks"></a>
## Сигналы, события и callback

- [`os\SDL_AddHintCallback`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4641) — Добавить функцию наблюдения за указанным `hint`.
- [`os\SDL_ClearError`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4742) — Очистить предыдущее сообщение об ошибке этого потока.
- [`os\SDL_GetError`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5107) — Получить сообщение о последней ошибке текущего потока.
- [`os\SDL_GetHint`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5177) — Получить значение `hint`.
- [`os\SDL_GetHintBoolean`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5178) — Получить булево значение параметра `hint`.
- [`os\SDL_LogError`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5588) — Записать сообщение с приоритетом `SDL_LOG_PRIORITY_ERROR`.
- [`os\SDL_OutOfMemory`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5660) — Установить ошибку выделения памяти.
- [`os\SDL_RemoveHintCallback`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5757) — Удалить функцию наблюдения за указанным `hint`.
- [`os\SDL_ResetHint`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5828) — Сбросить `hint` к значению по умолчанию.
- [`os\SDL_ResetHints`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5829) — Сбросить все `hint` к значениям по умолчанию.
- [`os\SDL_SetError`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5905) — Задать сообщение об ошибке SDL для текущего потока.
- [`os\SDL_SetErrorV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5906) — Задать сообщение об ошибке SDL для текущего потока.
- [`os\SDL_SetHint`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5927) — Задать `hint` с обычным приоритетом.
- [`os\apr_hook_debug_show`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L289) — Вывести все сведения о текущем обработчике.
- [`os\apr_hook_deregister_all`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L290) — Удалить все зарегистрированные функции.
- [`os\apr_hook_sort_all`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L291) — Упорядочить все функции, зарегистрированные для указанного обработчика.
- [`os\apr_hook_sort_register`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L292) — Зарегистрировать обработчик для последующего упорядочивания.
- [`os\apr_optional_hook_add`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L344)
- [`os\apr_optional_hook_get`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L345)
- [`os\apr_strerror`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L762)

<a id="purpose-initialization"></a>
## Инициализация и завершение

- [`os\SDL_GetAppMetadataProperty`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5027) — Получить метаданные приложения.
- [`os\SDL_GetDefaultLogOutputFunction`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5090) — Получить функцию вывода журнала по умолчанию.
- [`os\SDL_GetLogOutputFunction`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5220) — Получить текущую функцию вывода журнала.
- [`os\SDL_Init`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5490) — Инициализировать библиотеку SDL.
- [`os\SDL_Quit`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5692) — Завершить работу всех инициализированных подсистем.
- [`os\SDL_ResetLogPriorities`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5831) — Сбросить все приоритеты к значениям по умолчанию.
- [`os\SDL_SetAppMetadata`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5881) — Задать основные метаданные приложения.
- [`os\SDL_SetAppMetadataProperty`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5882) — Задать метаданные приложения набором свойств.
- [`os\SDL_SetLogOutputFunction`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5940) — Заменить функцию вывода журнала по умолчанию своей функцией.
- [`os\SDL_SetLogPriorities`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5941) — Задать приоритет всех категорий журнала.
- [`os\SDL_WasInit`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6157) — Получить маску указанных подсистем, которые сейчас инициализированы.
- [`os\apr_app_initialize`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L254) — Подготовить нормализованные `argc`, `argv` и при необходимости `env` с учётом особенностей платформы: служб Win32, кодовых страниц и сигналов.
- [`os\apr_initialize`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L457) — Инициализировать внутренние структуры данных APR.
- [`os\apr_ldap_get_option`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L293) — Получить параметр LDAP в APR.
- [`os\apr_ldap_info`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L294) — Получить сведения о LDAP в APR.
- [`os\apr_ldap_init`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L295) — Инициализировать LDAP в APR.
- [`os\apr_ldap_rebind_init`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L300) — Инициализировать блокировку повторной привязки LDAP в APR.
- [`os\apr_ldap_set_option`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L302) — Задать параметр LDAP в APR.
- [`os\apr_ldap_ssl_deinit`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L303) — Завершить работу SSL для LDAP в APR.
- [`os\apr_ldap_ssl_init`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L304)
- [`os\apr_skiplist_destroy`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L698) — Удалить каждый элемент списка с пропусками.
- [`os\apr_skiplist_init`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L706) — Создать новый список с пропусками.
- [`os\apr_skiplist_set_compare`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L723) — Задать функции сравнения для поиска в списке с пропусками.
- [`os\apr_skiplist_set_preheight`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L724) — Задать максимальную высоту списка с пропусками.
- [`os\apr_terminate`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L791) — Освободить внутренние структуры APR, которые не освобождаются автоматически. После работы с APR нужно вызвать `apr_terminate` по одному разу на каждый вызов `apr_initialize()` или `apr_app_initialize()`.
- [`os\apr_terminate2`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L792) — Освободить внутренние структуры APR, которые не освобождаются автоматически, как в `apr_terminate()`; после работы с APR нужно вызвать `apr_terminate()` или `apr_terminate2`.
- [`os\gb_affinity_destroy`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L352)
- [`os\gb_affinity_init`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L353)
- [`os\gb_affinity_set`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L354)
- [`os\gb_affinity_thread_count_for_core`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L355)
- [`os\gb_count_set_bits`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L447)
- [`os\gb_scratch_memory_init`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L602)
- [`os\gb_video_mode_get_desktop`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L691)
- [`os\gb_video_mode_get_fullscreen_modes`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L692)

<a id="purpose-support"></a>
## Системные вспомогательные операции

- [`os\SDL_Log`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5585) — Записать сообщение с категорией `SDL_LOG_CATEGORY_APPLICATION` и приоритетом `SDL_LOG_PRIORITY_INFO`.
- [`os\SDL_LogCritical`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5586) — Записать сообщение с приоритетом `SDL_LOG_PRIORITY_CRITICAL`.
- [`os\SDL_LogDebug`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5587) — Записать сообщение с приоритетом `SDL_LOG_PRIORITY_DEBUG`.
- [`os\SDL_LogInfo`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5591) — Записать сообщение с приоритетом `SDL_LOG_PRIORITY_INFO`.
- [`os\SDL_LogMessage`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5592) — Записать сообщение с указанными категорией и приоритетом.
- [`os\SDL_LogMessageV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5593) — Записать сообщение с указанными категорией и приоритетом.
- [`os\SDL_LogTrace`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5599) — Записать сообщение с приоритетом `SDL_LOG_PRIORITY_TRACE`.
- [`os\SDL_LogVerbose`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5600) — Записать сообщение с приоритетом `SDL_LOG_PRIORITY_VERBOSE`.
- [`os\SDL_LogWarn`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5601) — Записать сообщение с приоритетом `SDL_LOG_PRIORITY_WARN`.
- [`os\apr_dynamic_fn_register`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L287)
- [`os\apr_dynamic_fn_retrieve`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L288)
- [`os\apr_generate_random_bytes`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L405)
- [`os\apr_gid_compare`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L415)
- [`os\apr_gid_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L417) — Получить `groupid` по имени группы.
- [`os\apr_gid_name_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L418) — Получить имя группы по `groupid`.
- [`os\apr_ldap_is_ldap_url`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L296) — Проверить, является ли URL адресом LDAP: `ldap://`.
- [`os\apr_ldap_is_ldapi_url`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L297) — Проверить, является ли URL адресом LDAP через сокет: `ldapi://`.
- [`os\apr_ldap_is_ldaps_url`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L298) — Проверить, является ли URL адресом LDAP через SSL: `ldaps://`.
- [`os\apr_ldap_rebind_add`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L299) — Добавить запись повторной привязки LDAP через `rebind_add` в APR.
- [`os\apr_ldap_rebind_remove`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L301) — Удалить запись повторной привязки LDAP через `rebind_remove` в APR.
- [`os\apr_ldap_url_parse`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L305) — Разобрать URL LDAP.
- [`os\apr_ldap_url_parse_ext`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L306) — Разобрать URL LDAP.
- [`os\apr_os_default_encoding`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L488) — Получить имя системной кодировки по умолчанию.
- [`os\apr_os_dir_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L489) — Преобразовать каталог из типа APR в тип ОС.
- [`os\apr_os_dir_put`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L490) — Преобразовать каталог из типа ОС в тип APR.
- [`os\apr_os_file_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L495) — Преобразовать файл из типа APR в тип ОС.
- [`os\apr_os_file_put`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L496)
- [`os\apr_os_global_mutex_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L498)
- [`os\apr_os_locale_encoding`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L501) — Получить имя кодировки текущей локали.
- [`os\apr_os_pipe_put`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L502) — Преобразовать файл из типа ОС в тип APR.
- [`os\apr_os_pipe_put_ex`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L503) — Преобразовать файл из типа ОС в тип APR.
- [`os\apr_os_shm_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L508) — Преобразовать общую память из типа APR в тип ОС.
- [`os\apr_os_shm_put`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L509) — Преобразовать общую память из типа ОС в тип APR.
- [`os\apr_os_sock_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L510) — Преобразовать сокет из типа APR в тип ОС.
- [`os\apr_os_sock_make`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L511) — Создать сокет из существующего дескриптора, локального и удалённого адресов.
- [`os\apr_os_sock_put`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L512) — Преобразовать сокет из типа ОС в тип APR.
- [`os\apr_os_thread_current`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L513) — Получить идентификатор потока.
- [`os\apr_os_thread_equal`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L514) — Сравнить два идентификатора потоков.
- [`os\apr_os_thread_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L515) — Преобразовать поток из типа APR в тип ОС.
- [`os\apr_os_thread_put`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L516) — Преобразовать поток из типа ОС в тип APR.
- [`os\apr_os_threadkey_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L517)
- [`os\apr_os_threadkey_put`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L518)
- [`os\apr_os_uuid_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L519)
- [`os\apr_skiplist_add`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L693) — Добавить элемент в список с пропусками с текущей функцией сравнения, разрешая дубликаты.
- [`os\apr_skiplist_add_compare`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L694) — Добавить элемент в список с пропусками с указанной функцией сравнения, разрешая дубликаты.
- [`os\apr_skiplist_add_index`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L695) — Задать функции сравнения для индексации и перестроить индекс.
- [`os\apr_skiplist_alloc`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L696) — Выделить память тем же способом, что и список с пропусками.
- [`os\apr_skiplist_element`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L699)
- [`os\apr_skiplist_find`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L700)
- [`os\apr_skiplist_find_compare`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L701)
- [`os\apr_skiplist_free`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L702) — Освободить память тем же способом, что и список с пропусками.
- [`os\apr_skiplist_getlist`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L704)
- [`os\apr_skiplist_height`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L705)
- [`os\apr_skiplist_insert`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L707) — Вставить элемент в список с пропусками с текущей функцией сравнения, если такого элемента ещё нет.
- [`os\apr_skiplist_insert_compare`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L708) — Вставить элемент в список с пропусками с указанной функцией сравнения, если такого элемента ещё нет.
- [`os\apr_skiplist_last`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L709)
- [`os\apr_skiplist_last_compare`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L710)
- [`os\apr_skiplist_merge`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L711) — Объединить два списка с пропусками.
- [`os\apr_skiplist_next`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L712)
- [`os\apr_skiplist_peek`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L713)
- [`os\apr_skiplist_pop`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L714)
- [`os\apr_skiplist_preheight`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L715)
- [`os\apr_skiplist_previous`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L716)
- [`os\apr_skiplist_remove`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L717)
- [`os\apr_skiplist_remove_all`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L718) — Удалить все элементы списка с пропусками.
- [`os\apr_skiplist_remove_compare`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L719)
- [`os\apr_skiplist_remove_node`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L720) — Удалить узел из списка с пропусками.
- [`os\apr_skiplist_replace`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L721) — Добавить элемент в список с пропусками с текущей функцией сравнения, удаляя существующие дубликаты.
- [`os\apr_skiplist_replace_compare`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L722) — Добавить элемент в список с пропусками с указанной функцией сравнения, удаляя существующие дубликаты.
- [`os\apr_skiplist_size`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L725)
- [`os\apr_uid_compare`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L851)
- [`os\apr_uid_current`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L853) — Получить `userid` и `groupid` вызывающего процесса.
- [`os\apr_uid_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L854) — Получить `userid` и `groupid` по имени пользователя.
- [`os\apr_uid_homepath_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L855) — Получить домашний каталог указанного пользователя.
- [`os\apr_uid_name_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L856) — Получить имя пользователя по `userid`.
- [`os\gb_align_forward`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L356)
- [`os\gb_assert_handler`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L391)
- [`os\gb_binary_search`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L422)
- [`os\gb_char_first_occurence`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L435)
- [`os\gb_char_is_alpha`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L436)
- [`os\gb_char_is_alphanumeric`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L437)
- [`os\gb_char_is_digit`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L438)
- [`os\gb_char_is_hex_digit`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L439)
- [`os\gb_char_is_space`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L440)
- [`os\gb_char_last_occurence`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L441)
- [`os\gb_char_to_lower`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L442)
- [`os\gb_char_to_upper`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L443)
- [`os\gb_default_resize_align`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L450)
- [`os\gb_digit_to_int`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L451)
- [`os\gb_dll_load`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L452)
- [`os\gb_dll_unload`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L454)
- [`os\gb_endian_swap16`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L455)
- [`os\gb_endian_swap32`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L456)
- [`os\gb_endian_swap64`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L457)
- [`os\gb_hex_digit_to_int`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L503)
- [`os\gb_i64_to_str`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L507)
- [`os\gb_key_state_update`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L514)
- [`os\gb_lfence`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L516)
- [`os\gb_mfence`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L530)
- [`os\gb_pointer_add`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L568)
- [`os\gb_pointer_add_const`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L569)
- [`os\gb_pointer_diff`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L570)
- [`os\gb_pointer_sub`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L571)
- [`os\gb_pointer_sub_const`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L572)
- [`os\gb_rdtsc`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L595)
- [`os\gb_reverse`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L598)
- [`os\gb_scratch_allocator`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L600)
- [`os\gb_scratch_allocator_proc`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L601)
- [`os\gb_scratch_memory_is_in_use`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L603)
- [`os\gb_sfence`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L610)
- [`os\gb_shuffle`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L611)
- [`os\gb_temp_arena_memory_begin`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L665)
- [`os\gb_temp_arena_memory_end`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L666)
- [`os\gb_u64_to_str`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L677)
- [`os\gb_ucs2_to_utf8`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L678)
- [`os\gb_ucs2_to_utf8_buf`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L679)
- [`os\gb_video_mode`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L690)
- [`os\gb_video_mode_is_valid`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L693)
- [`os\gb_vm_alloc`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L696)
- [`os\gb_vm_free`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L697)
- [`os\gb_vm_purge`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L698)
- [`os\gb_vm_trim`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L699)
- [`os\gb_zero_size`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L704)
- [`os\memchr`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L865)
- [`os\strcasecmp`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L867)
- [`os\strncasecmp`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L869)

<a id="example-capi_c74dca6e262e96e0"></a>
### Пример: `os\gb_char_to_lower`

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

[Пример и проверка результата](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx)

[Все группы операторов](../operators.ru.md)
