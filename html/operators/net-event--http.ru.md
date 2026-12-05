# HTTP-серверы и запросы

HTTP-серверы и запросы — библиотека Libevent.

[Все группы операторов](../operators.ru.md) · [Сетевые события](net-event.ru.md)

Группа: `net\event`.

HTTP-сервер связывает адрес прослушивания с обработчиками путей. Клиент создаёт соединение и запрос; заголовки и тело заполняются отдельно. URI-операции разбирают адрес запроса на его составные части.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Libevent | [Справка](../../docs/core_catalog/bindings/network_extra_libevent.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/network_extra_libevent.lm3) | Переносимая обработка событий и буферный ввод-вывод. evbuffer владеет очередью байтов независимо от сокета. |

<a id="purpose-http"></a>
## HTTP-серверы и запросы

### Приём запросов сервером

Привяжите сервер к адресу и назначьте обработчики; ответ содержит код, заголовки и тело.

- `net\event\evhttp_accept_socket` — Настроить HTTP-сервер на приём соединений через указанный сокет.
- `net\event\evhttp_accept_socket_with_handle` — Принять сокет как `evhttp_accept_socket()` и вернуть дескриптор для обращения к нему.
- `net\event\evhttp_add_server_alias` — Добавить псевдоним сервера в объект HTTP.
- `net\event\evhttp_add_virtual_host` — Добавить виртуальный хост HTTP-серверу.
- `net\event\evhttp_bind_listener` — Привязать HTTP-сервер к `evconnlistener` и получить `evhttp_bound_socket`.
- `net\event\evhttp_bind_socket` — Привязать HTTP-сервер к указанным адресу и порту.
- `net\event\evhttp_bind_socket_with_handle` — Привязать сокет как `evhttp_bind_socket()` и вернуть дескриптор для обращения к нему.
- `net\event\evhttp_bound_socket_get_fd` — Получить исходный файловый дескриптор из `evhttp_bound_socket`.
- `net\event\evhttp_bound_socket_get_listener`
- `net\event\evhttp_del_accept_socket` — Остановить приём HTTP-соединений через указанный сокет.
- `net\event\evhttp_del_cb` — Удалить callback указанного URI.
- `net\event\evhttp_foreach_bound_socket` — Применить функцию из первого аргумента ко всем `evhttp_bound_sockets`, связанным с `http`.
- `net\event\evhttp_free` — Освободить ранее созданный HTTP-сервер.
- `net\event\evhttp_new` — Создать HTTP-сервер.
- `net\event\evhttp_parse_query`
- `net\event\evhttp_parse_query_str` — Извлечь аргументы из части запроса HTTP URI.
- `net\event\evhttp_remove_server_alias` — Удалить псевдоним сервера из объекта HTTP.
- `net\event\evhttp_remove_virtual_host` — Удалить виртуальный хост HTTP-сервера.
- `net\event\evhttp_send_error` — Отправить клиенту сообщение об ошибке в HTML.
- `net\event\evhttp_send_reply` — Отправить клиенту HTML-ответ.
- `net\event\evhttp_send_reply_chunk` — Отправить очередную часть продолжающегося ответа с передачей по частям.
- `net\event\evhttp_send_reply_chunk_with_cb` — Отправить очередную часть продолжающегося ответа с передачей по частям.
- `net\event\evhttp_send_reply_end` — Завершить ответ с передачей по частям и при необходимости освободить запрос.
- `net\event\evhttp_send_reply_start` — Начать ответ с `Transfer-Encoding: chunked`.
- `net\event\evhttp_set_allowed_methods` — Задать HTTP-методы, запросы с которыми сервер принимает и передаёт пользовательским callback.
- `net\event\evhttp_set_bevcb` — Задать callback создания `bufferevent` для соединений объекта `evhttp`.
- `net\event\evhttp_set_cb` — Задать callback указанного URI.
- `net\event\evhttp_set_default_content_type` — Задать значение заголовка `Content-Type`, используемое, если заголовок не указан.
- `net\event\evhttp_set_flags` — Задать флаги соединения HTTP-сервера.
- `net\event\evhttp_set_gencb` — Задать callback запросов, не обработанных специализированными callback.
- `net\event\evhttp_set_max_body_size`
- `net\event\evhttp_set_timeout` — Задать тайм-аут HTTP-запроса.
- `net\event\evhttp_set_timeout_tv` — Задать тайм-аут HTTP-запроса.
- `net\event\evhttp_start`

### URL и заголовки

Разбор и кодирование URL отделены от формирования и чтения заголовков запроса.

- `net\event\evhttp_add_header` — Добавить заголовок к существующему списку заголовков.
- `net\event\evhttp_clear_headers` — Удалить все заголовки из списка.
- `net\event\evhttp_connection_set_max_headers_size`
- `net\event\evhttp_decode_uri`
- `net\event\evhttp_encode_uri` — Закодировать строку для включения в URI.
- `net\event\evhttp_find_header` — Найти значение заголовка.
- `net\event\evhttp_htmlescape` — Экранировать специальные символы строки сущностями HTML.
- `net\event\evhttp_remove_header` — Удалить заголовок из списка.
- `net\event\evhttp_request_get_evhttp_uri`
- `net\event\evhttp_request_get_input_headers`
- `net\event\evhttp_request_get_output_headers`
- `net\event\evhttp_request_get_uri`
- `net\event\evhttp_request_set_header_cb` — Зарегистрировать callback дополнительного разбора заголовков запроса.
- `net\event\evhttp_set_max_headers_size`
- `net\event\evhttp_uri_free` — Освободить всю память разобранного URI.
- `net\event\evhttp_uri_get_fragment`
- `net\event\evhttp_uri_get_host`
- `net\event\evhttp_uri_get_path`
- `net\event\evhttp_uri_get_port`
- `net\event\evhttp_uri_get_query`
- `net\event\evhttp_uri_get_scheme`
- `net\event\evhttp_uri_get_userinfo`
- `net\event\evhttp_uri_join` — Соединить разобранные части URI в URI-reference.
- `net\event\evhttp_uri_new`
- `net\event\evhttp_uri_parse` — Эквивалент `evhttp_uri_parse_with_flags(source_uri, 0)`.
- `net\event\evhttp_uri_parse_with_flags` — Разобрать URI-reference по RFC3986.
- `net\event\evhttp_uri_set_flags` — Изменить флаги указанного URI.
- `net\event\evhttp_uri_set_fragment` — Задать фрагмент `evhttp_uri` либо очистить его при `fragment == NULL`.
- `net\event\evhttp_uri_set_host` — Задать узел `evhttp_uri` либо очистить его при `host == NULL`.
- `net\event\evhttp_uri_set_path` — Задать путь `evhttp_uri` либо очистить его при `path == NULL`.
- `net\event\evhttp_uri_set_port` — Задать порт `evhttp_uri` либо очистить его при `port == -1`.
- `net\event\evhttp_uri_set_query` — Задать часть запроса `evhttp_uri` либо очистить её при `query == NULL`.
- `net\event\evhttp_uri_set_scheme` — Задать схему `evhttp_uri` либо очистить её при `scheme == NULL`.
- `net\event\evhttp_uri_set_userinfo` — Задать `userinfo` в `evhttp_uri` или очистить его, если `userinfo==NULL`.
- `net\event\evhttp_uridecode` — Декодировать строку с URI-экранированием или параметр HTTP.
- `net\event\evhttp_uriencode` — Кодировать URI как `evhttp_encode_uri`; при неотрицательном `size` использовать ровно `size` байтов строки.

### Объекты соединения и запроса

Запрос хранит параметры HTTP-сообщения и связан с соединением; callback обрабатывает его исход.

- `net\event\evhttp_cancel_request` — Отменить ожидающий HTTP-запрос.
- `net\event\evhttp_connection_base_bufferevent_new` — Создать объект соединения для HTTP-запросов.
- `net\event\evhttp_connection_base_new` — Создать объект соединения для HTTP-запросов.
- `net\event\evhttp_connection_free` — Освободить HTTP-соединение.
- `net\event\evhttp_connection_free_on_completion` — Отказаться от владения указанным объектом соединения.
- `net\event\evhttp_connection_get_addr` — Получить удалённый адрес соединения из `getpeername()` или сервера имён.
- `net\event\evhttp_connection_get_base`
- `net\event\evhttp_connection_get_bufferevent`
- `net\event\evhttp_connection_get_peer` — Получить удалённые адрес и порт соединения.
- `net\event\evhttp_connection_get_server`
- `net\event\evhttp_connection_new`
- `net\event\evhttp_connection_set_base`
- `net\event\evhttp_connection_set_closecb` — Задать callback закрытия соединения.
- `net\event\evhttp_connection_set_family` — Задать предпочитаемое семейство адресов для DNS-запросов.
- `net\event\evhttp_connection_set_flags`
- `net\event\evhttp_connection_set_initial_retry_tv` — Задать задержку перед повторной отправкой запросов через это соединение.
- `net\event\evhttp_connection_set_local_address` — Задать локальный IP-адрес для HTTP-соединений.
- `net\event\evhttp_connection_set_local_port` — Задать локальный порт для HTTP-соединений.
- `net\event\evhttp_connection_set_max_body_size`
- `net\event\evhttp_connection_set_retries` — Задать максимальное число повторов для соединения; `-1` разрешает неограниченные повторы.
- `net\event\evhttp_connection_set_timeout` — Задать тайм-аут событий этого соединения в секундах.
- `net\event\evhttp_connection_set_timeout_tv` — Задать тайм-аут событий этого соединения.
- `net\event\evhttp_make_request` — Выполнить HTTP-запрос по указанному соединению.
- `net\event\evhttp_request_free` — Освободить объект запроса и удалить связанные события.
- `net\event\evhttp_request_get_command`
- `net\event\evhttp_request_get_connection`
- `net\event\evhttp_request_get_host`
- `net\event\evhttp_request_get_input_buffer`
- `net\event\evhttp_request_get_output_buffer`
- `net\event\evhttp_request_get_response_code`
- `net\event\evhttp_request_get_response_code_line`
- `net\event\evhttp_request_is_owned`
- `net\event\evhttp_request_new` — Создать объект запроса для последующего заполнения параметрами.
- `net\event\evhttp_request_own` — Принять владение объектом запроса.
- `net\event\evhttp_request_set_chunked_cb` — Включить доставку частей ответа запрашивающей стороне.
- `net\event\evhttp_request_set_error_cb` — Задать callback ошибок.
- `net\event\evhttp_request_set_on_complete_cb` — Задать callback завершения запроса функции `evhttp_send_*`.

[Все группы операторов](../operators.ru.md) · [Сетевые события](net-event.ru.md)
