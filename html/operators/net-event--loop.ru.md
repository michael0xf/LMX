# Цикл событий и регистрация обработчиков

Цикл событий и регистрация обработчиков — библиотеки Apache APR и Libevent.

[Все группы операторов](../operators.ru.md) · [Сетевые события](net-event.ru.md)

Группа: `net\event`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| Libevent | [Справка](../../docs/core_catalog/bindings/network_extra_libevent.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/network_extra_libevent.lm3) | [Каталог](../../docs/core_catalog/catalog/network_extra_libevent.lmx) |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_apr.lmx) |

<a id="purpose-loop"></a>
## Цикл событий и регистрация обработчиков

- [`net\event\apr_poll`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L550) — Опросить дескрипторы из структуры `poll`.
- [`net\event\apr_poll_method_defname`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L551)
- [`net\event\apr_pollcb_add`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L552) — Добавить сокет или файловый дескриптор в `pollcb`.
- [`net\event\apr_pollcb_create`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L554) — Настроить объект `pollcb`.
- [`net\event\apr_pollcb_create_ex`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L555) — Настроить объект `pollcb`.
- [`net\event\apr_pollcb_method_name`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L556)
- [`net\event\apr_pollcb_poll`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L557) — Ожидать активности дескрипторов в `pollcb`.
- [`net\event\apr_pollcb_remove`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L558) — Удалить дескриптор из `pollcb`.
- [`net\event\apr_pollcb_wakeup`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L559) — Прервать заблокированный вызов `apr_pollcb_poll()`.
- [`net\event\apr_pollset_add`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L560) — Добавить сокет или файловый дескриптор в `pollset`.
- [`net\event\apr_pollset_create`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L561) — Настроить объект `pollset`.
- [`net\event\apr_pollset_create_ex`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L562) — Настроить объект `pollset`.
- [`net\event\apr_pollset_destroy`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L563) — Уничтожить объект `pollset`.
- [`net\event\apr_pollset_method_name`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L564)
- [`net\event\apr_pollset_poll`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L565) — Ожидать активности дескрипторов в `pollset`.
- [`net\event\apr_pollset_remove`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L566) — Удалить дескриптор из `pollset`.
- [`net\event\apr_pollset_wakeup`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L567) — Прервать заблокированный вызов `apr_pollset_poll()`.
- [`net\event\event_active`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L337)
- [`net\event\event_add`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L338) — Добавить событие в набор ожидающих событий.
- [`net\event\event_assign`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L339) — Подготовить ранее выделенную структуру события к добавлению.
- [`net\event\event_base_active_by_fd`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L340) — Активировать все ожидающие события для заданных `fd` и маски событий.
- [`net\event\event_base_dispatch`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L342)
- [`net\event\event_base_dump_events`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L343) — Записать понятное человеку описание всех добавленных и активных событий в указанный поток `stdio`.
- [`net\event\event_base_foreach_event`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L344) — Обойти все добавленные или активные события цикла и вызвать заданный callback для каждого.
- [`net\event\event_base_free`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L346) — Освободить `event_base` и всю связанную с ней память.
- [`net\event\event_base_free_nofinalize`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L347) — Освободить базу событий как `event_base_free`, не вызывая финализаторы.
- [`net\event\event_base_get_features`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L348)
- [`net\event\event_base_get_max_events`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L349) — Получить максимальное число событий в `event_base` согласно флагам.
- [`net\event\event_base_get_method`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L350) — Получить используемый Libevent механизм уведомлений ядра о событиях.
- [`net\event\event_base_get_npriorities`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L351) — Получить число различных приоритетов событий.
- [`net\event\event_base_get_num_events`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L352) — Получить число событий в `event_base` согласно флагам.
- [`net\event\event_base_get_running_event`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L353) — При вызове внутри callback события получить это событие.
- [`net\event\event_base_gettimeofday_cached`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L354) — Записать текущее время в `tv`: использовать кеш в `base`, если он есть, иначе вызвать `gettimeofday()` или `clock_gettime()`.
- [`net\event\event_base_got_break`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L355) — Проверить, запрошено ли немедленное прерывание цикла через `event_base_loopbreak()`.
- [`net\event\event_base_got_exit`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L356) — Проверить, запрошен ли выход из цикла через `event_base_loopexit()`.
- [`net\event\event_base_loop`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L358) — Дождаться активных событий и выполнить их callback.
- [`net\event\event_base_loopbreak`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L359) — Немедленно прервать активный `event_base_loop()`.
- [`net\event\event_base_loopcontinue`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L360) — Потребовать от активного `event_base_loop()` немедленно проверить новые события.
- [`net\event\event_base_loopexit`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L361) — Выйти из цикла событий через указанное время.
- [`net\event\event_base_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L362) — Создать `event_base` для работы с Libevent.
- [`net\event\event_base_new_with_config`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L363) — Инициализировать API событий.
- [`net\event\event_base_once`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L364) — Запланировать однократное событие.
- [`net\event\event_base_priority_init`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L365) — Задать число различных приоритетов событий.
- [`net\event\event_base_set`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L366) — Связать событие с другой базой событий.
- [`net\event\event_base_update_cache_time`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L367) — Обновить `cached_tv` в `base` текущим временем.
- [`net\event\event_config_avoid_method`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L369) — Добавить в конфигурацию механизм событий, которого следует избегать.
- [`net\event\event_config_free`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L370) — Освободить всю память объекта конфигурации событий.
- [`net\event\event_config_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L371) — Создать объект конфигурации событий.
- [`net\event\event_config_require_features`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L372) — Задать требуемую приложением возможность механизма событий.
- [`net\event\event_config_set_flag`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L373) — Задать флаги, определяющие инициализируемые части `event_base` и их поведение.
- [`net\event\event_config_set_max_dispatch_interval`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L374) — Задать интервал времени или число callback, после которых база событий должна проверять новые события.
- [`net\event\event_config_set_num_cpus_hint`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L375) — Задать подсказку о числе CPU в системе.
- [`net\event\event_debug_unassign`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L376) — В режиме отладки сообщить Libevent, что событие больше не считается назначенным.
- [`net\event\event_del`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L377) — Удалить событие из набора отслеживаемых событий.
- [`net\event\event_del_block`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L378) — Удалить событие как `event_del()`, обязательно дождавшись его callback в другом потоке, в том числе при флаге `EV_FINALIZE`.
- [`net\event\event_del_noblock`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L379) — Удалить событие как `event_del()`, не ожидая его callback в другом потоке, в том числе без флага `EV_FINALIZE`.
- [`net\event\event_dispatch`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L380)
- [`net\event\event_enable_debug_logging`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L381) — Включить отладочный журнал с отправкой записей обработчику по умолчанию.
- [`net\event\event_enable_debug_mode`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L382) — Включить дополнительные ресурсоёмкие отладочные проверки Libevent.
- [`net\event\event_finalize`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L384)
- [`net\event\event_free`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L386) — Освободить `struct event *`, возвращённый `event_new()`.
- [`net\event\event_free_finalize`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L387)
- [`net\event\event_get_assignment`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L388) — Извлечь все аргументы, использованные при создании события.
- [`net\event\event_get_base`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L389) — Получить `event_base`, связанную с событием.
- [`net\event\event_get_callback`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L390)
- [`net\event\event_get_callback_arg`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L391)
- [`net\event\event_get_events`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L392)
- [`net\event\event_get_fd`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L393) — Получить сокет или сигнал, назначенный событию, либо -1 при отсутствии сокета.
- [`net\event\event_get_method`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L394)
- [`net\event\event_get_priority`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L395)
- [`net\event\event_get_struct_event_size`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L397)
- [`net\event\event_get_supported_methods`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L398) — Получить все механизмы уведомлений о событиях, поддерживаемые Libevent.
- [`net\event\event_get_version`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L399) — Получить версию Libevent.
- [`net\event\event_get_version_number`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L400)
- [`net\event\event_init`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L402)
- [`net\event\event_initialized`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L403) — Проверить, может ли структура события быть инициализированной.
- [`net\event\event_loop`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L405)
- [`net\event\event_loopbreak`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L406)
- [`net\event\event_loopexit`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L407)
- [`net\event\event_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L408) — Выделить и настроить новую структуру события, готовую к добавлению.
- [`net\event\event_once`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L409)
- [`net\event\event_pending`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L410) — Проверить, ожидает ли событие выполнения или запланировано ли оно.
- [`net\event\event_priority_init`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L411)
- [`net\event\event_priority_set`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L412) — Назначить приоритет событию.
- [`net\event\event_reinit`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L413) — Повторно инициализировать базу событий после `fork`.
- [`net\event\event_self_cbarg`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L415)
- [`net\event\event_set`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L416)
- [`net\event\event_set_fatal_callback`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L417) — Переопределить поведение Libevent при неисправимой внутренней ошибке.
- [`net\event\event_set_log_callback`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L418) — Перенаправить сообщения журнала Libevent.
- [`net\event\event_set_mem_functions`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L419) — Переопределить функции управления памятью Libevent.
- [`net\event\evtag_consume`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L561)
- [`net\event\evtag_encode_int`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L562) — Закодировать целое и записать его в `evbuffer`.
- [`net\event\evtag_encode_int64`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L563)
- [`net\event\evtag_init`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L564)
- [`net\event\evtag_marshal`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L565)
- [`net\event\evtag_marshal_int`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L567)
- [`net\event\evtag_marshal_int64`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L568)
- [`net\event\evtag_marshal_string`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L569)
- [`net\event\evtag_payload_length`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L571)
- [`net\event\evtag_peek`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L572)
- [`net\event\evtag_peek_length`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L573)
- [`net\event\evtag_unmarshal`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L574)
- [`net\event\evtag_unmarshal_fixed`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L575)
- [`net\event\evtag_unmarshal_header`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L576) — Декодировать заголовок и вернуть длину полезной нагрузки.
- [`net\event\evtag_unmarshal_int`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L577)
- [`net\event\evtag_unmarshal_int64`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L578)
- [`net\event\evtag_unmarshal_string`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L579)
- [`net\event\evthread_enable_lock_debugging`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L581) — Включить отладочные оболочки для текущих callback блокировок.
- [`net\event\evthread_enable_lock_debuging`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L582)
- [`net\event\evthread_make_base_notifiable`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L583) — Обеспечить безопасное пробуждение базы событий из другого потока или обработчика сигнала.
- [`net\event\evthread_set_condition_callbacks`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L584) — Задать функции условных переменных для Libevent.
- [`net\event\evthread_set_id_callback`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L585) — Задать функцию получения идентификатора потока.
- [`net\event\evthread_set_lock_callbacks`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L586) — Задать функции блокировок для Libevent.
- [`net\event\evthread_use_pthreads`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L587) — Настроить Libevent на использование блокировок и идентификаторов потоков Pthreads.
- [`net\event\evthread_use_windows_threads`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L588) — Настроить Libevent на использование встроенных блокировок и идентификаторов потоков Windows.
- [`net\event\evutil_ascii_strcasecmp`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L601) — Сравнить строки как `strcasecmp`, используя ASCII независимо от локали.
- [`net\event\evutil_ascii_strncasecmp`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L602) — Сравнить строки как `strncasecmp`, используя ASCII независимо от локали.
- [`net\event\evutil_configure_monotonic_time`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L604) — Настроить `evutil_monotonic_timer`; допустимы флаги `EV_MONOT_PRECISE` и `EV_MONOT_FALLBACK`.
- [`net\event\evutil_date_rfc1123`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L605) — Отформатировать дату по RFC 1123, используемому в HTTP.
- [`net\event\evutil_gai_strerror`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L607)
- [`net\event\evutil_gettimeofday`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L610)
- [`net\event\evutil_inet_ntop`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L612) — Переносимый эквивалент `inet_ntop`.
- [`net\event\evutil_inet_pton`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L613) — Переносимый эквивалент `inet_pton`.
- [`net\event\evutil_inet_pton_scope`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L614) — Преобразовать адрес как в `inet_pton`, включая разбор областей IPv6.
- [`net\event\evutil_parse_sockaddr_port`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L624) — Разобрать IPv4- или IPv6-адрес с необязательным портом из строки.
- [`net\event\evutil_secure_rng_add_bytes`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L625) — Добавить случайные байты в начальное состояние генератора.
- [`net\event\evutil_secure_rng_get_bytes`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L626) — Создать n байтов криптографически стойких псевдослучайных данных и записать в `buf`.
- [`net\event\evutil_secure_rng_init`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L627) — При необходимости инициализировать стойкий генератор случайных чисел; вернуть 0 при успехе или -1 при ошибке.
- [`net\event\evutil_secure_rng_set_urandom_device_file`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L628) — Задать файл вместо `/dev/urandom` для инициализации стойкого генератора псевдослучайных чисел.
- [`net\event\evutil_snprintf`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L629) — Переносимый эквивалент `snprintf` с возвращаемым значением по C99.
- [`net\event\evutil_sockaddr_cmp`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L630) — Сравнить два `sockaddr`: вернуть 0 при равенстве, отрицательное значение, если `sa1` предшествует `sa2`, и положительное, если следует за ним.
- [`net\event\evutil_strtoll`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L636) — Разобрать 64-битное значение из строки.
- [`net\event\evutil_vsnprintf`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L642) — Переносимый эквивалент `vsnprintf` с возвращаемым значением по правилам `snprintf` в C99.
- [`net\event\libevent_global_shutdown`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L646) — Освободить все глобальные ресурсы, выделенные Libevent.

[Все группы операторов](../operators.ru.md) · [Сетевые события](net-event.ru.md)
