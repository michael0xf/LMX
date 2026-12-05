# Сетевые события

Сетевые события — библиотеки Apache APR и Libevent.

[Все группы операторов](../operators.ru.md)

Группа: `net\event`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| Libevent | [Справка](../../docs/core_catalog/bindings/network_extra_libevent.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/network_extra_libevent.lm3) | [Каталог](../../docs/core_catalog/catalog/network_extra_libevent.lmx) |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_apr.lmx) |

## Операции по назначению

| Раздел | Операций |
| --- | ---: |
| [Цикл событий и регистрация обработчиков](net-event--loop.ru.md) | 134 |
| [Буферы и потоковый ввод-вывод](net-event--buffers.ru.md) | 123 |
| [Разрешение имён](net-event--dns.ru.md) | 61 |
| [HTTP-серверы и запросы](net-event--http.ru.md) | 107 |

## Содержание

- [Приём соединений](#purpose-listeners)
- [Таймеры и время ожидания](#purpose-timers)
- [Сигналы](#purpose-signals)
- [Удалённые вызовы RPC](#purpose-rpc)

<a id="purpose-listeners"></a>
## Приём соединений

- [`net\event\evconnlistener_disable`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L265) — Остановить приём соединений в `evconnlistener`.
- [`net\event\evconnlistener_enable`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L266) — Повторно включить отключённый `evconnlistener`.
- [`net\event\evconnlistener_free`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L268) — Отключить и освободить `evconnlistener`.
- [`net\event\evconnlistener_get_base`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L269)
- [`net\event\evconnlistener_get_fd`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L270)
- [`net\event\evconnlistener_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L271) — Создать `evconnlistener` для прослушивания входящих TCP-соединений на указанном файловом дескрипторе.
- [`net\event\evconnlistener_new_bind`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L272) — Создать `evconnlistener` для прослушивания входящих TCP-соединений на указанном адресе.
- [`net\event\evconnlistener_set_cb`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L273) — Заменить callback слушателя на `cb`, а его `user_data` — на `arg`.
- [`net\event\evconnlistener_set_error_cb`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L274) — Задать callback ошибок `evconnlistener`.
- [`net\event\evutil_closesocket`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L603) — Закрыть сокет, полученный из `socket()` или `accept()`, необходимым платформенным вызовом.
- [`net\event\evutil_make_listen_socket_ipv6only`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L615) — Задать сокету режим привязки только IPv6, чтобы слушатель работал только с IPv6.
- [`net\event\evutil_make_listen_socket_reuseable`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L616) — Разрешить повторное использование прослушивающего сокета средствами платформы.
- [`net\event\evutil_make_listen_socket_reuseable_port`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L617) — Разрешить повторное использование прослушиваемого порта средствами платформы.
- [`net\event\evutil_make_socket_closeonexec`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L618) — Настроить закрытие сокета после успешного выполнения одной из функций `exec*()` средствами платформы.
- [`net\event\evutil_make_socket_nonblocking`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L619) — Перевести сокет в неблокирующий режим средствами платформы.
- [`net\event\evutil_make_tcp_listen_socket_deferred`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L620) — По возможности настроить TCP-слушатель так, чтобы `accept()` откладывался до появления данных для чтения.
- [`net\event\evutil_socket_error_to_string`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L631) — Преобразовать ошибку сокета в строку.
- [`net\event\evutil_socket_geterror`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L633)
- [`net\event\evutil_socketpair`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L635) — Создать два соединённых друг с другом сокета.

<a id="purpose-timers"></a>
## Таймеры и время ожидания

- [`net\event\apr_wait_for_io_or_timeout`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L864) — Дождаться операции ввода-вывода или истечения тайм-аута.
- [`net\event\event_base_init_common_timeout`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L357) — Подготовить `event_base` к большому числу тайм-аутов одинаковой длительности.
- [`net\event\event_gettime_monotonic`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L401) — Получить текущее монотонное время из таймера `event_base`.
- [`net\event\event_remove_timer`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L414) — Удалить таймер ожидающего события, сохранив само событие.
- [`net\event\evtag_marshal_timeval`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L570)
- [`net\event\evtag_unmarshal_timeval`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L580)
- [`net\event\evutil_gettime_monotonic`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L609) — Получить текущее монотонное время из `evutil_monotonic_timer`, настроенного через `evutil_configure_monotonic_time()`.
- [`net\event\evutil_monotonic_timer_free`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L621) — Освободить `evutil_monotonic_timer`, созданный через `evutil_monotonic_timer_new()`.
- [`net\event\evutil_monotonic_timer_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L622) — Создать `evutil_monotonic_timer` для `evutil_configure_monotonic_time()` и `evutil_gettime_monotonic()`.

<a id="purpose-signals"></a>
## Сигналы

- [`net\event\event_base_active_by_signal`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L341) — Активировать все ожидающие сигналы с заданным номером.

<a id="purpose-rpc"></a>
## Удалённые вызовы RPC

- [`net\event\evrpc_add_hook`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L529) — Добавить обработчик в базу или пул RPC.
- [`net\event\evrpc_free`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L530) — Освободить базу `evrpc`.
- [`net\event\evrpc_get_reply`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L531)
- [`net\event\evrpc_get_request`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L532) — Получить доступ к запросу и ответу.
- [`net\event\evrpc_hook_add_meta`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L533) — Добавить метаданные к запросу.
- [`net\event\evrpc_hook_find_meta`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L534) — Получить ранее прикреплённые метаданные.
- [`net\event\evrpc_hook_get_connection`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L535)
- [`net\event\evrpc_init`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L536) — Создать базу RPC для приёма RPC-запросов.
- [`net\event\evrpc_make_request`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L537) — Выполнить RPC-запрос на основе переданного контекста.
- [`net\event\evrpc_make_request_ctx`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L538)
- [`net\event\evrpc_pool_add_connection`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L539) — Добавить в пул соединение для отправки RPC.
- [`net\event\evrpc_pool_free`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L540) — Освободить пул RPC-соединений.
- [`net\event\evrpc_pool_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L541) — Создать пул RPC-соединений.
- [`net\event\evrpc_pool_remove_connection`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L542) — Удалить соединение из пула.
- [`net\event\evrpc_pool_set_timeout`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L543) — Задать время в секундах, за которое запрос должен завершиться.
- [`net\event\evrpc_register_generic`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L544)
- [`net\event\evrpc_register_rpc`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L545) — Зарегистрировать RPC на сервере через низкоуровневый интерфейс.
- [`net\event\evrpc_remove_hook`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L546) — Удалить ранее добавленный обработчик.
- [`net\event\evrpc_request_done`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L547) — Завершить ответ сервера на RPC-запрос.
- [`net\event\evrpc_request_get_pool`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L548)
- [`net\event\evrpc_request_set_cb`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L549)
- [`net\event\evrpc_request_set_pool`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L550)
- [`net\event\evrpc_resume_request`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L551) — Возобновить приостановленный запрос.
- [`net\event\evrpc_send_request_generic`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L552)
- [`net\event\evrpc_unregister_rpc`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L553)

[Все группы операторов](../operators.ru.md)
