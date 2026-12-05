# Защищённые соединения SSH

Защищённые соединения SSH — библиотека libssh2.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net\ssh`.

Установите SSH-сеанс, проверьте ключ удалённой стороны и выполните аутентификацию пользователя. Затем открывайте каналы команд или передачи данных; SFTP предоставляет отдельный набор файловых операций поверх сеанса.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libssh2 | [Справка](../../docs/core_catalog/bindings/systems_libssh2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L31967) | Подключения SSH2, удалённые команды и передача файлов по SCP и SFTP. |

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

- [`net\ssh\keepalive_config`](../../docs/core_catalog/bindings/net.lm2#L32243)
- [`net\ssh\session_banner_set`](../../docs/core_catalog/bindings/net.lm2#L33408)
- [`net\ssh\session_callback_set`](../../docs/core_catalog/bindings/net.lm2#L32146)
- [`net\ssh\session_callback_set2`](../../docs/core_catalog/bindings/net.lm2#L32133)
- [`net\ssh\session_set_blocking`](../../docs/core_catalog/bindings/net.lm2#L32059)
- [`net\ssh\session_set_last_error`](../../docs/core_catalog/bindings/net.lm2#L32158)
- [`net\ssh\session_set_read_timeout`](../../docs/core_catalog/bindings/net.lm2#L32255)
- [`net\ssh\session_set_timeout`](../../docs/core_catalog/bindings/net.lm2#L32260)

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `session`, `sock`, `flag`, `value` | session — сеанс SSH; handshake/startup работает на уже подключённом сокете sock. flag/value выбирает и устанавливает свойство сеанса. |
| `reason`, `description`, `lang`, `seconds_to_next` | Отключение передаёт код причины, описание и язык сообщения. Keepalive_send возвращает число секунд до следующей проверки через seconds_to_next. |
| `errmsg`, `errmsg_len`, `want_buf` | Last_error возвращает текст и его байтовую длину; want_buf выбирает выделенную копию вместо внутреннего указателя. Копию освобождают libssh2_free. |
| `method_type`, `prefs`, `algs` | method_type выбирает категорию алгоритма. prefs задаёт список предпочтений, methods возвращает согласованный алгоритм, supported_algs — массив доступных имён через algs. |

- [`net\ssh\keepalive_send`](../../docs/core_catalog/bindings/net.lm2#L33464)
- [`net\ssh\session_abstract`](../../docs/core_catalog/bindings/net.lm2#L33347)
- [`net\ssh\session_disconnect_ex`](../../docs/core_catalog/bindings/net.lm2#L32196)
- [`net\ssh\session_flag`](../../docs/core_catalog/bindings/net.lm2#L32105)
- [`net\ssh\session_handshake`](../../docs/core_catalog/bindings/net.lm2#L32283)
- [`net\ssh\session_last_errno`](../../docs/core_catalog/bindings/net.lm2#L33382)
- [`net\ssh\session_last_error`](../../docs/core_catalog/bindings/net.lm2#L32418)
- [`net\ssh\session_method_pref`](../../docs/core_catalog/bindings/net.lm2#L32182)
- [`net\ssh\session_methods`](../../docs/core_catalog/bindings/net.lm2#L32081)
- [`net\ssh\session_startup`](../../docs/core_catalog/bindings/net.lm2#L32092)
- [`net\ssh\session_supported_algs`](../../docs/core_catalog/bindings/net.lm2#L32170)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

`session` — существующий сеанс; запрос возвращает его banner, режим блокировки или тайм-аут. Get_timeout возвращает миллисекунды, get_read_timeout — секунды.

- [`net\ssh\session_banner_get`](../../docs/core_catalog/bindings/net.lm2#L33352)
- [`net\ssh\session_get_blocking`](../../docs/core_catalog/bindings/net.lm2#L33367)
- [`net\ssh\session_get_read_timeout`](../../docs/core_catalog/bindings/net.lm2#L33372)
- [`net\ssh\session_get_timeout`](../../docs/core_catalog/bindings/net.lm2#L33377)

<a id="example-capi_a6a231b558cfc21e"></a>
#### Пример: `net\ssh\session_get_blocking`

Переключение новой сессии в неблокирующий режим и чтение флага режима.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: net\ssh\libssh2\prepared\session_get_blocking(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_session` | Корректный только что выделенный `LIBSSH2_SESSION` после `libssh2_session_set_blocking(session,0)`. |

Условия примера:

- Успешно инициализируйте библиотеку и выделите сессию. Методу чтения не нужны сокет, согласование соединения или удалённый узел.
- Пример владеет сессией и освобождает её через `libssh2_session_free` до завершения жизненного цикла библиотеки.

В проверке примера ожидается: `0`.

[Пример на LMX](../../docs/core_catalog/bindings/systems_libssh2.help.lmx#L47) · [Тест на LMX](../../docs/core_catalog/bindings/systems_libssh2.help.lmx#L63)


### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`session` — освобождаемый сеанс SSH; освобождение завершает его время жизни после успешного возврата.

- [`net\ssh\session_free`](../../docs/core_catalog/bindings/net.lm2#L33362)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

| Аргументы | Назначение и применение |
| --- | --- |
| `my_alloc`, `my_free`, `my_realloc` | Необязательные функции выделения, освобождения и изменения размера памяти нового сеанса; NULL выбирает стандартную функцию. |
| `abstract` | Пользовательский указатель, связанный с сеансом и передаваемый его обработчикам. |

- [`net\ssh\session_init_ex`](../../docs/core_catalog/bindings/net.lm2#L31987)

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

- [`net\ssh\agent_connect`](../../docs/core_catalog/bindings/net.lm2#L33066)
- [`net\ssh\agent_disconnect`](../../docs/core_catalog/bindings/net.lm2#L33071)
- [`net\ssh\agent_list_identities`](../../docs/core_catalog/bindings/net.lm2#L33086)
- [`net\ssh\agent_sign`](../../docs/core_catalog/bindings/net.lm2#L32512)
- [`net\ssh\agent_userauth`](../../docs/core_catalog/bindings/net.lm2#L33121)
- [`net\ssh\channel_request_auth_agent`](../../docs/core_catalog/bindings/net.lm2#L33151)
- [`net\ssh\hostkey_hash`](../../docs/core_catalog/bindings/net.lm2#L32070)
- [`net\ssh\knownhost_add`](../../docs/core_catalog/bindings/net.lm2#L32564)
- [`net\ssh\knownhost_addc`](../../docs/core_catalog/bindings/net.lm2#L32531)
- [`net\ssh\knownhost_check`](../../docs/core_catalog/bindings/net.lm2#L32547)
- [`net\ssh\knownhost_checkp`](../../docs/core_catalog/bindings/net.lm2#L32346)
- [`net\ssh\knownhost_del`](../../docs/core_catalog/bindings/net.lm2#L33262)
- [`net\ssh\knownhost_readfile`](../../docs/core_catalog/bindings/net.lm2#L32308)
- [`net\ssh\knownhost_readline`](../../docs/core_catalog/bindings/net.lm2#L32615)
- [`net\ssh\knownhost_writefile`](../../docs/core_catalog/bindings/net.lm2#L32313)
- [`net\ssh\knownhost_writeline`](../../docs/core_catalog/bindings/net.lm2#L32463)
- [`net\ssh\publickey_add_ex`](../../docs/core_catalog/bindings/net.lm2#L32748)
- [`net\ssh\publickey_list_fetch`](../../docs/core_catalog/bindings/net.lm2#L33311)
- [`net\ssh\publickey_remove_ex`](../../docs/core_catalog/bindings/net.lm2#L32730)
- [`net\ssh\session_hostkey`](../../docs/core_catalog/bindings/net.lm2#L33425)
- [`net\ssh\userauth_authenticated`](../../docs/core_catalog/bindings/net.lm2#L33392)
- [`net\ssh\userauth_banner`](../../docs/core_catalog/bindings/net.lm2#L33413)
- [`net\ssh\userauth_hostbased_fromfile_ex`](../../docs/core_catalog/bindings/net.lm2#L32960)
- [`net\ssh\userauth_keyboard_interactive_ex`](../../docs/core_catalog/bindings/net.lm2#L32863)
- [`net\ssh\userauth_list`](../../docs/core_catalog/bindings/net.lm2#L32761)
- [`net\ssh\userauth_password_ex`](../../docs/core_catalog/bindings/net.lm2#L32830)
- [`net\ssh\userauth_publickey`](../../docs/core_catalog/bindings/net.lm2#L32479)
- [`net\ssh\userauth_publickey_fromfile_ex`](../../docs/core_catalog/bindings/net.lm2#L32879)
- [`net\ssh\userauth_publickey_frommemory`](../../docs/core_catalog/bindings/net.lm2#L32683)
- [`net\ssh\userauth_publickey_sk`](../../docs/core_catalog/bindings/net.lm2#L32635)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

| Аргументы | Назначение и применение |
| --- | --- |
| `agent`, `hosts` | Объект агента либо набор известных узлов, освобождаемый соответствующей free-функцией. |
| `pkey`, `pkey_list` | List_free освобождает список pkey_list, полученный у подсистемы pkey; shutdown завершает саму подсистему. |

- [`net\ssh\agent_free`](../../docs/core_catalog/bindings/net.lm2#L33076)
- [`net\ssh\knownhost_free`](../../docs/core_catalog/bindings/net.lm2#L33251)
- [`net\ssh\publickey_list_free`](../../docs/core_catalog/bindings/net.lm2#L33322)
- [`net\ssh\publickey_shutdown`](../../docs/core_catalog/bindings/net.lm2#L33299)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `agent`, `hosts` | Объект агента или набор известных узлов, записи которого обходятся; get_identity_path возвращает путь сокета агента. |
| `prev`, `store` | prev — предыдущая запись, NULL начинает обход; store получает следующую запись. |

- [`net\ssh\agent_get_identity`](../../docs/core_catalog/bindings/net.lm2#L33109)
- [`net\ssh\agent_get_identity_path`](../../docs/core_catalog/bindings/net.lm2#L33081)
- [`net\ssh\knownhost_get`](../../docs/core_catalog/bindings/net.lm2#L33274)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

`session` — сеанс, к которому привязывается новый объект агента, набора известных узлов или подсистемы открытых ключей.

- [`net\ssh\agent_init`](../../docs/core_catalog/bindings/net.lm2#L33332)
- [`net\ssh\knownhost_init`](../../docs/core_catalog/bindings/net.lm2#L33337)
- [`net\ssh\publickey_init`](../../docs/core_catalog/bindings/net.lm2#L33342)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

`agent` — объект агента; `path` задаёт путь его сокета для последующего подключения.

- [`net\ssh\agent_set_identity_path`](../../docs/core_catalog/bindings/net.lm2#L33097)

<a id="purpose-channels"></a>
## Каналы и команды

Канал удерживает отдельный поток обмена внутри SSH-сеанса, включая команды, shell и перенаправление.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`channel` — канал: close начинает закрытие, wait_closed ожидает его завершения, free освобождает объект канала.

- [`net\ssh\channel_close`](../../docs/core_catalog/bindings/net.lm2#L33131)
- [`net\ssh\channel_free`](../../docs/core_catalog/bindings/net.lm2#L33141)
- [`net\ssh\channel_wait_closed`](../../docs/core_catalog/bindings/net.lm2#L33161)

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

- [`net\ssh\channel_direct_streamlocal_ex`](../../docs/core_catalog/bindings/net.lm2#L32431)
- [`net\ssh\channel_direct_tcpip_ex`](../../docs/core_catalog/bindings/net.lm2#L32375)
- [`net\ssh\channel_eof`](../../docs/core_catalog/bindings/net.lm2#L33136)
- [`net\ssh\channel_flush_ex`](../../docs/core_catalog/bindings/net.lm2#L32037)
- [`net\ssh\channel_forward_accept`](../../docs/core_catalog/bindings/net.lm2#L33284)
- [`net\ssh\channel_forward_cancel`](../../docs/core_catalog/bindings/net.lm2#L33289)
- [`net\ssh\channel_forward_listen_ex`](../../docs/core_catalog/bindings/net.lm2#L32361)
- [`net\ssh\channel_handle_extended_data`](../../docs/core_catalog/bindings/net.lm2#L32021)
- [`net\ssh\channel_handle_extended_data2`](../../docs/core_catalog/bindings/net.lm2#L32026)
- [`net\ssh\channel_open_ex`](../../docs/core_catalog/bindings/net.lm2#L32977)
- [`net\ssh\channel_process_startup`](../../docs/core_catalog/bindings/net.lm2#L32910)
- [`net\ssh\channel_read_ex`](../../docs/core_catalog/bindings/net.lm2#L32225)
- [`net\ssh\channel_receive_window_adjust`](../../docs/core_catalog/bindings/net.lm2#L33018)
- [`net\ssh\channel_receive_window_adjust2`](../../docs/core_catalog/bindings/net.lm2#L33032)
- [`net\ssh\channel_request_pty_ex`](../../docs/core_catalog/bindings/net.lm2#L32849)
- [`net\ssh\channel_send_eof`](../../docs/core_catalog/bindings/net.lm2#L33156)
- [`net\ssh\channel_signal_ex`](../../docs/core_catalog/bindings/net.lm2#L32577)
- [`net\ssh\channel_wait_eof`](../../docs/core_catalog/bindings/net.lm2#L33166)
- [`net\ssh\channel_window_read_ex`](../../docs/core_catalog/bindings/net.lm2#L33194)
- [`net\ssh\channel_window_write_ex`](../../docs/core_catalog/bindings/net.lm2#L33205)
- [`net\ssh\channel_write_ex`](../../docs/core_catalog/bindings/net.lm2#L32230)
- [`net\ssh\channel_x11_req_ex`](../../docs/core_catalog/bindings/net.lm2#L32211)
- [`net\ssh\poll_channel_read`](../../docs/core_catalog/bindings/net.lm2#L32010)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `channel`, `sftp` | channel — канал удалённого процесса; sftp — подсистема, канал которой возвращает get_channel. |
| `exitsignal`, `exitsignal_len`, `errmsg`, `errmsg_len`, `langtag`, `langtag_len` | Выходы получают сигнал завершения, описание ошибки и язык с отдельными байтовыми длинами. |
| `width`, `height`, `width_px`, `height_px` | Request_pty_size меняет размер терминала: столбцы/строки и дополнительный размер в пикселях. |

- [`net\ssh\channel_get_exit_signal`](../../docs/core_catalog/bindings/net.lm2#L33182)
- [`net\ssh\channel_get_exit_status`](../../docs/core_catalog/bindings/net.lm2#L33146)
- [`net\ssh\channel_request_pty_size_ex`](../../docs/core_catalog/bindings/net.lm2#L32120)
- [`net\ssh\sftp_get_channel`](../../docs/core_catalog/bindings/net.lm2#L33474)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `channel`, `blocking` | Канал и флаг блокирующего режима; режим связан с содержащим канал сеансом. |
| `varname`, `varname_len`, `value`, `value_len` | Имя и значение переменной окружения удалённого процесса, каждое со своей байтовой длиной. |

- [`net\ssh\channel_set_blocking`](../../docs/core_catalog/bindings/net.lm2#L31999)
- [`net\ssh\channel_setenv_ex`](../../docs/core_catalog/bindings/net.lm2#L32924)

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

- [`net\ssh\scp_recv`](../../docs/core_catalog/bindings/net.lm2#L33437)
- [`net\ssh\scp_recv2`](../../docs/core_catalog/bindings/net.lm2#L33442)
- [`net\ssh\scp_send64`](../../docs/core_catalog/bindings/net.lm2#L32329)
- [`net\ssh\scp_send_ex`](../../docs/core_catalog/bindings/net.lm2#L32391)
- [`net\ssh\session_block_directions`](../../docs/core_catalog/bindings/net.lm2#L33357)
- [`net\ssh\sftp_fstat_ex`](../../docs/core_catalog/bindings/net.lm2#L32296)
- [`net\ssh\sftp_fstatvfs`](../../docs/core_catalog/bindings/net.lm2#L33241)
- [`net\ssh\sftp_fsync`](../../docs/core_catalog/bindings/net.lm2#L33220)
- [`net\ssh\sftp_last_error`](../../docs/core_catalog/bindings/net.lm2#L33479)
- [`net\ssh\sftp_mkdir_ex`](../../docs/core_catalog/bindings/net.lm2#L32814)
- [`net\ssh\sftp_open_ex`](../../docs/core_catalog/bindings/net.lm2#L32993)
- [`net\ssh\sftp_open_ex_r`](../../docs/core_catalog/bindings/net.lm2#L32715)
- [`net\ssh\sftp_posix_rename_ex`](../../docs/core_catalog/bindings/net.lm2#L32698)
- [`net\ssh\sftp_read`](../../docs/core_catalog/bindings/net.lm2#L32589)
- [`net\ssh\sftp_readdir_ex`](../../docs/core_catalog/bindings/net.lm2#L32665)
- [`net\ssh\sftp_rename_ex`](../../docs/core_catalog/bindings/net.lm2#L32940)
- [`net\ssh\sftp_rmdir_ex`](../../docs/core_catalog/bindings/net.lm2#L32785)
- [`net\ssh\sftp_seek`](../../docs/core_catalog/bindings/net.lm2#L33005)
- [`net\ssh\sftp_seek64`](../../docs/core_catalog/bindings/net.lm2#L32272)
- [`net\ssh\sftp_stat_ex`](../../docs/core_catalog/bindings/net.lm2#L32800)
- [`net\ssh\sftp_statvfs`](../../docs/core_catalog/bindings/net.lm2#L32649)
- [`net\ssh\sftp_symlink_ex`](../../docs/core_catalog/bindings/net.lm2#L32895)
- [`net\ssh\sftp_tell`](../../docs/core_catalog/bindings/net.lm2#L33225)
- [`net\ssh\sftp_tell64`](../../docs/core_catalog/bindings/net.lm2#L33230)
- [`net\ssh\sftp_unlink_ex`](../../docs/core_catalog/bindings/net.lm2#L32773)
- [`net\ssh\sftp_write`](../../docs/core_catalog/bindings/net.lm2#L32601)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`handle` — закрываемый файл/каталог; `sftp` — завершаемая подсистема передачи файлов.

- [`net\ssh\sftp_close_handle`](../../docs/core_catalog/bindings/net.lm2#L33215)
- [`net\ssh\sftp_shutdown`](../../docs/core_catalog/bindings/net.lm2#L33484)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

`session` — установленный SSH-сеанс, внутри которого создаётся подсистема SFTP.

- [`net\ssh\sftp_init`](../../docs/core_catalog/bindings/net.lm2#L33387)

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

- [`net\ssh\banner_set`](../../docs/core_catalog/bindings/net.lm2#L33403)
- [`net\ssh\base64_decode`](../../docs/core_catalog/bindings/net.lm2#L32494)
- [`net\ssh\crypto_engine`](../../docs/core_catalog/bindings/net.lm2#L33055)
- [`net\ssh\exit`](../../docs/core_catalog/bindings/net.lm2#L33499)
- [`net\ssh\free`](../../docs/core_catalog/bindings/net.lm2#L33453)
- [`net\ssh\init`](../../docs/core_catalog/bindings/net.lm2#L33494)
- [`net\ssh\poll`](../../docs/core_catalog/bindings/net.lm2#L33045)
- [`net\ssh\sign_sk`](../../docs/core_catalog/bindings/net.lm2#L32447)
- [`net\ssh\trace`](../../docs/core_catalog/bindings/net.lm2#L32048)
- [`net\ssh\trace_sethandler`](../../docs/core_catalog/bindings/net.lm2#L32404)
- [`net\ssh\version`](../../docs/core_catalog/bindings/net.lm2#L31973)

[Все группы операторов](../operators.ru.md)
