# Цикл событий и регистрация обработчиков

Цикл событий и регистрация обработчиков — библиотеки Apache APR и Libevent.

[Все группы операторов](../operators.ru.md) · [Сетевые события](net-event.ru.md)

Группа: `net\event`.

Регистрация связывает источник события, условие готовности и callback. Один цикл может обслуживать много источников; остановка цикла завершает ожидание, а удаление события снимает конкретную регистрацию.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Libevent | [Справка](../../docs/core_catalog/bindings/network_extra_libevent.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/network_extra_libevent.lm3) | Переносимая обработка событий и буферный ввод-вывод. evbuffer владеет очередью байтов независимо от сокета. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. |

<a id="purpose-loop"></a>
## Цикл событий и регистрация обработчиков

### Ожидание готовности

Регистрация задаёт набор наблюдаемых источников; ожидание возвращает готовые события.

- `net\event\apr_poll` — Опросить дескрипторы из структуры `poll`.
- `net\event\apr_poll_method_defname`
- `net\event\apr_pollcb_add` — Добавить сокет или файловый дескриптор в `pollcb`.
- `net\event\apr_pollcb_create` — Настроить объект `pollcb`.
- `net\event\apr_pollcb_create_ex` — Настроить объект `pollcb`.
- `net\event\apr_pollcb_method_name`
- `net\event\apr_pollcb_poll` — Ожидать активности дескрипторов в `pollcb`.
- `net\event\apr_pollcb_remove` — Удалить дескриптор из `pollcb`.
- `net\event\apr_pollcb_wakeup` — Прервать заблокированный вызов `apr_pollcb_poll()`.
- `net\event\apr_pollset_add` — Добавить сокет или файловый дескриптор в `pollset`.
- `net\event\apr_pollset_create` — Настроить объект `pollset`.
- `net\event\apr_pollset_create_ex` — Настроить объект `pollset`.
- `net\event\apr_pollset_destroy` — Уничтожить объект `pollset`.
- `net\event\apr_pollset_method_name`
- `net\event\apr_pollset_poll` — Ожидать активности дескрипторов в `pollset`.
- `net\event\apr_pollset_remove` — Удалить дескриптор из `pollset`.
- `net\event\apr_pollset_wakeup` — Прервать заблокированный вызов `apr_pollset_poll()`.

### Регистрация и выполнение событий

Событие связывает источник с обработчиком и базой, в которой оно обслуживается.

- `net\event\event_active`
- `net\event\event_add` — Добавить событие в набор ожидающих событий.
- `net\event\event_assign` — Подготовить ранее выделенную структуру события к добавлению.
- `net\event\event_config_avoid_method` — Добавить в конфигурацию механизм событий, которого следует избегать.
- `net\event\event_config_free` — Освободить всю память объекта конфигурации событий.
- `net\event\event_config_new` — Создать объект конфигурации событий.
- `net\event\event_config_require_features` — Задать требуемую приложением возможность механизма событий.
- `net\event\event_config_set_flag` — Задать флаги, определяющие инициализируемые части `event_base` и их поведение.
- `net\event\event_config_set_max_dispatch_interval` — Задать интервал времени или число callback, после которых база событий должна проверять новые события.
- `net\event\event_config_set_num_cpus_hint` — Задать подсказку о числе CPU в системе.
- `net\event\event_debug_unassign` — В режиме отладки сообщить Libevent, что событие больше не считается назначенным.
- `net\event\event_del` — Удалить событие из набора отслеживаемых событий.
- `net\event\event_del_block` — Удалить событие как `event_del()`, обязательно дождавшись его callback в другом потоке, в том числе при флаге `EV_FINALIZE`.
- `net\event\event_del_noblock` — Удалить событие как `event_del()`, не ожидая его callback в другом потоке, в том числе без флага `EV_FINALIZE`.
- `net\event\event_dispatch`
- `net\event\event_enable_debug_logging` — Включить отладочный журнал с отправкой записей обработчику по умолчанию.
- `net\event\event_enable_debug_mode` — Включить дополнительные ресурсоёмкие отладочные проверки Libevent.
- `net\event\event_finalize`
- `net\event\event_free` — Освободить `struct event *`, возвращённый `event_new()`.
- `net\event\event_free_finalize`
- `net\event\event_get_assignment` — Извлечь все аргументы, использованные при создании события.
- `net\event\event_get_base` — Получить `event_base`, связанную с событием.
- `net\event\event_get_callback`
- `net\event\event_get_callback_arg`
- `net\event\event_get_events`
- `net\event\event_get_fd` — Получить сокет или сигнал, назначенный событию, либо -1 при отсутствии сокета.
- `net\event\event_get_method`
- `net\event\event_get_priority`
- `net\event\event_get_struct_event_size`
- `net\event\event_get_supported_methods` — Получить все механизмы уведомлений о событиях, поддерживаемые Libevent.
- `net\event\event_get_version` — Получить версию Libevent.
- `net\event\event_get_version_number`
- `net\event\event_init`
- `net\event\event_initialized` — Проверить, может ли структура события быть инициализированной.
- `net\event\event_loop`
- `net\event\event_loopbreak`
- `net\event\event_loopexit`
- `net\event\event_new` — Выделить и настроить новую структуру события, готовую к добавлению.
- `net\event\event_once`
- `net\event\event_pending` — Проверить, ожидает ли событие выполнения или запланировано ли оно.
- `net\event\event_priority_init`
- `net\event\event_priority_set` — Назначить приоритет событию.
- `net\event\event_reinit` — Повторно инициализировать базу событий после `fork`.
- `net\event\event_self_cbarg`
- `net\event\event_set`
- `net\event\event_set_fatal_callback` — Переопределить поведение Libevent при неисправимой внутренней ошибке.
- `net\event\event_set_log_callback` — Перенаправить сообщения журнала Libevent.
- `net\event\event_set_mem_functions` — Переопределить функции управления памятью Libevent.
- `net\event\libevent_global_shutdown` — Освободить все глобальные ресурсы, выделенные Libevent.

### База и цикл событий

База удерживает регистрации и запускает обработку готовых событий.

- `net\event\event_base_active_by_fd` — Активировать все ожидающие события для заданных `fd` и маски событий.
- `net\event\event_base_dispatch`
- `net\event\event_base_dump_events` — Записать понятное человеку описание всех добавленных и активных событий в указанный поток `stdio`.
- `net\event\event_base_foreach_event` — Обойти все добавленные или активные события цикла и вызвать заданный callback для каждого.
- `net\event\event_base_free` — Освободить `event_base` и всю связанную с ней память.
- `net\event\event_base_free_nofinalize` — Освободить базу событий как `event_base_free`, не вызывая финализаторы.
- `net\event\event_base_get_features`
- `net\event\event_base_get_max_events` — Получить максимальное число событий в `event_base` согласно флагам.
- `net\event\event_base_get_method` — Получить используемый Libevent механизм уведомлений ядра о событиях.
- `net\event\event_base_get_npriorities` — Получить число различных приоритетов событий.
- `net\event\event_base_get_num_events` — Получить число событий в `event_base` согласно флагам.
- `net\event\event_base_get_running_event` — При вызове внутри callback события получить это событие.
- `net\event\event_base_gettimeofday_cached` — Записать текущее время в `tv`: использовать кеш в `base`, если он есть, иначе вызвать `gettimeofday()` или `clock_gettime()`.
- `net\event\event_base_got_break` — Проверить, запрошено ли немедленное прерывание цикла через `event_base_loopbreak()`.
- `net\event\event_base_got_exit` — Проверить, запрошен ли выход из цикла через `event_base_loopexit()`.
- `net\event\event_base_loop` — Дождаться активных событий и выполнить их callback.
- `net\event\event_base_loopbreak` — Немедленно прервать активный `event_base_loop()`.
- `net\event\event_base_loopcontinue` — Потребовать от активного `event_base_loop()` немедленно проверить новые события.
- `net\event\event_base_loopexit` — Выйти из цикла событий через указанное время.
- `net\event\event_base_new` — Создать `event_base` для работы с Libevent.
- `net\event\event_base_new_with_config` — Инициализировать API событий.
- `net\event\event_base_once` — Запланировать однократное событие.
- `net\event\event_base_priority_init` — Задать число различных приоритетов событий.
- `net\event\event_base_set` — Связать событие с другой базой событий.
- `net\event\event_base_update_cache_time` — Обновить `cached_tv` в `base` текущим временем.

### Ошибки и возможности

Код и текст ошибки описывают исход операции; сведения о возможностях помогают выбрать поддерживаемую форму.

- `net\event\evtag_consume`
- `net\event\evtag_encode_int` — Закодировать целое и записать его в `evbuffer`.
- `net\event\evtag_encode_int64`
- `net\event\evtag_init`
- `net\event\evtag_marshal`
- `net\event\evtag_marshal_int`
- `net\event\evtag_marshal_int64`
- `net\event\evtag_marshal_string`
- `net\event\evtag_payload_length`
- `net\event\evtag_peek`
- `net\event\evtag_peek_length`
- `net\event\evtag_unmarshal`
- `net\event\evtag_unmarshal_fixed`
- `net\event\evtag_unmarshal_header` — Декодировать заголовок и вернуть длину полезной нагрузки.
- `net\event\evtag_unmarshal_int`
- `net\event\evtag_unmarshal_int64`
- `net\event\evtag_unmarshal_string`
- `net\event\evthread_enable_lock_debugging` — Включить отладочные оболочки для текущих callback блокировок.
- `net\event\evthread_enable_lock_debuging`
- `net\event\evthread_make_base_notifiable` — Обеспечить безопасное пробуждение базы событий из другого потока или обработчика сигнала.
- `net\event\evthread_set_condition_callbacks` — Задать функции условных переменных для Libevent.
- `net\event\evthread_set_id_callback` — Задать функцию получения идентификатора потока.
- `net\event\evthread_set_lock_callbacks` — Задать функции блокировок для Libevent.
- `net\event\evthread_use_pthreads` — Настроить Libevent на использование блокировок и идентификаторов потоков Pthreads.
- `net\event\evthread_use_windows_threads` — Настроить Libevent на использование встроенных блокировок и идентификаторов потоков Windows.
- `net\event\evutil_ascii_strcasecmp` — Сравнить строки как `strcasecmp`, используя ASCII независимо от локали.
- `net\event\evutil_ascii_strncasecmp` — Сравнить строки как `strncasecmp`, используя ASCII независимо от локали.
- `net\event\evutil_date_rfc1123` — Отформатировать дату по RFC 1123, используемому в HTTP.
- `net\event\evutil_gai_strerror`
- `net\event\evutil_snprintf` — Переносимый эквивалент `snprintf` с возвращаемым значением по C99.
- `net\event\evutil_strtoll` — Разобрать 64-битное значение из строки.
- `net\event\evutil_vsnprintf` — Переносимый эквивалент `vsnprintf` с возвращаемым значением по правилам `snprintf` в C99.

### Таймеры и время

Таймер планирует обработку после заданного интервала; запросы времени помогают определить следующий шаг.

- `net\event\evutil_configure_monotonic_time` — Настроить `evutil_monotonic_timer`; допустимы флаги `EV_MONOT_PRECISE` и `EV_MONOT_FALLBACK`.
- `net\event\evutil_gettimeofday`

### Соединение и его состояние

Создание, привязка адреса и connect или listen подготавливают соединение к обмену.

- `net\event\evutil_inet_ntop` — Переносимый эквивалент `inet_ntop`.
- `net\event\evutil_inet_pton` — Переносимый эквивалент `inet_pton`.
- `net\event\evutil_inet_pton_scope` — Преобразовать адрес как в `inet_pton`, включая разбор областей IPv6.
- `net\event\evutil_parse_sockaddr_port` — Разобрать IPv4- или IPv6-адрес с необязательным портом из строки.
- `net\event\evutil_sockaddr_cmp` — Сравнить два `sockaddr`: вернуть 0 при равенстве, отрицательное значение, если `sa1` предшествует `sa2`, и положительное, если следует за ним.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

- `net\event\evutil_secure_rng_add_bytes` — Добавить случайные байты в начальное состояние генератора.
- `net\event\evutil_secure_rng_get_bytes` — Создать n байтов криптографически стойких псевдослучайных данных и записать в `buf`.
- `net\event\evutil_secure_rng_init` — При необходимости инициализировать стойкий генератор случайных чисел; вернуть 0 при успехе или -1 при ошибке.
- `net\event\evutil_secure_rng_set_urandom_device_file` — Задать файл вместо `/dev/urandom` для инициализации стойкого генератора псевдослучайных чисел.

[Все группы операторов](../operators.ru.md) · [Сетевые события](net-event.ru.md)
