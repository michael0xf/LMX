# Разрешение имён

Разрешение имён — библиотека Libevent.

[Все группы операторов](../operators.ru.md) · [Сетевые события](net-event.ru.md)

Группа: `net\event`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| Libevent | [Справка](../../docs/core_catalog/bindings/network_extra_libevent.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/network_extra_libevent.lm3) | [Каталог](../../docs/core_catalog/catalog/network_extra_libevent.lmx) |

<a id="purpose-dns"></a>
## Разрешение имён

- [`net\event\bufferevent_socket_get_dns_error`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L189)
- [`net\event\evdns_add_server_port`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L275)
- [`net\event\evdns_add_server_port_with_base`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L276) — Создать порт DNS-сервера.
- [`net\event\evdns_base_clear_host_addresses`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L277) — Удалить все записи hosts, загруженные в `event_base` через `evdns_base_load_hosts` или `event_base_resolv_conf_parse`.
- [`net\event\evdns_base_clear_nameservers_and_suspend`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L278) — Удалить все настроенные серверы имён и приостановить ожидающие запросы разрешения.
- [`net\event\evdns_base_config_windows_nameservers`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L279) — Получить сведения о серверах имён через Windows API.
- [`net\event\evdns_base_count_nameservers`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L280) — Получить число настроенных серверов имён.
- [`net\event\evdns_base_free`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L281) — Остановить асинхронное разрешение DNS-имён и завершить все активные запросы.
- [`net\event\evdns_base_get_nameserver_addr`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L282) — Получить адрес настроенного сервера имён с индексом `idx`.
- [`net\event\evdns_base_load_hosts`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L283) — Загрузить файл формата `/etc/hosts` из `hosts_fname` в `base`.
- [`net\event\evdns_base_nameserver_add`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L284)
- [`net\event\evdns_base_nameserver_ip_add`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L285) — Добавить сервер имён по строковому адресу.
- [`net\event\evdns_base_nameserver_sockaddr_add`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L286) — Добавить сервер имён по `sockaddr`.
- [`net\event\evdns_base_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L287) — Инициализировать библиотеку асинхронного DNS.
- [`net\event\evdns_base_resolv_conf_parse`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L288) — Разобрать файл `resolv.conf`.
- [`net\event\evdns_base_resolve_ipv4`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L289) — Найти A-запись для указанного имени.
- [`net\event\evdns_base_resolve_ipv6`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L290) — Найти AAAA-запись для указанного имени.
- [`net\event\evdns_base_resolve_reverse`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L291) — Найти PTR-запись для указанного IP-адреса.
- [`net\event\evdns_base_resolve_reverse_ipv6`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L292) — Найти PTR-запись для указанного IPv6-адреса.
- [`net\event\evdns_base_resume`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L293) — Возобновить обычную работу и приостановленные запросы разрешения.
- [`net\event\evdns_base_search_add`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L294) — Добавить домен в список доменов поиска.
- [`net\event\evdns_base_search_clear`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L295) — Очистить список доменов поиска.
- [`net\event\evdns_base_search_ndots_set`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L296) — Задать параметр поиска `ndots`.
- [`net\event\evdns_base_set_option`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L297) — Задать значение параметра конфигурации.
- [`net\event\evdns_cancel_request`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L299) — Отменить ожидающий запрос разрешения DNS.
- [`net\event\evdns_clear_nameservers_and_suspend`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L300)
- [`net\event\evdns_close_server_port`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L301) — Закрыть порт DNS-сервера и освободить связанные структуры.
- [`net\event\evdns_config_windows_nameservers`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L302)
- [`net\event\evdns_count_nameservers`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L303)
- [`net\event\evdns_err_to_string`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L305) — Преобразовать код ошибки DNS в строку.
- [`net\event\evdns_get_global_base`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L306)
- [`net\event\evdns_getaddrinfo`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L307) — Выполнить неблокирующий запрос `getaddrinfo` через `dns_base`.
- [`net\event\evdns_getaddrinfo_cancel`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L308)
- [`net\event\evdns_init`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L310)
- [`net\event\evdns_nameserver_add`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L311)
- [`net\event\evdns_nameserver_ip_add`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L312)
- [`net\event\evdns_resolv_conf_parse`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L314)
- [`net\event\evdns_resolve_ipv4`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L315)
- [`net\event\evdns_resolve_ipv6`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L316) — Найти AAAA-запись для указанного имени.
- [`net\event\evdns_resolve_reverse`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L317)
- [`net\event\evdns_resolve_reverse_ipv6`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L318)
- [`net\event\evdns_resume`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L319)
- [`net\event\evdns_search_add`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L320)
- [`net\event\evdns_search_clear`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L321)
- [`net\event\evdns_search_ndots_set`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L322)
- [`net\event\evdns_server_request_add_a_reply`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L323)
- [`net\event\evdns_server_request_add_aaaa_reply`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L324)
- [`net\event\evdns_server_request_add_cname_reply`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L325)
- [`net\event\evdns_server_request_add_ptr_reply`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L326)
- [`net\event\evdns_server_request_add_reply`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L327)
- [`net\event\evdns_server_request_drop`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L328) — Освободить DNS-запрос без отправки ответа.
- [`net\event\evdns_server_request_get_requesting_addr`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L329) — Получить адрес отправителя DNS-запроса.
- [`net\event\evdns_server_request_respond`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L330) — Отправить ответ на DNS-запрос и освободить структуру запроса.
- [`net\event\evdns_server_request_set_flags`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L331) — Задать флаги формируемого ответа.
- [`net\event\evdns_set_log_fn`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L332) — Задать callback обработки сообщений журнала DNS.
- [`net\event\evdns_set_option`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L333)
- [`net\event\evdns_set_random_bytes_fn`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L334)
- [`net\event\evdns_set_transaction_id_fn`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L335)
- [`net\event\evdns_shutdown`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L336)
- [`net\event\evutil_freeaddrinfo`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L606) — Освободить память, выделенную `evutil_getaddrinfo` или `evdns_getaddrinfo`.
- [`net\event\evutil_getaddrinfo`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L608) — Выполнить `getaddrinfo` на системах, где эта функция отсутствует.

[Все группы операторов](../operators.ru.md) · [Сетевые события](net-event.ru.md)
