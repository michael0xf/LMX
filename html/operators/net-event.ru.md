# Сетевые события

Сетевые события — библиотеки Apache APR и Libevent.

[Все группы операторов](../operators.ru.md)

Группа: `net\event`.

Цикл событий ожидает готовности сокетов, таймеров и сигналов и вызывает назначенные обработчики. База событий удерживает регистрации; приложение добавляет события, запускает цикл и удаляет регистрации перед освобождением их данных.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Libevent | [Справка](../../docs/core_catalog/bindings/network_extra_libevent.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/network_extra_libevent.lm3) | Переносимая обработка событий и буферный ввод-вывод. evbuffer владеет очередью байтов независимо от сокета. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. |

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

Listener следит за входящими подключениями и передаёт принятое соединение обработчику.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

- `net\event\evconnlistener_disable` — Остановить приём соединений в `evconnlistener`.
- `net\event\evconnlistener_enable` — Повторно включить отключённый `evconnlistener`.
- `net\event\evconnlistener_set_cb` — Заменить callback слушателя на `cb`, а его `user_data` — на `arg`.
- `net\event\evconnlistener_set_error_cb` — Задать callback ошибок `evconnlistener`.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

- `net\event\evconnlistener_free` — Отключить и освободить `evconnlistener`.
- `net\event\evutil_closesocket` — Закрыть сокет, полученный из `socket()` или `accept()`, необходимым платформенным вызовом.
- `net\event\evutil_make_socket_closeonexec` — Настроить закрытие сокета после успешного выполнения одной из функций `exec*()` средствами платформы.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

- `net\event\evconnlistener_get_base`
- `net\event\evconnlistener_get_fd`
- `net\event\evutil_socket_geterror`

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

- `net\event\evconnlistener_new` — Создать `evconnlistener` для прослушивания входящих TCP-соединений на указанном файловом дескрипторе.
- `net\event\evconnlistener_new_bind` — Создать `evconnlistener` для прослушивания входящих TCP-соединений на указанном адресе.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

- `net\event\evutil_make_listen_socket_ipv6only` — Задать сокету режим привязки только IPv6, чтобы слушатель работал только с IPv6.
- `net\event\evutil_make_listen_socket_reuseable` — Разрешить повторное использование прослушивающего сокета средствами платформы.
- `net\event\evutil_make_listen_socket_reuseable_port` — Разрешить повторное использование прослушиваемого порта средствами платформы.
- `net\event\evutil_make_socket_nonblocking` — Перевести сокет в неблокирующий режим средствами платформы.
- `net\event\evutil_make_tcp_listen_socket_deferred` — По возможности настроить TCP-слушатель так, чтобы `accept()` откладывался до появления данных для чтения.
- `net\event\evutil_socket_error_to_string` — Преобразовать ошибку сокета в строку.
- `net\event\evutil_socketpair` — Создать два соединённых друг с другом сокета.

<a id="purpose-timers"></a>
## Таймеры и время ожидания

Срок ожидания определяет следующий вызов обработчика или завершение ожидающей операции.

- `net\event\apr_wait_for_io_or_timeout` — Дождаться операции ввода-вывода или истечения тайм-аута.
- `net\event\event_base_init_common_timeout` — Подготовить `event_base` к большому числу тайм-аутов одинаковой длительности.
- `net\event\event_gettime_monotonic` — Получить текущее монотонное время из таймера `event_base`.
- `net\event\event_remove_timer` — Удалить таймер ожидающего события, сохранив само событие.
- `net\event\evtag_marshal_timeval`
- `net\event\evtag_unmarshal_timeval`
- `net\event\evutil_gettime_monotonic` — Получить текущее монотонное время из `evutil_monotonic_timer`, настроенного через `evutil_configure_monotonic_time()`.
- `net\event\evutil_monotonic_timer_free` — Освободить `evutil_monotonic_timer`, созданный через `evutil_monotonic_timer_new()`.
- `net\event\evutil_monotonic_timer_new` — Создать `evutil_monotonic_timer` для `evutil_configure_monotonic_time()` и `evutil_gettime_monotonic()`.

<a id="purpose-signals"></a>
## Сигналы

Регистрация связывает системный сигнал с обработкой внутри цикла событий.

- `net\event\event_base_active_by_signal` — Активировать все ожидающие сигналы с заданным номером.

<a id="purpose-rpc"></a>
## Удалённые вызовы RPC

Описание запроса связывает данные, сериализацию и обработчики отправки и ответа.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

- `net\event\evrpc_add_hook` — Добавить обработчик в базу или пул RPC.
- `net\event\evrpc_hook_add_meta` — Добавить метаданные к запросу.
- `net\event\evrpc_hook_find_meta` — Получить ранее прикреплённые метаданные.
- `net\event\evrpc_make_request` — Выполнить RPC-запрос на основе переданного контекста.
- `net\event\evrpc_make_request_ctx`
- `net\event\evrpc_pool_add_connection` — Добавить в пул соединение для отправки RPC.
- `net\event\evrpc_pool_remove_connection` — Удалить соединение из пула.
- `net\event\evrpc_register_generic`
- `net\event\evrpc_register_rpc` — Зарегистрировать RPC на сервере через низкоуровневый интерфейс.
- `net\event\evrpc_remove_hook` — Удалить ранее добавленный обработчик.
- `net\event\evrpc_request_done` — Завершить ответ сервера на RPC-запрос.
- `net\event\evrpc_resume_request` — Возобновить приостановленный запрос.
- `net\event\evrpc_send_request_generic`
- `net\event\evrpc_unregister_rpc`

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

- `net\event\evrpc_free` — Освободить базу `evrpc`.
- `net\event\evrpc_pool_free` — Освободить пул RPC-соединений.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

- `net\event\evrpc_get_reply`
- `net\event\evrpc_get_request` — Получить доступ к запросу и ответу.
- `net\event\evrpc_hook_get_connection`
- `net\event\evrpc_request_get_pool`

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

- `net\event\evrpc_init` — Создать базу RPC для приёма RPC-запросов.
- `net\event\evrpc_pool_new` — Создать пул RPC-соединений.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

- `net\event\evrpc_pool_set_timeout` — Задать время в секундах, за которое запрос должен завершиться.
- `net\event\evrpc_request_set_cb`
- `net\event\evrpc_request_set_pool`

[Все группы операторов](../operators.ru.md)
