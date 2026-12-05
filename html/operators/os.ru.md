# Операционная система

Операционная система — библиотеки Apache APR, Apache APR-util, gb и SDL 3.

[Все группы операторов](../operators.ru.md)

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

- `os\SDL_AppEvent` — Задать реализуемую приложением точку обработки событий для `SDL_MAIN_USE_CALLBACKS`.
- `os\SDL_AppInit` — Задать реализуемую приложением начальную точку входа для `SDL_MAIN_USE_CALLBACKS`.
- `os\SDL_AppIterate` — Задать реализуемую приложением точку выполнения итерации для `SDL_MAIN_USE_CALLBACKS`.
- `os\SDL_AppQuit` — Задать реализуемую приложением точку завершения для `SDL_MAIN_USE_CALLBACKS`.
- `os\SDL_EnterAppMainCallbacks` — Предоставить SDL точку входа для `SDL_MAIN_USE_CALLBACKS`.
- `os\SDL_IsMainThread`
- `os\SDL_RegisterApp` — Зарегистрировать класс окон Win32 для SDL.
- `os\SDL_RunApp` — Запустить приложение SDL через `mainFunction`, при необходимости выполнив до вызова инициализацию для платформы, а после возврата — очистку.
- `os\SDL_RunOnMainThread` — Вызвать функцию в главном потоке при обработке событий.
- `os\SDL_SetMainReady` — Подготовить инициализацию через `SDL_Init()`, когда точкой входа служит не `SDL_main()`.
- `os\SDL_UnregisterApp` — Отменить регистрацию класса окон Win32, выполненную через `SDL_RegisterApp`.
- `os\SDL_main` — Задать реализуемую приложением функцию входа в программу.

### Окружение и свойства приложения

Именованные параметры хранят значения окружения, настройки и свойства приложения.

- `os\SDL_CreateEnvironment` — Создать набор переменных окружения.
- `os\SDL_DestroyEnvironment` — Уничтожить набор переменных окружения.
- `os\SDL_GetEnvironment` — Получить окружение процесса.
- `os\SDL_GetEnvironmentVariable` — Получить значение переменной окружения.
- `os\SDL_GetEnvironmentVariables` — Получить все переменные окружения.
- `os\SDL_SetEnvironmentVariable` — Задать значение переменной окружения.
- `os\SDL_UnsetEnvironmentVariable` — Удалить переменную окружения.
- `os\SDL_getenv` — Получить значение переменной окружения.
- `os\SDL_getenv_unsafe` — Получить значение переменной окружения.
- `os\SDL_setenv_unsafe` — Задать значение переменной окружения.
- `os\SDL_unsetenv_unsafe` — Удалить переменную окружения.
- `os\apr_env_delete` — Удалить переменную окружения.
- `os\apr_env_get` — Получить значение переменной окружения.
- `os\apr_env_set` — Задать значение переменной окружения.
- `os\gb_set_env`
- `os\gb_unset_env`

### Платформа и возможности процессора

Запросы возвращают свойства текущей платформы, устройств и доступных наборов инструкций.

- `os\SDL_GDKSuspendComplete` — Уведомить через callback приложения, что приостановку можно продолжить.
- `os\SDL_GetAndroidJNIEnv` — Получить окружение Java Native Interface текущего потока Android.

### Создание и завершение процессов

Процесс запускают с аргументами и окружением; отдельные методы читают его потоки и ожидают завершения.

- `os\apr_os_proc_mutex_get` — Преобразовать mutex процессов из типа APR в тип ОС.
- `os\apr_os_proc_mutex_get_ex` — Преобразовать mutex процессов из типа APR в тип ОС и получить используемый APR механизм.
- `os\apr_os_proc_mutex_put` — Преобразовать mutex процессов из типа ОС в тип APR.
- `os\apr_os_proc_mutex_put_ex` — Преобразовать mutex процессов из типа ОС в тип APR с указанным механизмом.
- `os\gb_dll_proc_address`

### Побайтовые и низкоуровневые операции

Методы преобразуют значения, адреса и диапазоны памяти, используемые системными службами.

- `os\gb_exit`

<a id="purpose-libraries"></a>
## Динамические модули

Модуль загружают, находят в нём именованный символ и удерживают загруженным на время использования найденного адреса.

- `os\SDL_LoadFunction` — Найти адрес функции по имени в разделяемом объекте.
- `os\SDL_LoadObject` — Динамически загрузить разделяемый объект.
- `os\SDL_UnloadObject` — Выгрузить разделяемый объект из памяти.
- `os\apr_dso_error` — Получить дополнительные сведения об ошибке функции DSO.
- `os\apr_dso_load` — Загрузить динамическую библиотеку DSO.
- `os\apr_dso_sym` — Загрузить символ по дескриптору DSO.
- `os\apr_dso_unload` — Закрыть динамически загруженную библиотеку DSO.
- `os\apr_os_dso_handle_get` — Преобразовать дескриптор DSO из типа APR в тип ОС.
- `os\apr_os_dso_handle_put` — Преобразовать дескриптор DSO из типа ОС в тип APR.

<a id="purpose-platform"></a>
## Сведения о платформе

Запросы возвращают особенности текущей ОС, процессора и платформенных ресурсов.

### Платформа и возможности процессора

Запросы возвращают свойства текущей платформы, устройств и доступных наборов инструкций.

- `os\SDL_GetAndroidActivity` — Получить Java-экземпляр класса Activity приложения Android.
- `os\SDL_GetAndroidCachePath` — Получить путь к кешу данных приложения Android.
- `os\SDL_GetAndroidExternalStoragePath` — Получить путь к внешнему хранилищу приложения Android.
- `os\SDL_GetAndroidExternalStorageState` — Получить текущее состояние внешнего хранилища приложения Android.
- `os\SDL_GetAndroidInternalStoragePath` — Получить путь к внутреннему хранилищу приложения Android.
- `os\SDL_GetAndroidSDKVersion` — Получить уровень API Android текущего устройства.
- `os\SDL_GetCPUCacheLineSize` — Определить размер строки кеша L1 процессора.
- `os\SDL_GetDXGIOutputInfo` — Получить индексы адаптера и выхода DXGI для указанного дисплея.
- `os\SDL_GetDirect3D9AdapterIndex` — Получить индекс адаптера D3D9 для указанного дисплея.
- `os\SDL_GetGDKDefaultUser` — Получить ссылку на дескриптор пользователя GDK по умолчанию.
- `os\SDL_GetGDKTaskQueue` — Получить ссылку на дескриптор глобальной очереди асинхронных задач GDK, при необходимости инициализировав её.
- `os\SDL_GetPowerInfo` — Получить текущие сведения об электропитании.
- `os\SDL_GetRevision` — Получить редакцию кода библиотеки SDL, с которой скомпонована программа.
- `os\SDL_GetSIMDAlignment` — Получить выравнивание, необходимое системе для выделения памяти SIMD.
- `os\SDL_GetSystemPageSize` — Получить размер страницы памяти.
- `os\SDL_GetSystemRAM` — Получить объём оперативной памяти системы.
- `os\SDL_GetVersion` — Получить версию SDL, с которой скомпонована программа.
- `os\SDL_HasARMSIMD` — Проверить поддержку ARM SIMD (ARMv6) процессором.
- `os\SDL_HasAVX` — Проверить поддержку AVX процессором.
- `os\SDL_HasAVX2` — Проверить поддержку AVX2 процессором.
- `os\SDL_HasAVX512F` — Проверить поддержку базового набора AVX-512F процессором.
- `os\SDL_HasAltiVec` — Проверить поддержку AltiVec процессором.
- `os\SDL_HasLASX` — Проверить поддержку LASX (LOONGARCH SIMD) процессором.
- `os\SDL_HasLSX` — Проверить поддержку LSX (LOONGARCH SIMD) процессором.
- `os\SDL_HasMMX` — Проверить поддержку MMX процессором.
- `os\SDL_HasNEON` — Проверить поддержку NEON (ARM SIMD) процессором.
- `os\SDL_HasSSE` — Проверить поддержку SSE процессором.
- `os\SDL_HasSSE2` — Проверить поддержку SSE2 процессором.
- `os\SDL_HasSSE3` — Проверить поддержку SSE3 процессором.
- `os\SDL_HasSSE41` — Проверить поддержку SSE4.1 процессором.
- `os\SDL_HasSSE42` — Проверить поддержку SSE4.2 процессором.
- `os\SDL_RequestAndroidPermission` — Асинхронно запросить разрешения во время выполнения.
- `os\SDL_SendAndroidBackButton` — Выполнить системное действие кнопки «Назад» Android.
- `os\SDL_SendAndroidMessage` — Отправить пользовательскую команду в `SDLActivity`.
- `os\SDL_ShowAndroidToast` — Показать всплывающее уведомление Android.
- `os\gb_platform_destroy`
- `os\gb_platform_display`
- `os\gb_platform_get_clipboard_text`
- `os\gb_platform_has_clipboard_text`
- `os\gb_platform_hide_window`
- `os\gb_platform_init_with_opengl`
- `os\gb_platform_init_with_software`
- `os\gb_platform_make_opengl_context_current`
- `os\gb_platform_set_clipboard_text`
- `os\gb_platform_set_controller_vibration`
- `os\gb_platform_set_mouse_position`
- `os\gb_platform_set_window_position`
- `os\gb_platform_set_window_title`
- `os\gb_platform_show_cursor`
- `os\gb_platform_show_window`
- `os\gb_platform_toggle_borderless`
- `os\gb_platform_toggle_fullscreen`
- `os\gb_platform_update`

### Побайтовые и низкоуровневые операции

Методы преобразуют значения, адреса и диапазоны памяти, используемые системными службами.

- `os\SDL_GetSandbox` — Получить сведения о среде песочницы приложения, если она есть.
- `os\SDL_IsChromebook` — Проверить, работает ли приложение на Chromebook.
- `os\SDL_IsDeXMode` — Проверить, работает ли приложение на док-станции Samsung DeX.
- `os\SDL_IsTV` — Проверить, является ли текущее устройство телевизором.
- `os\SDL_IsTablet` — Проверить, является ли текущее устройство планшетом.
- `os\SDL_SetLinuxThreadPriority` — Задать значение UNIX `nice` для потока.
- `os\SDL_SetLinuxThreadPriorityAndPolicy` — Задать приоритет планирования потока, отличный от уровня `nice`, и политику планирования.
- `os\SDL_SetWindowsMessageHook` — Задать callback для каждого сообщения Windows, вызываемый перед `TranslateMessage()`.
- `os\SDL_SetX11EventHook` — Задать callback для каждого события X11.
- `os\SDL_SetiOSAnimationCallback`
- `os\SDL_SetiOSEventPump` — Включить или выключить обработку очереди событий SDL в Apple iOS.
- `os\apr_version`
- `os\apu_version`
- `os\gb_is_power_of_two`

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

- `os\SDL_InitSubSystem` — Инициализировать библиотеку SDL.
- `os\SDL_QuitSubSystem` — Завершить работу указанных подсистем SDL.

### Цикл жизни приложения

Точки входа и уведомления связывают запуск приложения, обработку событий и завершение.

- `os\SDL_OnApplicationDidChangeStatusBarOrientation` — Сообщить об `onApplicationDidChangeStatusBarOrientation` из приложения iOS с внешней обработкой событий.
- `os\SDL_OnApplicationDidEnterBackground` — Сообщить об `onApplicationDidEnterBackground` из приложения iOS с внешней обработкой событий.
- `os\SDL_OnApplicationDidEnterForeground` — Сообщить об `onApplicationDidBecomeActive` из приложения iOS с внешней обработкой событий.
- `os\SDL_OnApplicationDidReceiveMemoryWarning` — Сообщить об `onApplicationDidReceiveMemoryWarning` из приложения iOS с внешней обработкой событий.
- `os\SDL_OnApplicationWillEnterBackground` — Сообщить об `onApplicationWillResignActive` из приложения iOS с внешней обработкой событий.
- `os\SDL_OnApplicationWillEnterForeground` — Сообщить об `onApplicationWillEnterForeground` из приложения iOS с внешней обработкой событий.
- `os\SDL_OnApplicationWillTerminate` — Сообщить об `onApplicationWillTerminate` из приложения iOS с внешней обработкой событий.

### Символы, строки и преобразования

Вспомогательные функции сравнивают и преобразуют текстовые значения.

- `os\apr_version_string`
- `os\apu_version_string`

<a id="purpose-timing"></a>
## Время, задержки и планирование

Эти функции работают со временем и ожиданием; единицы и вид часов задаются контрактом конкретного метода.

- `os\SDL_SetHintWithPriority` — Задать `hint` с указанным приоритетом.
- `os\apr_os_exp_time_get` — Получить календарные компоненты времени в формате платформы.
- `os\apr_os_exp_time_put` — Преобразовать календарные компоненты времени в формат APR.
- `os\apr_os_imp_time_get` — Получить числовое значение времени в формате платформы.
- `os\apr_os_imp_time_put` — Преобразовать числовое значение времени в формат APR.
- `os\gb_sleep_ms`
- `os\gb_utc_time_now`
- `os\gb_yield`
- `os\gb_yield_thread`

<a id="purpose-hooks"></a>
## Сигналы, события и callback

Обработчик связывают с событием или изменением параметра и снимают регистрацию, когда его данные больше не доступны.

- `os\SDL_AddHintCallback` — Добавить функцию наблюдения за указанным `hint`.
- `os\SDL_GetHint` — Получить значение `hint`.
- `os\SDL_GetHintBoolean` — Получить булево значение параметра `hint`.
- `os\SDL_RemoveHintCallback` — Удалить функцию наблюдения за указанным `hint`.
- `os\SDL_ResetHint` — Сбросить `hint` к значению по умолчанию.
- `os\SDL_ResetHints` — Сбросить все `hint` к значениям по умолчанию.
- `os\SDL_SetError` — Задать сообщение об ошибке SDL для текущего потока.
- `os\SDL_SetErrorV` — Задать сообщение об ошибке SDL для текущего потока.
- `os\SDL_SetHint` — Задать `hint` с обычным приоритетом.
- `os\apr_hook_debug_show` — Вывести все сведения о текущем обработчике.
- `os\apr_hook_deregister_all` — Удалить все зарегистрированные функции.
- `os\apr_hook_sort_all` — Упорядочить все функции, зарегистрированные для указанного обработчика.
- `os\apr_hook_sort_register` — Зарегистрировать обработчик для последующего упорядочивания.
- `os\apr_optional_hook_add`
- `os\apr_optional_hook_get`
- `os\apr_strerror`

<a id="purpose-initialization"></a>
## Инициализация и завершение

Подготовка создаёт общие ресурсы приложения; завершение освобождает их после остановки использующих их операций.

### Окружение и свойства приложения

Именованные параметры хранят значения окружения, настройки и свойства приложения.

- `os\SDL_GetAppMetadataProperty` — Получить метаданные приложения.
- `os\SDL_SetAppMetadata` — Задать основные метаданные приложения.
- `os\SDL_SetAppMetadataProperty` — Задать метаданные приложения набором свойств.

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

- `os\SDL_Init` — Инициализировать библиотеку SDL.
- `os\SDL_Quit` — Завершить работу всех инициализированных подсистем.
- `os\SDL_WasInit` — Получить маску указанных подсистем, которые сейчас инициализированы.
- `os\apr_app_initialize` — Подготовить нормализованные `argc`, `argv` и при необходимости `env` с учётом особенностей платформы: служб Win32, кодовых страниц и сигналов.
- `os\apr_initialize` — Инициализировать внутренние структуры данных APR.
- `os\apr_terminate` — Освободить внутренние структуры APR, которые не освобождаются автоматически. После работы с APR нужно вызвать `apr_terminate` по одному разу на каждый вызов `apr_initialize()` или `apr_app_initialize()`.
- `os\apr_terminate2` — Освободить внутренние структуры APR, которые не освобождаются автоматически, как в `apr_terminate()`; после работы с APR нужно вызвать `apr_terminate()` или `apr_terminate2`.
- `os\gb_affinity_init`
- `os\gb_affinity_set`
- `os\gb_affinity_thread_count_for_core`

### Каталоги LDAP

Контекст и параметры LDAP подготавливают соединение и разбор адреса службы каталогов.

- `os\apr_ldap_get_option` — Получить параметр LDAP в APR.
- `os\apr_ldap_info` — Получить сведения о LDAP в APR.
- `os\apr_ldap_init` — Инициализировать LDAP в APR.
- `os\apr_ldap_rebind_init` — Инициализировать блокировку повторной привязки LDAP в APR.
- `os\apr_ldap_set_option` — Задать параметр LDAP в APR.
- `os\apr_ldap_ssl_deinit` — Завершить работу SSL для LDAP в APR.
- `os\apr_ldap_ssl_init`

### Упорядоченное хранение и поиск

Skip list хранит элементы в заданном порядке сравнения и поддерживает поиск, вставку и удаление.

- `os\apr_skiplist_destroy` — Удалить каждый элемент списка с пропусками.
- `os\apr_skiplist_init` — Создать новый список с пропусками.
- `os\apr_skiplist_set_compare` — Задать функции сравнения для поиска в списке с пропусками.
- `os\apr_skiplist_set_preheight` — Задать максимальную высоту списка с пропусками.

### Символы, строки и преобразования

Вспомогательные функции сравнивают и преобразуют текстовые значения.

- `os\gb_affinity_destroy`

### Побайтовые и низкоуровневые операции

Методы преобразуют значения, адреса и диапазоны памяти, используемые системными службами.

- `os\gb_count_set_bits`

### Выделение и изменение размера

Выделение задаёт размер блока; изменение размера учитывает допустимый способ сохранения его содержимого.

- `os\gb_scratch_memory_init`

### Платформа и возможности процессора

Запросы возвращают свойства текущей платформы, устройств и доступных наборов инструкций.

- `os\gb_video_mode_get_desktop`
- `os\gb_video_mode_get_fullscreen_modes`

<a id="purpose-support"></a>
## Системные вспомогательные операции

Дополнительные семейства обслуживают журнал, окружение и преобразования значений.

### Журнал и сообщения об ошибках

Категория и приоритет определяют запись журнала; сообщение об ошибке описывает последний отказ операции.

- `os\SDL_Log` — Записать сообщение с категорией `SDL_LOG_CATEGORY_APPLICATION` и приоритетом `SDL_LOG_PRIORITY_INFO`.
- `os\SDL_LogCritical` — Записать сообщение с приоритетом `SDL_LOG_PRIORITY_CRITICAL`.
- `os\SDL_LogDebug` — Записать сообщение с приоритетом `SDL_LOG_PRIORITY_DEBUG`.
- `os\SDL_LogInfo` — Записать сообщение с приоритетом `SDL_LOG_PRIORITY_INFO`.
- `os\SDL_LogMessage` — Записать сообщение с указанными категорией и приоритетом.
- `os\SDL_LogMessageV` — Записать сообщение с указанными категорией и приоритетом.
- `os\SDL_LogTrace` — Записать сообщение с приоритетом `SDL_LOG_PRIORITY_TRACE`.
- `os\SDL_LogVerbose` — Записать сообщение с приоритетом `SDL_LOG_PRIORITY_VERBOSE`.
- `os\SDL_LogWarn` — Записать сообщение с приоритетом `SDL_LOG_PRIORITY_WARN`.
- `os\SDL_GetNumLogicalCPUCores` — Получить число доступных логических ядер процессора.
- `os\SDL_GetLogPriority` — Получить приоритет указанной категории журнала.
- `os\SDL_SetLogPriority` — Задать приоритет указанной категории журнала.
- `os\SDL_SetLogPriorityPrefix` — Задать префикс сообщений журнала указанного приоритета.
- `os\SDL_ClearError` — Очистить предыдущее сообщение об ошибке этого потока.
- `os\SDL_GetError` — Получить сообщение о последней ошибке текущего потока.
- `os\SDL_LogError` — Записать сообщение с приоритетом `SDL_LOG_PRIORITY_ERROR`.
- `os\SDL_OutOfMemory` — Установить ошибку выделения памяти.
- `os\SDL_GetDefaultLogOutputFunction` — Получить функцию вывода журнала по умолчанию.
- `os\SDL_GetLogOutputFunction` — Получить текущую функцию вывода журнала.
- `os\SDL_ResetLogPriorities` — Сбросить все приоритеты к значениям по умолчанию.
- `os\SDL_SetLogOutputFunction` — Заменить функцию вывода журнала по умолчанию своей функцией.
- `os\SDL_SetLogPriorities` — Задать приоритет всех категорий журнала.

### Побайтовые и низкоуровневые операции

Методы преобразуют значения, адреса и диапазоны памяти, используемые системными службами.

- `os\apr_dynamic_fn_register`
- `os\apr_dynamic_fn_retrieve`
- `os\apr_generate_random_bytes`
- `os\gb_align_forward`
- `os\gb_assert_handler`
- `os\gb_binary_search`
- `os\gb_default_resize_align`
- `os\gb_dll_load`
- `os\gb_dll_unload`
- `os\gb_endian_swap16`
- `os\gb_endian_swap32`
- `os\gb_endian_swap64`
- `os\gb_key_state_update`
- `os\gb_lfence`
- `os\gb_mfence`
- `os\gb_pointer_add`
- `os\gb_pointer_add_const`
- `os\gb_pointer_diff`
- `os\gb_pointer_sub`
- `os\gb_pointer_sub_const`
- `os\gb_rdtsc`
- `os\gb_reverse`
- `os\gb_sfence`
- `os\gb_shuffle`
- `os\gb_vm_purge`
- `os\gb_vm_trim`
- `os\gb_zero_size`
- `os\memchr`

### Пользователи и группы

Идентификаторы и имена пользователя или группы преобразуются через сведения операционной системы.

- `os\apr_gid_compare`
- `os\apr_gid_get` — Получить `groupid` по имени группы.
- `os\apr_gid_name_get` — Получить имя группы по `groupid`.
- `os\apr_uid_compare`
- `os\apr_uid_current` — Получить `userid` и `groupid` вызывающего процесса.
- `os\apr_uid_get` — Получить `userid` и `groupid` по имени пользователя.
- `os\apr_uid_homepath_get` — Получить домашний каталог указанного пользователя.
- `os\apr_uid_name_get` — Получить имя пользователя по `userid`.

### Каталоги LDAP

Контекст и параметры LDAP подготавливают соединение и разбор адреса службы каталогов.

- `os\apr_ldap_is_ldap_url` — Проверить, является ли URL адресом LDAP: `ldap://`.
- `os\apr_ldap_is_ldapi_url` — Проверить, является ли URL адресом LDAP через сокет: `ldapi://`.
- `os\apr_ldap_is_ldaps_url` — Проверить, является ли URL адресом LDAP через SSL: `ldaps://`.
- `os\apr_ldap_rebind_add` — Добавить запись повторной привязки LDAP через `rebind_add` в APR.
- `os\apr_ldap_rebind_remove` — Удалить запись повторной привязки LDAP через `rebind_remove` в APR.
- `os\apr_ldap_url_parse` — Разобрать URL LDAP.
- `os\apr_ldap_url_parse_ext` — Разобрать URL LDAP.

### Платформенные дескрипторы

Преобразования связывают переносимое представление ресурса с его платформенным дескриптором.

- `os\apr_os_default_encoding` — Получить имя системной кодировки по умолчанию.
- `os\apr_os_dir_get` — Преобразовать каталог из типа APR в тип ОС.
- `os\apr_os_dir_put` — Преобразовать каталог из типа ОС в тип APR.
- `os\apr_os_file_get` — Преобразовать файл из типа APR в тип ОС.
- `os\apr_os_file_put`
- `os\apr_os_global_mutex_get`
- `os\apr_os_locale_encoding` — Получить имя кодировки текущей локали.
- `os\apr_os_pipe_put` — Преобразовать файл из типа ОС в тип APR.
- `os\apr_os_pipe_put_ex` — Преобразовать файл из типа ОС в тип APR.
- `os\apr_os_shm_get` — Преобразовать общую память из типа APR в тип ОС.
- `os\apr_os_shm_put` — Преобразовать общую память из типа ОС в тип APR.
- `os\apr_os_sock_get` — Преобразовать сокет из типа APR в тип ОС.
- `os\apr_os_sock_make` — Создать сокет из существующего дескриптора, локального и удалённого адресов.
- `os\apr_os_sock_put` — Преобразовать сокет из типа ОС в тип APR.
- `os\apr_os_thread_current` — Получить идентификатор потока.
- `os\apr_os_thread_equal` — Сравнить два идентификатора потоков.
- `os\apr_os_thread_get` — Преобразовать поток из типа APR в тип ОС.
- `os\apr_os_thread_put` — Преобразовать поток из типа ОС в тип APR.
- `os\apr_os_threadkey_get`
- `os\apr_os_threadkey_put`
- `os\apr_os_uuid_get`

### Упорядоченное хранение и поиск

Skip list хранит элементы в заданном порядке сравнения и поддерживает поиск, вставку и удаление.

- `os\apr_skiplist_add` — Добавить элемент в список с пропусками с текущей функцией сравнения, разрешая дубликаты.
- `os\apr_skiplist_add_compare` — Добавить элемент в список с пропусками с указанной функцией сравнения, разрешая дубликаты.
- `os\apr_skiplist_add_index` — Задать функции сравнения для индексации и перестроить индекс.
- `os\apr_skiplist_alloc` — Выделить память тем же способом, что и список с пропусками.
- `os\apr_skiplist_element`
- `os\apr_skiplist_find`
- `os\apr_skiplist_find_compare`
- `os\apr_skiplist_free` — Освободить память тем же способом, что и список с пропусками.
- `os\apr_skiplist_getlist`
- `os\apr_skiplist_height`
- `os\apr_skiplist_insert` — Вставить элемент в список с пропусками с текущей функцией сравнения, если такого элемента ещё нет.
- `os\apr_skiplist_insert_compare` — Вставить элемент в список с пропусками с указанной функцией сравнения, если такого элемента ещё нет.
- `os\apr_skiplist_last`
- `os\apr_skiplist_last_compare`
- `os\apr_skiplist_merge` — Объединить два списка с пропусками.
- `os\apr_skiplist_next`
- `os\apr_skiplist_peek`
- `os\apr_skiplist_pop`
- `os\apr_skiplist_preheight`
- `os\apr_skiplist_previous`
- `os\apr_skiplist_remove`
- `os\apr_skiplist_remove_all` — Удалить все элементы списка с пропусками.
- `os\apr_skiplist_remove_compare`
- `os\apr_skiplist_remove_node` — Удалить узел из списка с пропусками.
- `os\apr_skiplist_replace` — Добавить элемент в список с пропусками с текущей функцией сравнения, удаляя существующие дубликаты.
- `os\apr_skiplist_replace_compare` — Добавить элемент в список с пропусками с указанной функцией сравнения, удаляя существующие дубликаты.
- `os\apr_skiplist_size`

### Символы, строки и преобразования

Вспомогательные функции сравнивают и преобразуют текстовые значения.

- `os\gb_char_first_occurence`
- `os\gb_char_is_alpha`
- `os\gb_char_is_alphanumeric`
- `os\gb_char_is_digit`
- `os\gb_char_is_hex_digit`
- `os\gb_char_is_space`
- `os\gb_char_last_occurence`
- `os\gb_char_to_lower`
- `os\gb_char_to_upper`
- `os\gb_digit_to_int`
- `os\gb_hex_digit_to_int`
- `os\gb_i64_to_str`
- `os\gb_u64_to_str`
- `os\gb_ucs2_to_utf8`
- `os\gb_ucs2_to_utf8_buf`
- `os\strcasecmp`
- `os\strncasecmp`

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

- `os\gb_scratch_allocator`
- `os\gb_scratch_allocator_proc`
- `os\gb_scratch_memory_is_in_use`
- `os\gb_temp_arena_memory_begin`
- `os\gb_temp_arena_memory_end`
- `os\gb_vm_alloc`
- `os\gb_vm_free`

### Платформа и возможности процессора

Запросы возвращают свойства текущей платформы, устройств и доступных наборов инструкций.

- `os\gb_video_mode`
- `os\gb_video_mode_is_valid`

[Все группы операторов](../operators.ru.md)
