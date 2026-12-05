# Защищённые соединения SSH

Защищённые соединения SSH — библиотека libssh2.

[Все группы операторов](../operators.ru.md)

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

- `net\ssh\libssh2_keepalive_config`
- `net\ssh\libssh2_session_banner_set`
- `net\ssh\libssh2_session_callback_set`
- `net\ssh\libssh2_session_callback_set2`
- `net\ssh\libssh2_session_set_blocking`
- `net\ssh\libssh2_session_set_last_error`
- `net\ssh\libssh2_session_set_read_timeout`
- `net\ssh\libssh2_session_set_timeout`

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

- `net\ssh\libssh2_keepalive_send`
- `net\ssh\libssh2_session_abstract`
- `net\ssh\libssh2_session_disconnect_ex`
- `net\ssh\libssh2_session_flag`
- `net\ssh\libssh2_session_handshake`
- `net\ssh\libssh2_session_last_errno`
- `net\ssh\libssh2_session_last_error`
- `net\ssh\libssh2_session_method_pref`
- `net\ssh\libssh2_session_methods`
- `net\ssh\libssh2_session_startup`
- `net\ssh\libssh2_session_supported_algs`

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

- `net\ssh\libssh2_session_banner_get`
- `net\ssh\libssh2_session_get_blocking`
- `net\ssh\libssh2_session_get_read_timeout`
- `net\ssh\libssh2_session_get_timeout`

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

- `net\ssh\libssh2_session_free`

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

- `net\ssh\libssh2_session_init_ex`

<a id="purpose-authentication"></a>
## Аутентификация и ключи

Выбранный способ аутентификации связывает пользователя с паролем, ключом или ответами на запросы сервера.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

- `net\ssh\libssh2_agent_connect`
- `net\ssh\libssh2_agent_disconnect`
- `net\ssh\libssh2_agent_list_identities`
- `net\ssh\libssh2_agent_sign`
- `net\ssh\libssh2_agent_userauth`
- `net\ssh\libssh2_channel_request_auth_agent`
- `net\ssh\libssh2_hostkey_hash`
- `net\ssh\libssh2_knownhost_add`
- `net\ssh\libssh2_knownhost_addc`
- `net\ssh\libssh2_knownhost_check`
- `net\ssh\libssh2_knownhost_checkp`
- `net\ssh\libssh2_knownhost_del`
- `net\ssh\libssh2_knownhost_readfile`
- `net\ssh\libssh2_knownhost_readline`
- `net\ssh\libssh2_knownhost_writefile`
- `net\ssh\libssh2_knownhost_writeline`
- `net\ssh\libssh2_publickey_add_ex`
- `net\ssh\libssh2_publickey_list_fetch`
- `net\ssh\libssh2_publickey_remove_ex`
- `net\ssh\libssh2_session_hostkey`
- `net\ssh\libssh2_userauth_authenticated`
- `net\ssh\libssh2_userauth_banner`
- `net\ssh\libssh2_userauth_hostbased_fromfile_ex`
- `net\ssh\libssh2_userauth_keyboard_interactive_ex`
- `net\ssh\libssh2_userauth_list`
- `net\ssh\libssh2_userauth_password_ex`
- `net\ssh\libssh2_userauth_publickey`
- `net\ssh\libssh2_userauth_publickey_fromfile_ex`
- `net\ssh\libssh2_userauth_publickey_frommemory`
- `net\ssh\libssh2_userauth_publickey_sk`

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

- `net\ssh\libssh2_agent_free`
- `net\ssh\libssh2_knownhost_free`
- `net\ssh\libssh2_publickey_list_free`
- `net\ssh\libssh2_publickey_shutdown`

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

- `net\ssh\libssh2_agent_get_identity`
- `net\ssh\libssh2_agent_get_identity_path`
- `net\ssh\libssh2_knownhost_get`

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

- `net\ssh\libssh2_agent_init`
- `net\ssh\libssh2_knownhost_init`
- `net\ssh\libssh2_publickey_init`

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

- `net\ssh\libssh2_agent_set_identity_path`

<a id="purpose-channels"></a>
## Каналы и команды

Канал удерживает отдельный поток обмена внутри SSH-сеанса, включая команды, shell и перенаправление.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

- `net\ssh\libssh2_channel_close`
- `net\ssh\libssh2_channel_free`
- `net\ssh\libssh2_channel_wait_closed`

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

- `net\ssh\libssh2_channel_direct_streamlocal_ex`
- `net\ssh\libssh2_channel_direct_tcpip_ex`
- `net\ssh\libssh2_channel_eof`
- `net\ssh\libssh2_channel_flush_ex`
- `net\ssh\libssh2_channel_forward_accept`
- `net\ssh\libssh2_channel_forward_cancel`
- `net\ssh\libssh2_channel_forward_listen_ex`
- `net\ssh\libssh2_channel_handle_extended_data`
- `net\ssh\libssh2_channel_handle_extended_data2`
- `net\ssh\libssh2_channel_open_ex`
- `net\ssh\libssh2_channel_process_startup`
- `net\ssh\libssh2_channel_read_ex`
- `net\ssh\libssh2_channel_receive_window_adjust`
- `net\ssh\libssh2_channel_receive_window_adjust2`
- `net\ssh\libssh2_channel_request_pty_ex`
- `net\ssh\libssh2_channel_send_eof`
- `net\ssh\libssh2_channel_signal_ex`
- `net\ssh\libssh2_channel_wait_eof`
- `net\ssh\libssh2_channel_window_read_ex`
- `net\ssh\libssh2_channel_window_write_ex`
- `net\ssh\libssh2_channel_write_ex`
- `net\ssh\libssh2_channel_x11_req_ex`
- `net\ssh\libssh2_poll_channel_read`

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

- `net\ssh\libssh2_channel_get_exit_signal`
- `net\ssh\libssh2_channel_get_exit_status`
- `net\ssh\libssh2_channel_request_pty_size_ex`
- `net\ssh\libssh2_sftp_get_channel`

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

- `net\ssh\libssh2_channel_set_blocking`
- `net\ssh\libssh2_channel_setenv_ex`

<a id="purpose-files"></a>
## Передача файлов

SFTP и SCP задают файловый обмен с собственными дескрипторами и состоянием передачи.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

- `net\ssh\libssh2_scp_recv`
- `net\ssh\libssh2_scp_recv2`
- `net\ssh\libssh2_scp_send64`
- `net\ssh\libssh2_scp_send_ex`
- `net\ssh\libssh2_session_block_directions`
- `net\ssh\libssh2_sftp_fstat_ex`
- `net\ssh\libssh2_sftp_fstatvfs`
- `net\ssh\libssh2_sftp_fsync`
- `net\ssh\libssh2_sftp_last_error`
- `net\ssh\libssh2_sftp_mkdir_ex`
- `net\ssh\libssh2_sftp_open_ex`
- `net\ssh\libssh2_sftp_open_ex_r`
- `net\ssh\libssh2_sftp_posix_rename_ex`
- `net\ssh\libssh2_sftp_read`
- `net\ssh\libssh2_sftp_readdir_ex`
- `net\ssh\libssh2_sftp_rename_ex`
- `net\ssh\libssh2_sftp_rmdir_ex`
- `net\ssh\libssh2_sftp_seek`
- `net\ssh\libssh2_sftp_seek64`
- `net\ssh\libssh2_sftp_stat_ex`
- `net\ssh\libssh2_sftp_statvfs`
- `net\ssh\libssh2_sftp_symlink_ex`
- `net\ssh\libssh2_sftp_tell`
- `net\ssh\libssh2_sftp_tell64`
- `net\ssh\libssh2_sftp_unlink_ex`
- `net\ssh\libssh2_sftp_write`

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

- `net\ssh\libssh2_sftp_close_handle`
- `net\ssh\libssh2_sftp_shutdown`

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

- `net\ssh\libssh2_sftp_init`

<a id="purpose-resources"></a>
## Настройка, ресурсы и диагностика

Настройки определяют режим работы; коды и тексты ошибок описывают исход операций сеанса.

- `net\ssh\libssh2_banner_set`
- `net\ssh\libssh2_base64_decode`
- `net\ssh\libssh2_crypto_engine`
- `net\ssh\libssh2_exit`
- `net\ssh\libssh2_free`
- `net\ssh\libssh2_init`
- `net\ssh\libssh2_poll`
- `net\ssh\libssh2_sign_sk`
- `net\ssh\libssh2_trace`
- `net\ssh\libssh2_trace_sethandler`
- `net\ssh\libssh2_version`

[Все группы операторов](../operators.ru.md)
