# Защищённые соединения SSH

Защищённые соединения SSH — библиотека libssh2.

[Все группы операторов](../operators.ru.md)

Группа: `net\ssh`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| libssh2 | [Справка](../../docs/core_catalog/bindings/systems_libssh2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_libssh2.lm3) | [Каталог](../../docs/core_catalog/catalog/systems_libssh2.lmx) |

## Содержание

- [Сеансы и соединения](#purpose-session)
- [Аутентификация и ключи](#purpose-authentication)
- [Каналы и команды](#purpose-channels)
- [Передача файлов](#purpose-files)
- [Настройка, ресурсы и диагностика](#purpose-resources)

<a id="purpose-session"></a>
## Сеансы и соединения

- [`net\ssh\libssh2_keepalive_config`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L159)
- [`net\ssh\libssh2_keepalive_send`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L160)
- [`net\ssh\libssh2_session_abstract`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L190)
- [`net\ssh\libssh2_session_banner_get`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L191)
- [`net\ssh\libssh2_session_banner_set`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L192)
- [`net\ssh\libssh2_session_callback_set`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L194)
- [`net\ssh\libssh2_session_callback_set2`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L195)
- [`net\ssh\libssh2_session_disconnect_ex`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L197)
- [`net\ssh\libssh2_session_flag`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L198)
- [`net\ssh\libssh2_session_free`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L199)
- [`net\ssh\libssh2_session_get_blocking`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L200)
- [`net\ssh\libssh2_session_get_read_timeout`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L201)
- [`net\ssh\libssh2_session_get_timeout`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L202)
- [`net\ssh\libssh2_session_handshake`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L203)
- [`net\ssh\libssh2_session_init_ex`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L206)
- [`net\ssh\libssh2_session_last_errno`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L207)
- [`net\ssh\libssh2_session_last_error`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L208)
- [`net\ssh\libssh2_session_method_pref`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L209)
- [`net\ssh\libssh2_session_methods`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L210)
- [`net\ssh\libssh2_session_set_blocking`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L211)
- [`net\ssh\libssh2_session_set_last_error`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L212)
- [`net\ssh\libssh2_session_set_read_timeout`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L213)
- [`net\ssh\libssh2_session_set_timeout`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L214)
- [`net\ssh\libssh2_session_startup`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L215)
- [`net\ssh\libssh2_session_supported_algs`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L216)

<a id="example-capi_a6a231b558cfc21e"></a>
### Пример: `net\ssh\libssh2_session_get_blocking`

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

[Пример и проверка результата](../../docs/core_catalog/bindings/systems_libssh2.help.lmx)

<a id="purpose-authentication"></a>
## Аутентификация и ключи

- [`net\ssh\libssh2_agent_connect`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L90)
- [`net\ssh\libssh2_agent_disconnect`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L91)
- [`net\ssh\libssh2_agent_free`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L92)
- [`net\ssh\libssh2_agent_get_identity`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L93)
- [`net\ssh\libssh2_agent_get_identity_path`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L94)
- [`net\ssh\libssh2_agent_init`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L95)
- [`net\ssh\libssh2_agent_list_identities`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L96)
- [`net\ssh\libssh2_agent_set_identity_path`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L97)
- [`net\ssh\libssh2_agent_sign`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L98)
- [`net\ssh\libssh2_agent_userauth`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L99)
- [`net\ssh\libssh2_channel_request_auth_agent`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L130)
- [`net\ssh\libssh2_hostkey_hash`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L157)
- [`net\ssh\libssh2_knownhost_add`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L161)
- [`net\ssh\libssh2_knownhost_addc`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L162)
- [`net\ssh\libssh2_knownhost_check`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L163)
- [`net\ssh\libssh2_knownhost_checkp`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L164)
- [`net\ssh\libssh2_knownhost_del`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L165)
- [`net\ssh\libssh2_knownhost_free`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L166)
- [`net\ssh\libssh2_knownhost_get`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L167)
- [`net\ssh\libssh2_knownhost_init`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L168)
- [`net\ssh\libssh2_knownhost_readfile`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L169)
- [`net\ssh\libssh2_knownhost_readline`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L170)
- [`net\ssh\libssh2_knownhost_writefile`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L171)
- [`net\ssh\libssh2_knownhost_writeline`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L172)
- [`net\ssh\libssh2_publickey_add_ex`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L176)
- [`net\ssh\libssh2_publickey_init`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L179)
- [`net\ssh\libssh2_publickey_list_fetch`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L180)
- [`net\ssh\libssh2_publickey_list_free`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L181)
- [`net\ssh\libssh2_publickey_remove_ex`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L183)
- [`net\ssh\libssh2_publickey_shutdown`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L184)
- [`net\ssh\libssh2_session_hostkey`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L204)
- [`net\ssh\libssh2_userauth_authenticated`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L266)
- [`net\ssh\libssh2_userauth_banner`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L267)
- [`net\ssh\libssh2_userauth_hostbased_fromfile_ex`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L269)
- [`net\ssh\libssh2_userauth_keyboard_interactive_ex`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L271)
- [`net\ssh\libssh2_userauth_list`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L272)
- [`net\ssh\libssh2_userauth_password_ex`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L274)
- [`net\ssh\libssh2_userauth_publickey`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L275)
- [`net\ssh\libssh2_userauth_publickey_fromfile_ex`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L277)
- [`net\ssh\libssh2_userauth_publickey_frommemory`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L278)
- [`net\ssh\libssh2_userauth_publickey_sk`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L279)

<a id="purpose-channels"></a>
## Каналы и команды

- [`net\ssh\libssh2_channel_close`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L103)
- [`net\ssh\libssh2_channel_direct_streamlocal_ex`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L104)
- [`net\ssh\libssh2_channel_direct_tcpip_ex`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L106)
- [`net\ssh\libssh2_channel_eof`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L107)
- [`net\ssh\libssh2_channel_flush_ex`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L110)
- [`net\ssh\libssh2_channel_forward_accept`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L112)
- [`net\ssh\libssh2_channel_forward_cancel`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L113)
- [`net\ssh\libssh2_channel_forward_listen_ex`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L115)
- [`net\ssh\libssh2_channel_free`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L116)
- [`net\ssh\libssh2_channel_get_exit_signal`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L117)
- [`net\ssh\libssh2_channel_get_exit_status`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L118)
- [`net\ssh\libssh2_channel_handle_extended_data`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L119)
- [`net\ssh\libssh2_channel_handle_extended_data2`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L120)
- [`net\ssh\libssh2_channel_open_ex`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L122)
- [`net\ssh\libssh2_channel_process_startup`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L124)
- [`net\ssh\libssh2_channel_read_ex`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L126)
- [`net\ssh\libssh2_channel_receive_window_adjust`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L128)
- [`net\ssh\libssh2_channel_receive_window_adjust2`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L129)
- [`net\ssh\libssh2_channel_request_pty_ex`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L132)
- [`net\ssh\libssh2_channel_request_pty_size_ex`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L134)
- [`net\ssh\libssh2_channel_send_eof`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L135)
- [`net\ssh\libssh2_channel_set_blocking`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L136)
- [`net\ssh\libssh2_channel_setenv_ex`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L138)
- [`net\ssh\libssh2_channel_signal_ex`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L141)
- [`net\ssh\libssh2_channel_wait_closed`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L143)
- [`net\ssh\libssh2_channel_wait_eof`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L144)
- [`net\ssh\libssh2_channel_window_read_ex`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L146)
- [`net\ssh\libssh2_channel_window_write_ex`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L148)
- [`net\ssh\libssh2_channel_write_ex`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L150)
- [`net\ssh\libssh2_channel_x11_req_ex`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L153)
- [`net\ssh\libssh2_poll_channel_read`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L174)
- [`net\ssh\libssh2_sftp_get_channel`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L225)

<a id="purpose-files"></a>
## Передача файлов

- [`net\ssh\libssh2_scp_recv`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L185)
- [`net\ssh\libssh2_scp_recv2`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L186)
- [`net\ssh\libssh2_scp_send64`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L188)
- [`net\ssh\libssh2_scp_send_ex`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L189)
- [`net\ssh\libssh2_session_block_directions`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L193)
- [`net\ssh\libssh2_sftp_close_handle`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L218)
- [`net\ssh\libssh2_sftp_fstat_ex`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L222)
- [`net\ssh\libssh2_sftp_fstatvfs`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L223)
- [`net\ssh\libssh2_sftp_fsync`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L224)
- [`net\ssh\libssh2_sftp_init`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L226)
- [`net\ssh\libssh2_sftp_last_error`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L227)
- [`net\ssh\libssh2_sftp_mkdir_ex`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L230)
- [`net\ssh\libssh2_sftp_open_ex`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L232)
- [`net\ssh\libssh2_sftp_open_ex_r`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L233)
- [`net\ssh\libssh2_sftp_posix_rename_ex`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L237)
- [`net\ssh\libssh2_sftp_read`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L238)
- [`net\ssh\libssh2_sftp_readdir_ex`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L240)
- [`net\ssh\libssh2_sftp_rename_ex`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L244)
- [`net\ssh\libssh2_sftp_rmdir_ex`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L247)
- [`net\ssh\libssh2_sftp_seek`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L248)
- [`net\ssh\libssh2_sftp_seek64`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L249)
- [`net\ssh\libssh2_sftp_shutdown`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L251)
- [`net\ssh\libssh2_sftp_stat_ex`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L253)
- [`net\ssh\libssh2_sftp_statvfs`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L254)
- [`net\ssh\libssh2_sftp_symlink_ex`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L256)
- [`net\ssh\libssh2_sftp_tell`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L257)
- [`net\ssh\libssh2_sftp_tell64`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L258)
- [`net\ssh\libssh2_sftp_unlink_ex`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L260)
- [`net\ssh\libssh2_sftp_write`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L261)

<a id="purpose-resources"></a>
## Настройка, ресурсы и диагностика

- [`net\ssh\libssh2_banner_set`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L100)
- [`net\ssh\libssh2_base64_decode`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L101)
- [`net\ssh\libssh2_crypto_engine`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L154)
- [`net\ssh\libssh2_exit`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L155)
- [`net\ssh\libssh2_free`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L156)
- [`net\ssh\libssh2_init`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L158)
- [`net\ssh\libssh2_poll`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L173)
- [`net\ssh\libssh2_sign_sk`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L262)
- [`net\ssh\libssh2_trace`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L263)
- [`net\ssh\libssh2_trace_sethandler`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L265)
- [`net\ssh\libssh2_version`](../../docs/core_catalog/catalog/systems_libssh2.lmx#L280)

[Все группы операторов](../operators.ru.md)
