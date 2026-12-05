# Передача данных и запросы

Передача данных и запросы — библиотеки Apache APR-util, libcurl и lwIP.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

Группа: `net`.

Передача начинается с настройки URL, обработчиков данных и параметров запроса. Easy-интерфейс выполняет отдельную передачу; multi обслуживает несколько передач. После завершения получают код результата и сведения о соединении, затем освобождают его объекты.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libcurl | [Справка](../../docs/core_catalog/bindings/base_curl.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_curl.lm3) | Передача по URL, вспомогательные операции протоколов и дескрипторы easy/multi. |
| lwIP | [Справка](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/control_extra_lwip.lm3) | Компактный стек IP/TCP/UDP с явной настройкой платформенного слоя и аллокатора. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |

<a id="purpose-http-transfer"></a>
## Передача данных и запросы

### Получение типизированного результата

Форма getinfo задаёт точный тип результата запроса сведений о передаче.

- `net\Wcurl_easy_getinfo_err_curl_certinfo`
- `net\Wcurl_easy_getinfo_err_curl_off_t`
- `net\Wcurl_easy_getinfo_err_curl_slist`
- `net\Wcurl_easy_getinfo_err_curl_socket`
- `net\Wcurl_easy_getinfo_err_curl_tlssessioninfo`
- `net\Wcurl_easy_getinfo_err_double`
- `net\Wcurl_easy_getinfo_err_long`
- `net\Wcurl_easy_getinfo_err_string`

### Настройка типизированных параметров

Форма setopt задаёт тип передаваемого значения или callback.

- `net\Wcurl_easy_setopt_err_CURLSH`
- `net\Wcurl_easy_setopt_err_FILE`
- `net\Wcurl_easy_setopt_err_cb_data`
- `net\Wcurl_easy_setopt_err_chunk_bgn_cb`
- `net\Wcurl_easy_setopt_err_chunk_end_cb`
- `net\Wcurl_easy_setopt_err_close_socket_cb`
- `net\Wcurl_easy_setopt_err_conv_cb`
- `net\Wcurl_easy_setopt_err_curl`
- `net\Wcurl_easy_setopt_err_curl_httpost`
- `net\Wcurl_easy_setopt_err_curl_mimepost`
- `net\Wcurl_easy_setopt_err_curl_off_t`
- `net\Wcurl_easy_setopt_err_curl_slist`
- `net\Wcurl_easy_setopt_err_curlu`
- `net\Wcurl_easy_setopt_err_debug_cb`
- `net\Wcurl_easy_setopt_err_error_buffer`
- `net\Wcurl_easy_setopt_err_fnmatch_cb`
- `net\Wcurl_easy_setopt_err_hstsread_cb`
- `net\Wcurl_easy_setopt_err_hstswrite_cb`
- `net\Wcurl_easy_setopt_err_interleave_cb`
- `net\Wcurl_easy_setopt_err_ioctl_cb`
- `net\Wcurl_easy_setopt_err_long`
- `net\Wcurl_easy_setopt_err_opensocket_cb`
- `net\Wcurl_easy_setopt_err_postfields`
- `net\Wcurl_easy_setopt_err_prereq_cb`
- `net\Wcurl_easy_setopt_err_progress_cb`
- `net\Wcurl_easy_setopt_err_read_cb`
- `net\Wcurl_easy_setopt_err_resolver_start_callback`
- `net\Wcurl_easy_setopt_err_seek_cb`
- `net\Wcurl_easy_setopt_err_sockopt_cb`
- `net\Wcurl_easy_setopt_err_ssh_hostkey_cb`
- `net\Wcurl_easy_setopt_err_ssh_key_cb`
- `net\Wcurl_easy_setopt_err_ssl_ctx_cb`
- `net\Wcurl_easy_setopt_err_string`
- `net\Wcurl_easy_setopt_err_trailer_cb`
- `net\Wcurl_easy_setopt_err_write_callback`
- `net\Wcurl_easy_setopt_err_xferinfo_cb`
- `net\Wcurl_multi_setopt_err_cb_data`
- `net\Wcurl_multi_setopt_err_charpp`
- `net\Wcurl_multi_setopt_err_curl_off_t`
- `net\Wcurl_multi_setopt_err_long`
- `net\Wcurl_multi_setopt_err_notifycb`
- `net\Wcurl_multi_setopt_err_pushcb`
- `net\Wcurl_multi_setopt_err_socketcb`
- `net\Wcurl_multi_setopt_err_timercb`

### Символы, строки и преобразования

Вспомогательные функции сравнивают и преобразуют текстовые значения.

- `net\apr_uri_parse` — Разобрать URI и заполнить все переданные поля `apr_uri_t`.
- `net\apr_uri_parse_hostinfo` — Разобрать адрес для `CONNECT`, содержащий только часть `hostinfo`.
- `net\apr_uri_port_of_scheme`
- `net\apr_uri_unparse` — Преобразовать структуру `apr_uri_t` в строку URI.
- `net\curl_getdate`
- `net\curl_getenv`
- `net\curl_maprintf`
- `net\curl_mfprintf`
- `net\curl_mprintf`
- `net\curl_msnprintf`
- `net\curl_msprintf`
- `net\curl_mvaprintf`
- `net\curl_mvfprintf`
- `net\curl_mvprintf`
- `net\curl_mvsnprintf`
- `net\curl_mvsprintf`
- `net\curl_strequal`
- `net\curl_strnequal`
- `net\fread`
- `net\fwrite`
- `net\strcasecmp`
- `net\strncasecmp`

<a id="example-capi_24a6fc47304e058f"></a>
#### Пример: `net\curl_strequal`

Сравнение двух ASCII-имён протоколов без учёта регистра.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_base_curl\capi_24a6fc47304e058f(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `s1` | `"HTTP"` — ASCII-строка с завершающим нулём. |
| `s2` | `"http"` — Те же буквы в другом регистре. |

Условия примера:

- Используйте закреплённый символ совместимости `curl_strequal`. Передача по сети не выполняется.

В проверке примера ожидается: `1`.

[Пример на LMX](../../docs/core_catalog/bindings/base_curl.help.lmx#L53) · [Тест на LMX](../../docs/core_catalog/bindings/base_curl.help.lmx#L70)


### Одна передача: easy

Создайте easy-объект, задайте параметры, выполните передачу и запросите её результат.

- `net\curl_easy_cleanup`
- `net\curl_easy_duphandle`
- `net\curl_easy_getinfo`
- `net\curl_easy_init`
- `net\curl_easy_option_by_id`
- `net\curl_easy_option_by_name`
- `net\curl_easy_option_next`
- `net\curl_easy_pause`
- `net\curl_easy_recv`
- `net\curl_easy_reset`
- `net\curl_easy_send`
- `net\curl_easy_setopt`
- `net\curl_easy_ssls_export`
- `net\curl_easy_ssls_import`
- `net\curl_easy_strerror`
- `net\curl_easy_upkeep`

### URL и заголовки

Разбор и кодирование URL отделены от формирования и чтения заголовков запроса.

- `net\curl_easy_escape`
- `net\curl_easy_header`
- `net\curl_easy_nextheader`
- `net\curl_easy_unescape`
- `net\curl_escape`
- `net\curl_pushheader_byname`
- `net\curl_pushheader_bynum`
- `net\curl_slist_append`
- `net\curl_slist_free_all`
- `net\curl_unescape`
- `net\curl_url` — Создать новый дескриптор `CURLU` через `curl_url()` и вернуть указатель на него.
- `net\curl_url_cleanup` — Освободить дескриптор `CURLU` и ресурсы разбора URL через `curl_url_cleanup()`.
- `net\curl_url_dup` — Скопировать дескриптор `CURLU` через `curl_url_dup()` и вернуть новую копию.
- `net\curl_url_get` — Извлечь указанную часть URL из дескриптора `CURLU` через `curl_url_get()`.
- `net\curl_url_set` — Задать указанную часть URL в дескрипторе `CURLU` через `curl_url_set()`.
- `net\curl_url_strerror` — Получить понятное человеку сообщение об ошибке по `CURLUcode` через `curl_url_strerror()`.
- `net\pbuf_add_header`
- `net\pbuf_add_header_force`
- `net\pbuf_free_header`
- `net\pbuf_header`
- `net\pbuf_header_force`
- `net\pbuf_remove_header`

### Тело запроса и multipart

Части multipart задают данные, имя поля и связанные заголовки тела запроса.

- `net\curl_easy_perform`
- `net\curl_formadd`
- `net\curl_formfree`
- `net\curl_formget`
- `net\curl_mime_addpart`
- `net\curl_mime_data`
- `net\curl_mime_data_cb`
- `net\curl_mime_encoder`
- `net\curl_mime_filedata`
- `net\curl_mime_filename`
- `net\curl_mime_free`
- `net\curl_mime_headers`
- `net\curl_mime_init`
- `net\curl_mime_name`
- `net\curl_mime_subparts`
- `net\curl_mime_type`

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

- `net\curl_free`

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

- `net\curl_global_cleanup`
- `net\curl_global_init`
- `net\curl_global_init_mem`
- `net\curl_global_sslset`
- `net\curl_global_trace`
- `net\curl_version`
- `net\curl_version_info`

### Несколько передач: multi

Multi объединяет передачи и сообщает, когда им требуется сокет, таймер или обработка завершения.

- `net\curl_multi_add_handle`
- `net\curl_multi_assign`
- `net\curl_multi_cleanup`
- `net\curl_multi_fdset`
- `net\curl_multi_get_handles`
- `net\curl_multi_get_offt`
- `net\curl_multi_info_read`
- `net\curl_multi_init`
- `net\curl_multi_notify_disable`
- `net\curl_multi_notify_enable`
- `net\curl_multi_perform`
- `net\curl_multi_poll`
- `net\curl_multi_remove_handle`
- `net\curl_multi_setopt`
- `net\curl_multi_socket`
- `net\curl_multi_socket_action`
- `net\curl_multi_socket_all`
- `net\curl_multi_strerror`
- `net\curl_multi_timeout`
- `net\curl_multi_wait`
- `net\curl_multi_waitfds`
- `net\curl_multi_wakeup`

### Общие данные передач

Объект share объединяет выбранные данные между передачами и задаёт обработчики их блокировки.

- `net\curl_share_cleanup`
- `net\curl_share_init`
- `net\curl_share_setopt`
- `net\curl_share_strerror`

### Передача и приём данных

Операции передают очередной блок или сообщают о полученных данных; результат учитывают вместе с длиной передачи.

- `net\curl_ws_meta`
- `net\curl_ws_recv`
- `net\curl_ws_send`
- `net\curl_ws_start_frame`

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
