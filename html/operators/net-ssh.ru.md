# Защищённые соединения SSH

Защищённые соединения SSH — библиотека libssh2.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net\ssh`.

Установите SSH-сеанс, проверьте ключ удалённой стороны и выполните аутентификацию пользователя. Затем открывайте каналы команд или передачи данных; SFTP предоставляет отдельный набор файловых операций поверх сеанса.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libssh2 | [Справка](../../docs/core_catalog/bindings/systems_libssh2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_libssh2.lm3) | Подключения SSH2, удалённые команды и передача файлов по SCP и SFTP. |

## Содержание

- [Сеансы и соединения](#purpose-session)
- [Аутентификация и ключи](#purpose-authentication)
- [Каналы и команды](#purpose-channels)
- [Передача файлов](#purpose-files)
- [Настройка, ресурсы и диагностика](#purpose-resources)

<a id="purpose-session"></a>
## Сеансы и соединения

Создайте SSH-сеанс поверх транспорта и выполните handshake перед аутентификацией и открытием каналов.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `session`, `banner`, `blocking` | session — настраиваемый сеанс SSH; banner задаёт строку приветствия, blocking выбирает блокирующий режим. |
| `cbtype`, `callback`, `errcode`, `errmsg` | cbtype выбирает назначение callback. Set_last_error записывает в сеанс код errcode и текст errmsg. |
| `want_reply`, `interval`, `timeout` | want_reply требует ответ на keepalive; interval — секунды между проверками. Set_timeout принимает миллисекунды и 0 отключает тайм-аут. Set_read_timeout принимает секунды; значение ≤ 0 выбирает 60 секунд. |

- [`net\ssh\libssh2_keepalive_config`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1886)
- [`net\ssh\libssh2_session_banner_set`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2296)
- [`net\ssh\libssh2_session_callback_set`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2321)
- [`net\ssh\libssh2_session_callback_set2`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2335)
- [`net\ssh\libssh2_session_set_blocking`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2522)
- [`net\ssh\libssh2_session_set_last_error`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2535)
- [`net\ssh\libssh2_session_set_read_timeout`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2549)
- [`net\ssh\libssh2_session_set_timeout`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2562)

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `session`, `sock`, `flag`, `value` | session — сеанс SSH; handshake/startup работает на уже подключённом сокете sock. flag/value выбирает и устанавливает свойство сеанса. |
| `reason`, `description`, `lang`, `seconds_to_next` | Отключение передаёт код причины, описание и язык сообщения. Keepalive_send возвращает число секунд до следующей проверки через seconds_to_next. |
| `errmsg`, `errmsg_len`, `want_buf` | Last_error возвращает текст и его байтовую длину; want_buf выбирает выделенную копию вместо внутреннего указателя. Копию освобождают libssh2_free. |
| `method_type`, `prefs`, `algs` | method_type выбирает категорию алгоритма. prefs задаёт список предпочтений, methods возвращает согласованный алгоритм, supported_algs — массив доступных имён через algs. |

- [`net\ssh\libssh2_keepalive_send`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1900)
- [`net\ssh\libssh2_session_abstract`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2272)
- [`net\ssh\libssh2_session_disconnect_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2349)
- [`net\ssh\libssh2_session_flag`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2364)
- [`net\ssh\libssh2_session_handshake`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2426)
- [`net\ssh\libssh2_session_last_errno`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2468)
- [`net\ssh\libssh2_session_last_error`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2480)
- [`net\ssh\libssh2_session_method_pref`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2495)
- [`net\ssh\libssh2_session_methods`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2509)
- [`net\ssh\libssh2_session_startup`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2575)
- [`net\ssh\libssh2_session_supported_algs`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2588)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

`session` — существующий сеанс; запрос возвращает его banner, режим блокировки или тайм-аут. Get_timeout возвращает миллисекунды, get_read_timeout — секунды.

- [`net\ssh\libssh2_session_banner_get`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2284)
- [`net\ssh\libssh2_session_get_blocking`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2390)
- [`net\ssh\libssh2_session_get_read_timeout`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2402)
- [`net\ssh\libssh2_session_get_timeout`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2414)

<a id="example-capi_a6a231b558cfc21e"></a>
#### Пример: `net\ssh\libssh2_session_get_blocking`

Переключение новой сессии в неблокирующий режим и чтение флага режима.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_systems_libssh2\capi_a6a231b558cfc21e(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_session` | Корректный только что выделенный `LIBSSH2_SESSION` после `libssh2_session_set_blocking(session,0)`. |

Условия примера:

- Успешно инициализируйте библиотеку и выделите сессию. Методу чтения не нужны сокет, согласование соединения или удалённый узел.
- Пример владеет сессией и освобождает её через `libssh2_session_free` до завершения жизненного цикла библиотеки.

В проверке примера ожидается: `0`.

[Пример на LMX](../../docs/core_catalog/bindings/systems_libssh2.help.lmx#L45) · [Тест на LMX](../../docs/core_catalog/bindings/systems_libssh2.help.lmx#L62)


### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`session` — освобождаемый сеанс SSH; освобождение завершает его время жизни после успешного возврата.

- [`net\ssh\libssh2_session_free`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2378)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

| Аргументы | Назначение и применение |
| --- | --- |
| `my_alloc`, `my_free`, `my_realloc` | Необязательные функции выделения, освобождения и изменения размера памяти нового сеанса; NULL выбирает стандартную функцию. |
| `abstract` | Пользовательский указатель, связанный с сеансом и передаваемый его обработчикам. |

- [`net\ssh\libssh2_session_init_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2453)

<a id="purpose-authentication"></a>
## Аутентификация и ключи

Выбранный способ аутентификации связывает пользователя с паролем, ключом или ответами на запросы сервера.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `session`, `agent`, `channel`, `pkey`, `hosts` | Сеанс, подключение к агенту, канал, подсистема управления ключами и набор известных узлов выбирают объект операции. |
| `identity`, `username`, `username_len`, `password`, `password_len`, `passphrase`, `hostname`, `hostname_len`, `local_username`, `local_username_len` | identity выбирает ключ агента. Имена пользователей/узла и пароль передаются с байтовыми длинами, когда они предусмотрены; passphrase открывает зашифрованный закрытый ключ. |
| `publickey`, `privatekey`, `publickeyfiledata`, `publickeyfiledata_len`, `privatekeyfiledata`, `privatekeyfiledata_len`, `pubkeydata`, `pubkeydata_len`, `privatekeydata`, `privatekeydata_len` | В fromfile publickey/privatekey — пути файлов. В frommemory и вариантах с pubkeydata/privatekeydata передаются сами байты ключей с отдельными длинами. |
| `passwd_change_cb`, `response_callback`, `sign_callback`, `abstract` | Обработчики обслуживают смену пароля, ответы keyboard-interactive и подпись; abstract связывает пользовательские данные с обработчиком подписи. |
| `data`, `d_len`, `method`, `method_len`, `sig`, `s_len`, `hash_type` | Agent_sign подписывает d_len байтов data выбранным method и возвращает выделенную подпись через sig и её длину через s_len. hash_type выбирает хеш ключа сервера. |
| `host`, `port`, `salt`, `key`, `keylen`, `typemask`, `store`, `knownhost`, `entry` | Узел/порт и ключ заданной длины выбирают проверяемую запись. typemask задаёт формат имени и ключа, salt используется для хешированного имени. Add/check возвращает запись через store/knownhost; del получает entry. |
| `filename`, `line`, `len`, `type`, `known`, `buffer`, `buflen`, `outlen`, `comment`, `commentlen` | Readfile/writeline читает или пишет записи формата type; line/comment имеют байтовые длины. Writeline форматирует known в buffer ёмкостью buflen и сообщает outlen. У session_hostkey len/type — выходы длины и типа ключа. |
| `name`, `name_len`, `blob`, `blob_len`, `attrs`, `num_attrs`, `overwrite`, `num_keys`, `pkey_list`, `banner` | Управление открытыми ключами получает имя, двоичные данные и num_attrs атрибутов; overwrite разрешает замену. List_fetch возвращает num_keys записей через pkey_list. Userauth_banner возвращает приветствие через banner. |

- [`net\ssh\libssh2_agent_connect`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1249)
- [`net\ssh\libssh2_agent_disconnect`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1261)
- [`net\ssh\libssh2_agent_list_identities`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1323)
- [`net\ssh\libssh2_agent_sign`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1348)
- [`net\ssh\libssh2_agent_userauth`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1367)
- [`net\ssh\libssh2_channel_request_auth_agent`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1664)
- [`net\ssh\libssh2_hostkey_hash`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1873)
- [`net\ssh\libssh2_knownhost_add`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1913)
- [`net\ssh\libssh2_knownhost_addc`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1931)
- [`net\ssh\libssh2_knownhost_check`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1951)
- [`net\ssh\libssh2_knownhost_checkp`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1968)
- [`net\ssh\libssh2_knownhost_del`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1986)
- [`net\ssh\libssh2_knownhost_readfile`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2037)
- [`net\ssh\libssh2_knownhost_readline`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2051)
- [`net\ssh\libssh2_knownhost_writefile`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2066)
- [`net\ssh\libssh2_knownhost_writeline`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2080)
- [`net\ssh\libssh2_publickey_add_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2124)
- [`net\ssh\libssh2_publickey_list_fetch`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2155)
- [`net\ssh\libssh2_publickey_remove_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2182)
- [`net\ssh\libssh2_session_hostkey`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2439)
- [`net\ssh\libssh2_userauth_authenticated`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2999)
- [`net\ssh\libssh2_userauth_banner`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L3011)
- [`net\ssh\libssh2_userauth_hostbased_fromfile_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L3024)
- [`net\ssh\libssh2_userauth_keyboard_interactive_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L3045)
- [`net\ssh\libssh2_userauth_list`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L3060)
- [`net\ssh\libssh2_userauth_password_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L3074)
- [`net\ssh\libssh2_userauth_publickey`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L3091)
- [`net\ssh\libssh2_userauth_publickey_fromfile_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L3108)
- [`net\ssh\libssh2_userauth_publickey_frommemory`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L3125)
- [`net\ssh\libssh2_userauth_publickey_sk`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L3144)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

| Аргументы | Назначение и применение |
| --- | --- |
| `agent`, `hosts` | Объект агента либо набор известных узлов, освобождаемый соответствующей free-функцией. |
| `pkey`, `pkey_list` | List_free освобождает список pkey_list, полученный у подсистемы pkey; shutdown завершает саму подсистему. |

- [`net\ssh\libssh2_agent_free`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1273)
- [`net\ssh\libssh2_knownhost_free`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1999)
- [`net\ssh\libssh2_publickey_list_free`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2169)
- [`net\ssh\libssh2_publickey_shutdown`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2198)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `agent`, `hosts` | Объект агента или набор известных узлов, записи которого обходятся; get_identity_path возвращает путь сокета агента. |
| `prev`, `store` | prev — предыдущая запись, NULL начинает обход; store получает следующую запись. |

- [`net\ssh\libssh2_agent_get_identity`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1285)
- [`net\ssh\libssh2_agent_get_identity_path`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1299)
- [`net\ssh\libssh2_knownhost_get`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2011)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

`session` — сеанс, к которому привязывается новый объект агента, набора известных узлов или подсистемы открытых ключей.

- [`net\ssh\libssh2_agent_init`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1311)
- [`net\ssh\libssh2_knownhost_init`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2025)
- [`net\ssh\libssh2_publickey_init`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2143)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

`agent` — объект агента; `path` задаёт путь его сокета для последующего подключения.

- [`net\ssh\libssh2_agent_set_identity_path`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1335)

<a id="purpose-channels"></a>
## Каналы и команды

Канал удерживает отдельный поток обмена внутри SSH-сеанса, включая команды, shell и перенаправление.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`channel` — канал: close начинает закрытие, wait_closed ожидает его завершения, free освобождает объект канала.

- [`net\ssh\libssh2_channel_close`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1410)
- [`net\ssh\libssh2_channel_free`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1518)
- [`net\ssh\libssh2_channel_wait_closed`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1767)

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `session`, `channel`, `listener` | Сеанс создаёт каналы; channel — действующий канал, listener принимает или отменяет удалённое перенаправление. |
| `host`, `port`, `socket_path`, `shost`, `sport`, `bound_port`, `queue_maxsize` | host/port или socket_path выбирает адрес назначения; shost/sport описывает источник соединения. Listen возвращает фактический порт через bound_port, queue_maxsize ограничивает очередь. |
| `channel_type`, `channel_type_len`, `window_size`, `packet_size`, `request`, `request_len`, `message`, `message_len` | Open получает тип канала, начальное окно и максимальный пакет. Process_startup задаёт request, например exec; message содержит данные запроса. Строковые длины и размеры — байты. |
| `stream_id`, `streamid`, `buf`, `buflen`, `extended`, `ignore_mode` | Read заполняет buf, write читает его; buflen — байты. stream_id/streamid выбирает поток канала; extended выбирает дополнительные данные, ignore_mode — их обработку. |
| `adjustment`, `force`, `storewindow`, `read_avail`, `window_size_initial` | adjustment увеличивает окно приёма в байтах, force требует немедленной отправки изменения. Выходы сообщают новое/начальное окно и доступные для чтения байты. |
| `term`, `term_len`, `modes`, `modes_len`, `width`, `height`, `width_px`, `height_px` | PTY получает имя терминала и закодированные режимы с байтовыми длинами; width/height — столбцы/строки, width_px/height_px — пиксели. |
| `signame`, `signame_len`, `single_connection`, `auth_proto`, `auth_cookie`, `screen_number` | signame задаёт отправляемый сигнал. Для X11 single_connection ограничивает число соединений, auth_proto/auth_cookie задают аутентификацию, screen_number выбирает экран. |

- [`net\ssh\libssh2_channel_direct_streamlocal_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1422)
- [`net\ssh\libssh2_channel_direct_tcpip_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1437)
- [`net\ssh\libssh2_channel_eof`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1453)
- [`net\ssh\libssh2_channel_flush_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1465)
- [`net\ssh\libssh2_channel_forward_accept`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1478)
- [`net\ssh\libssh2_channel_forward_cancel`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1490)
- [`net\ssh\libssh2_channel_forward_listen_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1502)
- [`net\ssh\libssh2_channel_handle_extended_data`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1560)
- [`net\ssh\libssh2_channel_handle_extended_data2`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1573)
- [`net\ssh\libssh2_channel_open_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1586)
- [`net\ssh\libssh2_channel_process_startup`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1604)
- [`net\ssh\libssh2_channel_read_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1620)
- [`net\ssh\libssh2_channel_receive_window_adjust`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1635)
- [`net\ssh\libssh2_channel_receive_window_adjust2`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1649)
- [`net\ssh\libssh2_channel_request_pty_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1676)
- [`net\ssh\libssh2_channel_send_eof`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1712)
- [`net\ssh\libssh2_channel_signal_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1753)
- [`net\ssh\libssh2_channel_wait_eof`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1779)
- [`net\ssh\libssh2_channel_window_read_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1791)
- [`net\ssh\libssh2_channel_window_write_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1805)
- [`net\ssh\libssh2_channel_write_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1818)
- [`net\ssh\libssh2_channel_x11_req_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1833)
- [`net\ssh\libssh2_poll_channel_read`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2111)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `channel`, `sftp` | channel — канал удалённого процесса; sftp — подсистема, канал которой возвращает get_channel. |
| `exitsignal`, `exitsignal_len`, `errmsg`, `errmsg_len`, `langtag`, `langtag_len` | Выходы получают сигнал завершения, описание ошибки и язык с отдельными байтовыми длинами. |
| `width`, `height`, `width_px`, `height_px` | Request_pty_size меняет размер терминала: столбцы/строки и дополнительный размер в пикселях. |

- [`net\ssh\libssh2_channel_get_exit_signal`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1530)
- [`net\ssh\libssh2_channel_get_exit_status`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1548)
- [`net\ssh\libssh2_channel_request_pty_size_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1696)
- [`net\ssh\libssh2_sftp_get_channel`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2653)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `channel`, `blocking` | Канал и флаг блокирующего режима; режим связан с содержащим канал сеансом. |
| `varname`, `varname_len`, `value`, `value_len` | Имя и значение переменной окружения удалённого процесса, каждое со своей байтовой длиной. |

- [`net\ssh\libssh2_channel_set_blocking`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1724)
- [`net\ssh\libssh2_channel_setenv_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1737)

<a id="purpose-files"></a>
## Передача файлов

SFTP и SCP задают файловый обмен с собственными дескрипторами и состоянием передачи.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `session`, `sftp`, `handle` | Сеанс SCP, подсистема SFTP или открытый файловый/каталожный handle выбирает объект операции. |
| `path`, `path_len`, `filename`, `filename_len`, `source_filename`, `srouce_filename_len`, `dest_filename`, `dest_filename_len` | Пути задают файл, каталог либо источник/назначение переименования; парные длины — байты. Имя srouce_filename_len сохраняет написание нативного API. |
| `flags`, `mode`, `open_type`, `size`, `mtime`, `atime` | flags задаёт режим открытия/переименования, mode — права, open_type — файл или каталог. SCP получает размер в байтах и времена изменения/доступа в секундах Unix. |
| `sb`, `attrs`, `setstat`, `stat_type`, `st` | SCP recv заполняет sb. Stat/fstat читает или записывает attrs в зависимости от stat_type/setstat; open_ex_r и readdir возвращают attrs. Statvfs записывает сведения файловой системы в st. |
| `buffer`, `buffer_maxlen`, `count`, `longentry`, `longentry_maxlen`, `offset` | Read/readdir заполняет buffer ёмкостью buffer_maxlen, write читает count байтов. Readdir может вернуть длинную запись в longentry. Seek задаёт абсолютное смещение offset в байтах. |
| `target`, `target_len`, `link_type` | link_type выбирает создание ссылки, чтение ссылки или разрешение пути; target — входной путь для создания либо выходной буфер ёмкостью target_len для чтения. |

- [`net\ssh\libssh2_scp_recv`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2210)
- [`net\ssh\libssh2_scp_recv2`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2224)
- [`net\ssh\libssh2_scp_send64`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2238)
- [`net\ssh\libssh2_scp_send_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2255)
- [`net\ssh\libssh2_session_block_directions`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2309)
- [`net\ssh\libssh2_sftp_fstat_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2614)
- [`net\ssh\libssh2_sftp_fstatvfs`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2628)
- [`net\ssh\libssh2_sftp_fsync`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2641)
- [`net\ssh\libssh2_sftp_last_error`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2677)
- [`net\ssh\libssh2_sftp_mkdir_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2689)
- [`net\ssh\libssh2_sftp_open_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2704)
- [`net\ssh\libssh2_sftp_open_ex_r`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2721)
- [`net\ssh\libssh2_sftp_posix_rename_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2739)
- [`net\ssh\libssh2_sftp_read`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2755)
- [`net\ssh\libssh2_sftp_readdir_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2769)
- [`net\ssh\libssh2_sftp_rename_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2786)
- [`net\ssh\libssh2_sftp_rmdir_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2803)
- [`net\ssh\libssh2_sftp_seek`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2817)
- [`net\ssh\libssh2_sftp_seek64`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2830)
- [`net\ssh\libssh2_sftp_stat_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2855)
- [`net\ssh\libssh2_sftp_statvfs`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2871)
- [`net\ssh\libssh2_sftp_symlink_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2886)
- [`net\ssh\libssh2_sftp_tell`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2903)
- [`net\ssh\libssh2_sftp_tell64`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2915)
- [`net\ssh\libssh2_sftp_unlink_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2927)
- [`net\ssh\libssh2_sftp_write`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2941)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`handle` — закрываемый файл/каталог; `sftp` — завершаемая подсистема передачи файлов.

- [`net\ssh\libssh2_sftp_close_handle`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2602)
- [`net\ssh\libssh2_sftp_shutdown`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2843)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

`session` — установленный SSH-сеанс, внутри которого создаётся подсистема SFTP.

- [`net\ssh\libssh2_sftp_init`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2665)

<a id="purpose-resources"></a>
## Настройка, ресурсы и диагностика

Настройки определяют режим работы; коды и тексты ошибок описывают исход операций сеанса.

| Аргументы | Назначение и применение |
| --- | --- |
| `session`, `banner`, `flags`, `req_version_num` | session выбирает сеанс; banner задаёт приветствие. flags управляет глобальной инициализацией, req_version_num — минимальная версия, запрашиваемая у version. |
| `src`, `src_len`, `dest`, `dest_len`, `ptr` | Base64_decode читает src_len байтов и возвращает выделенные байты через dest и длину через dest_len. Libssh2_free освобождает ptr соответствующего сеанса. |
| `fds`, `nfds`, `timeout` | Poll проверяет nfds дескрипторов fds; timeout ограничивает ожидание в миллисекундах. |
| `data`, `data_len`, `sig`, `sig_len`, `abstract` | Подпись security key читает data_len байтов data, использует состояние abstract и возвращает подпись и её длину через sig/sig_len. |
| `bitmask`, `context`, `callback` | bitmask выбирает категории трассировки; callback получает сообщения и пользовательский context. |

- [`net\ssh\libssh2_banner_set`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1381)
- [`net\ssh\libssh2_base64_decode`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1394)
- [`net\ssh\libssh2_crypto_engine`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1849)
- [`net\ssh\libssh2_exit`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1234)
- [`net\ssh\libssh2_free`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1860)
- [`net\ssh\libssh2_init`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1239)
- [`net\ssh\libssh2_poll`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2097)
- [`net\ssh\libssh2_sign_sk`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2955)
- [`net\ssh\libssh2_trace`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2972)
- [`net\ssh\libssh2_trace_sethandler`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2985)
- [`net\ssh\libssh2_version`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L3165)

[Все группы операторов](../operators.ru.md)
