# Разрешение имён

Разрешение имён — библиотека Libevent.

[Все группы операторов](../operators.ru.md) · [Сетевые события](net-event.ru.md)

Группа: `net\event`.

Асинхронный resolver связывают с базой событий, задают серверы DNS и отправляют запрос. Результат приходит в callback; отмена запроса и освобождение resolver завершают соответствующие ресурсы.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Libevent | [Справка](../../docs/core_catalog/bindings/network_extra_libevent.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/network_extra_libevent.lm3) | Переносимая обработка событий и буферный ввод-вывод. evbuffer владеет очередью байтов независимо от сокета. |

<a id="purpose-dns"></a>
## Разрешение имён

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

- `net\event\bufferevent_socket_get_dns_error`
- `net\event\evdns_base_clear_host_addresses` — Удалить все записи hosts, загруженные в `event_base` через `evdns_base_load_hosts` или `event_base_resolv_conf_parse`.
- `net\event\evdns_base_clear_nameservers_and_suspend` — Удалить все настроенные серверы имён и приостановить ожидающие запросы разрешения.
- `net\event\evdns_base_config_windows_nameservers` — Получить сведения о серверах имён через Windows API.
- `net\event\evdns_base_count_nameservers` — Получить число настроенных серверов имён.
- `net\event\evdns_base_free` — Остановить асинхронное разрешение DNS-имён и завершить все активные запросы.
- `net\event\evdns_base_get_nameserver_addr` — Получить адрес настроенного сервера имён с индексом `idx`.
- `net\event\evdns_base_load_hosts` — Загрузить файл формата `/etc/hosts` из `hosts_fname` в `base`.
- `net\event\evdns_base_nameserver_add`
- `net\event\evdns_base_nameserver_ip_add` — Добавить сервер имён по строковому адресу.
- `net\event\evdns_base_nameserver_sockaddr_add` — Добавить сервер имён по `sockaddr`.
- `net\event\evdns_base_new` — Инициализировать библиотеку асинхронного DNS.
- `net\event\evdns_base_resolv_conf_parse` — Разобрать файл `resolv.conf`.
- `net\event\evdns_base_resume` — Возобновить обычную работу и приостановленные запросы разрешения.
- `net\event\evdns_base_search_add` — Добавить домен в список доменов поиска.
- `net\event\evdns_base_search_clear` — Очистить список доменов поиска.
- `net\event\evdns_base_search_ndots_set` — Задать параметр поиска `ndots`.
- `net\event\evdns_base_set_option` — Задать значение параметра конфигурации.
- `net\event\evdns_clear_nameservers_and_suspend`
- `net\event\evdns_close_server_port` — Закрыть порт DNS-сервера и освободить связанные структуры.
- `net\event\evdns_config_windows_nameservers`
- `net\event\evdns_count_nameservers`
- `net\event\evdns_err_to_string` — Преобразовать код ошибки DNS в строку.
- `net\event\evdns_get_global_base`
- `net\event\evdns_init`
- `net\event\evdns_nameserver_add`
- `net\event\evdns_nameserver_ip_add`
- `net\event\evdns_resolv_conf_parse`
- `net\event\evdns_resume`
- `net\event\evdns_search_add`
- `net\event\evdns_search_clear`
- `net\event\evdns_search_ndots_set`
- `net\event\evdns_set_log_fn` — Задать callback обработки сообщений журнала DNS.
- `net\event\evdns_set_option`
- `net\event\evdns_set_random_bytes_fn`
- `net\event\evdns_set_transaction_id_fn`
- `net\event\evdns_shutdown`
- `net\event\evutil_freeaddrinfo` — Освободить память, выделенную `evutil_getaddrinfo` или `evdns_getaddrinfo`.

### Записи и ответы DNS

Разбор читает поля конкретного типа записи, а серверные операции формируют ответ.

- `net\event\evdns_add_server_port`
- `net\event\evdns_add_server_port_with_base` — Создать порт DNS-сервера.
- `net\event\evdns_server_request_add_a_reply`
- `net\event\evdns_server_request_add_aaaa_reply`
- `net\event\evdns_server_request_add_cname_reply`
- `net\event\evdns_server_request_add_ptr_reply`
- `net\event\evdns_server_request_add_reply`
- `net\event\evdns_server_request_drop` — Освободить DNS-запрос без отправки ответа.
- `net\event\evdns_server_request_get_requesting_addr` — Получить адрес отправителя DNS-запроса.
- `net\event\evdns_server_request_respond` — Отправить ответ на DNS-запрос и освободить структуру запроса.
- `net\event\evdns_server_request_set_flags` — Задать флаги формируемого ответа.

### Запросы и отмена

Запрос хранит тип записи и callback; отмена завершает ожидание соответствующего результата.

- `net\event\evdns_base_resolve_ipv4` — Найти A-запись для указанного имени.
- `net\event\evdns_base_resolve_ipv6` — Найти AAAA-запись для указанного имени.
- `net\event\evdns_base_resolve_reverse` — Найти PTR-запись для указанного IP-адреса.
- `net\event\evdns_base_resolve_reverse_ipv6` — Найти PTR-запись для указанного IPv6-адреса.
- `net\event\evdns_cancel_request` — Отменить ожидающий запрос разрешения DNS.
- `net\event\evdns_getaddrinfo` — Выполнить неблокирующий запрос `getaddrinfo` через `dns_base`.
- `net\event\evdns_getaddrinfo_cancel`
- `net\event\evdns_resolve_ipv4`
- `net\event\evdns_resolve_ipv6` — Найти AAAA-запись для указанного имени.
- `net\event\evdns_resolve_reverse`
- `net\event\evdns_resolve_reverse_ipv6`
- `net\event\evutil_getaddrinfo` — Выполнить `getaddrinfo` на системах, где эта функция отсутствует.

[Все группы операторов](../operators.ru.md) · [Сетевые события](net-event.ru.md)
