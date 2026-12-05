# HTTP-серверы и запросы

HTTP-серверы и запросы — библиотека Libevent.

[Все группы операторов](../operators.ru.md) · [Сетевые события](net-event.ru.md)

Группа: `net\event`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| Libevent | [Справка](../../docs/core_catalog/bindings/network_extra_libevent.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/network_extra_libevent.lm3) | [Каталог](../../docs/core_catalog/catalog/network_extra_libevent.lmx) |

<a id="purpose-http"></a>
## HTTP-серверы и запросы

- [`net\event\evhttp_accept_socket`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L420) — Настроить HTTP-сервер на приём соединений через указанный сокет.
- [`net\event\evhttp_accept_socket_with_handle`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L421) — Принять сокет как `evhttp_accept_socket()` и вернуть дескриптор для обращения к нему.
- [`net\event\evhttp_add_header`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L422) — Добавить заголовок к существующему списку заголовков.
- [`net\event\evhttp_add_server_alias`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L423) — Добавить псевдоним сервера в объект HTTP.
- [`net\event\evhttp_add_virtual_host`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L424) — Добавить виртуальный хост HTTP-серверу.
- [`net\event\evhttp_bind_listener`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L425) — Привязать HTTP-сервер к `evconnlistener` и получить `evhttp_bound_socket`.
- [`net\event\evhttp_bind_socket`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L426) — Привязать HTTP-сервер к указанным адресу и порту.
- [`net\event\evhttp_bind_socket_with_handle`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L427) — Привязать сокет как `evhttp_bind_socket()` и вернуть дескриптор для обращения к нему.
- [`net\event\evhttp_bound_socket_get_fd`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L429) — Получить исходный файловый дескриптор из `evhttp_bound_socket`.
- [`net\event\evhttp_bound_socket_get_listener`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L430)
- [`net\event\evhttp_cancel_request`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L431) — Отменить ожидающий HTTP-запрос.
- [`net\event\evhttp_clear_headers`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L432) — Удалить все заголовки из списка.
- [`net\event\evhttp_connection_base_bufferevent_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L433) — Создать объект соединения для HTTP-запросов.
- [`net\event\evhttp_connection_base_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L434) — Создать объект соединения для HTTP-запросов.
- [`net\event\evhttp_connection_free`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L435) — Освободить HTTP-соединение.
- [`net\event\evhttp_connection_free_on_completion`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L436) — Отказаться от владения указанным объектом соединения.
- [`net\event\evhttp_connection_get_addr`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L437) — Получить удалённый адрес соединения из `getpeername()` или сервера имён.
- [`net\event\evhttp_connection_get_base`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L438)
- [`net\event\evhttp_connection_get_bufferevent`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L439)
- [`net\event\evhttp_connection_get_peer`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L440) — Получить удалённые адрес и порт соединения.
- [`net\event\evhttp_connection_get_server`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L441)
- [`net\event\evhttp_connection_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L442)
- [`net\event\evhttp_connection_set_base`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L443)
- [`net\event\evhttp_connection_set_closecb`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L444) — Задать callback закрытия соединения.
- [`net\event\evhttp_connection_set_family`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L445) — Задать предпочитаемое семейство адресов для DNS-запросов.
- [`net\event\evhttp_connection_set_flags`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L446)
- [`net\event\evhttp_connection_set_initial_retry_tv`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L447) — Задать задержку перед повторной отправкой запросов через это соединение.
- [`net\event\evhttp_connection_set_local_address`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L448) — Задать локальный IP-адрес для HTTP-соединений.
- [`net\event\evhttp_connection_set_local_port`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L449) — Задать локальный порт для HTTP-соединений.
- [`net\event\evhttp_connection_set_max_body_size`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L450)
- [`net\event\evhttp_connection_set_max_headers_size`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L451)
- [`net\event\evhttp_connection_set_retries`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L452) — Задать максимальное число повторов для соединения; `-1` разрешает неограниченные повторы.
- [`net\event\evhttp_connection_set_timeout`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L453) — Задать тайм-аут событий этого соединения в секундах.
- [`net\event\evhttp_connection_set_timeout_tv`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L454) — Задать тайм-аут событий этого соединения.
- [`net\event\evhttp_decode_uri`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L455)
- [`net\event\evhttp_del_accept_socket`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L456) — Остановить приём HTTP-соединений через указанный сокет.
- [`net\event\evhttp_del_cb`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L457) — Удалить callback указанного URI.
- [`net\event\evhttp_encode_uri`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L458) — Закодировать строку для включения в URI.
- [`net\event\evhttp_find_header`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L459) — Найти значение заголовка.
- [`net\event\evhttp_foreach_bound_socket`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L460) — Применить функцию из первого аргумента ко всем `evhttp_bound_sockets`, связанным с `http`.
- [`net\event\evhttp_free`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L461) — Освободить ранее созданный HTTP-сервер.
- [`net\event\evhttp_htmlescape`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L462) — Экранировать специальные символы строки сущностями HTML.
- [`net\event\evhttp_make_request`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L463) — Выполнить HTTP-запрос по указанному соединению.
- [`net\event\evhttp_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L464) — Создать HTTP-сервер.
- [`net\event\evhttp_parse_query`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L465)
- [`net\event\evhttp_parse_query_str`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L466) — Извлечь аргументы из части запроса HTTP URI.
- [`net\event\evhttp_remove_header`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L467) — Удалить заголовок из списка.
- [`net\event\evhttp_remove_server_alias`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L468) — Удалить псевдоним сервера из объекта HTTP.
- [`net\event\evhttp_remove_virtual_host`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L469) — Удалить виртуальный хост HTTP-сервера.
- [`net\event\evhttp_request_free`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L470) — Освободить объект запроса и удалить связанные события.
- [`net\event\evhttp_request_get_command`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L471)
- [`net\event\evhttp_request_get_connection`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L472)
- [`net\event\evhttp_request_get_evhttp_uri`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L473)
- [`net\event\evhttp_request_get_host`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L474)
- [`net\event\evhttp_request_get_input_buffer`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L475)
- [`net\event\evhttp_request_get_input_headers`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L476)
- [`net\event\evhttp_request_get_output_buffer`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L477)
- [`net\event\evhttp_request_get_output_headers`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L478)
- [`net\event\evhttp_request_get_response_code`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L479)
- [`net\event\evhttp_request_get_response_code_line`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L480)
- [`net\event\evhttp_request_get_uri`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L481)
- [`net\event\evhttp_request_is_owned`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L482)
- [`net\event\evhttp_request_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L483) — Создать объект запроса для последующего заполнения параметрами.
- [`net\event\evhttp_request_own`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L484) — Принять владение объектом запроса.
- [`net\event\evhttp_request_set_chunked_cb`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L485) — Включить доставку частей ответа запрашивающей стороне.
- [`net\event\evhttp_request_set_error_cb`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L486) — Задать callback ошибок.
- [`net\event\evhttp_request_set_header_cb`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L487) — Зарегистрировать callback дополнительного разбора заголовков запроса.
- [`net\event\evhttp_request_set_on_complete_cb`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L488) — Задать callback завершения запроса функции `evhttp_send_*`.
- [`net\event\evhttp_send_error`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L490) — Отправить клиенту сообщение об ошибке в HTML.
- [`net\event\evhttp_send_reply`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L491) — Отправить клиенту HTML-ответ.
- [`net\event\evhttp_send_reply_chunk`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L492) — Отправить очередную часть продолжающегося ответа с передачей по частям.
- [`net\event\evhttp_send_reply_chunk_with_cb`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L493) — Отправить очередную часть продолжающегося ответа с передачей по частям.
- [`net\event\evhttp_send_reply_end`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L494) — Завершить ответ с передачей по частям и при необходимости освободить запрос.
- [`net\event\evhttp_send_reply_start`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L495) — Начать ответ с `Transfer-Encoding: chunked`.
- [`net\event\evhttp_set_allowed_methods`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L496) — Задать HTTP-методы, запросы с которыми сервер принимает и передаёт пользовательским callback.
- [`net\event\evhttp_set_bevcb`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L497) — Задать callback создания `bufferevent` для соединений объекта `evhttp`.
- [`net\event\evhttp_set_cb`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L498) — Задать callback указанного URI.
- [`net\event\evhttp_set_default_content_type`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L499) — Задать значение заголовка `Content-Type`, используемое, если заголовок не указан.
- [`net\event\evhttp_set_flags`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L500) — Задать флаги соединения HTTP-сервера.
- [`net\event\evhttp_set_gencb`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L501) — Задать callback запросов, не обработанных специализированными callback.
- [`net\event\evhttp_set_max_body_size`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L502)
- [`net\event\evhttp_set_max_headers_size`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L503)
- [`net\event\evhttp_set_timeout`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L504) — Задать тайм-аут HTTP-запроса.
- [`net\event\evhttp_set_timeout_tv`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L505) — Задать тайм-аут HTTP-запроса.
- [`net\event\evhttp_start`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L506)
- [`net\event\evhttp_uri_free`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L507) — Освободить всю память разобранного URI.
- [`net\event\evhttp_uri_get_fragment`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L508)
- [`net\event\evhttp_uri_get_host`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L509)
- [`net\event\evhttp_uri_get_path`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L510)
- [`net\event\evhttp_uri_get_port`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L511)
- [`net\event\evhttp_uri_get_query`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L512)
- [`net\event\evhttp_uri_get_scheme`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L513)
- [`net\event\evhttp_uri_get_userinfo`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L514)
- [`net\event\evhttp_uri_join`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L515) — Соединить разобранные части URI в URI-reference.
- [`net\event\evhttp_uri_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L516)
- [`net\event\evhttp_uri_parse`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L517) — Эквивалент `evhttp_uri_parse_with_flags(source_uri, 0)`.
- [`net\event\evhttp_uri_parse_with_flags`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L518) — Разобрать URI-reference по RFC3986.
- [`net\event\evhttp_uri_set_flags`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L519) — Изменить флаги указанного URI.
- [`net\event\evhttp_uri_set_fragment`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L520) — Задать фрагмент `evhttp_uri` либо очистить его при `fragment == NULL`.
- [`net\event\evhttp_uri_set_host`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L521) — Задать узел `evhttp_uri` либо очистить его при `host == NULL`.
- [`net\event\evhttp_uri_set_path`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L522) — Задать путь `evhttp_uri` либо очистить его при `path == NULL`.
- [`net\event\evhttp_uri_set_port`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L523) — Задать порт `evhttp_uri` либо очистить его при `port == -1`.
- [`net\event\evhttp_uri_set_query`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L524) — Задать часть запроса `evhttp_uri` либо очистить её при `query == NULL`.
- [`net\event\evhttp_uri_set_scheme`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L525) — Задать схему `evhttp_uri` либо очистить её при `scheme == NULL`.
- [`net\event\evhttp_uri_set_userinfo`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L526) — Задать `userinfo` в `evhttp_uri` или очистить его, если `userinfo==NULL`.
- [`net\event\evhttp_uridecode`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L527) — Декодировать строку с URI-экранированием или параметр HTTP.
- [`net\event\evhttp_uriencode`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L528) — Кодировать URI как `evhttp_encode_uri`; при неотрицательном `size` использовать ровно `size` байтов строки.

[Все группы операторов](../operators.ru.md) · [Сетевые события](net-event.ru.md)
