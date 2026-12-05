# Передача данных и запросы

Передача данных и запросы — библиотеки Apache APR-util, libcurl и lwIP.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net`.

Передача начинается с настройки URL, обработчиков данных и параметров запроса. Easy-интерфейс выполняет отдельную передачу; multi обслуживает несколько передач. После завершения получают код результата и сведения о соединении, затем освобождают его объекты.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libcurl | [Справка](../../docs/core_catalog/bindings/base_curl.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L1661) | Передача по URL, вспомогательные операции протоколов и дескрипторы easy/multi. |
| lwIP | [Справка](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L19968) | Компактный стек IP/TCP/UDP с явной настройкой платформенного слоя и аллокатора. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L955) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |

<a id="purpose-http-transfer"></a>
## Передача данных и запросы

### Получение типизированного результата

Форма getinfo задаёт точный тип результата запроса сведений о передаче.

Эти служебные функции не принимают аргументов. Header libcurl использует их для сообщения о несовместимом типе аргумента getinfo; обычные операции выполняются через curl_easy_getinfo.

- [`net\Wcurl_easy_getinfo_err_curl_certinfo`](../../docs/core_catalog/bindings/net.lm2#L2286)
- [`net\Wcurl_easy_getinfo_err_curl_off_t`](../../docs/core_catalog/bindings/net.lm2#L2291)
- [`net\Wcurl_easy_getinfo_err_curl_slist`](../../docs/core_catalog/bindings/net.lm2#L2296)
- [`net\Wcurl_easy_getinfo_err_curl_socket`](../../docs/core_catalog/bindings/net.lm2#L2301)
- [`net\Wcurl_easy_getinfo_err_curl_tlssessioninfo`](../../docs/core_catalog/bindings/net.lm2#L2306)
- [`net\Wcurl_easy_getinfo_err_double`](../../docs/core_catalog/bindings/net.lm2#L2311)
- [`net\Wcurl_easy_getinfo_err_long`](../../docs/core_catalog/bindings/net.lm2#L2316)
- [`net\Wcurl_easy_getinfo_err_string`](../../docs/core_catalog/bindings/net.lm2#L2321)

### Настройка типизированных параметров

Форма setopt задаёт тип передаваемого значения или callback.

Эти служебные функции не принимают аргументов. Header libcurl использует их для сообщения о несовместимом типе аргумента setopt; обычные операции выполняются через curl_easy_setopt или curl_multi_setopt.

- [`net\Wcurl_easy_setopt_err_CURLSH`](../../docs/core_catalog/bindings/net.lm2#L2326)
- [`net\Wcurl_easy_setopt_err_FILE`](../../docs/core_catalog/bindings/net.lm2#L2331)
- [`net\Wcurl_easy_setopt_err_cb_data`](../../docs/core_catalog/bindings/net.lm2#L2336)
- [`net\Wcurl_easy_setopt_err_chunk_bgn_cb`](../../docs/core_catalog/bindings/net.lm2#L2341)
- [`net\Wcurl_easy_setopt_err_chunk_end_cb`](../../docs/core_catalog/bindings/net.lm2#L2346)
- [`net\Wcurl_easy_setopt_err_close_socket_cb`](../../docs/core_catalog/bindings/net.lm2#L2351)
- [`net\Wcurl_easy_setopt_err_conv_cb`](../../docs/core_catalog/bindings/net.lm2#L2356)
- [`net\Wcurl_easy_setopt_err_curl`](../../docs/core_catalog/bindings/net.lm2#L2361)
- [`net\Wcurl_easy_setopt_err_curl_httpost`](../../docs/core_catalog/bindings/net.lm2#L2366)
- [`net\Wcurl_easy_setopt_err_curl_mimepost`](../../docs/core_catalog/bindings/net.lm2#L2371)
- [`net\Wcurl_easy_setopt_err_curl_off_t`](../../docs/core_catalog/bindings/net.lm2#L2376)
- [`net\Wcurl_easy_setopt_err_curl_slist`](../../docs/core_catalog/bindings/net.lm2#L2381)
- [`net\Wcurl_easy_setopt_err_curlu`](../../docs/core_catalog/bindings/net.lm2#L2386)
- [`net\Wcurl_easy_setopt_err_debug_cb`](../../docs/core_catalog/bindings/net.lm2#L2391)
- [`net\Wcurl_easy_setopt_err_error_buffer`](../../docs/core_catalog/bindings/net.lm2#L2396)
- [`net\Wcurl_easy_setopt_err_fnmatch_cb`](../../docs/core_catalog/bindings/net.lm2#L2401)
- [`net\Wcurl_easy_setopt_err_hstsread_cb`](../../docs/core_catalog/bindings/net.lm2#L2406)
- [`net\Wcurl_easy_setopt_err_hstswrite_cb`](../../docs/core_catalog/bindings/net.lm2#L2411)
- [`net\Wcurl_easy_setopt_err_interleave_cb`](../../docs/core_catalog/bindings/net.lm2#L2416)
- [`net\Wcurl_easy_setopt_err_ioctl_cb`](../../docs/core_catalog/bindings/net.lm2#L2421)
- [`net\Wcurl_easy_setopt_err_long`](../../docs/core_catalog/bindings/net.lm2#L2426)
- [`net\Wcurl_easy_setopt_err_opensocket_cb`](../../docs/core_catalog/bindings/net.lm2#L2431)
- [`net\Wcurl_easy_setopt_err_postfields`](../../docs/core_catalog/bindings/net.lm2#L2436)
- [`net\Wcurl_easy_setopt_err_prereq_cb`](../../docs/core_catalog/bindings/net.lm2#L2441)
- [`net\Wcurl_easy_setopt_err_progress_cb`](../../docs/core_catalog/bindings/net.lm2#L2446)
- [`net\Wcurl_easy_setopt_err_read_cb`](../../docs/core_catalog/bindings/net.lm2#L2451)
- [`net\Wcurl_easy_setopt_err_resolver_start_callback`](../../docs/core_catalog/bindings/net.lm2#L2456)
- [`net\Wcurl_easy_setopt_err_seek_cb`](../../docs/core_catalog/bindings/net.lm2#L2461)
- [`net\Wcurl_easy_setopt_err_sockopt_cb`](../../docs/core_catalog/bindings/net.lm2#L2466)
- [`net\Wcurl_easy_setopt_err_ssh_hostkey_cb`](../../docs/core_catalog/bindings/net.lm2#L2471)
- [`net\Wcurl_easy_setopt_err_ssh_key_cb`](../../docs/core_catalog/bindings/net.lm2#L2476)
- [`net\Wcurl_easy_setopt_err_ssl_ctx_cb`](../../docs/core_catalog/bindings/net.lm2#L2481)
- [`net\Wcurl_easy_setopt_err_string`](../../docs/core_catalog/bindings/net.lm2#L2486)
- [`net\Wcurl_easy_setopt_err_trailer_cb`](../../docs/core_catalog/bindings/net.lm2#L2491)
- [`net\Wcurl_easy_setopt_err_write_callback`](../../docs/core_catalog/bindings/net.lm2#L2496)
- [`net\Wcurl_easy_setopt_err_xferinfo_cb`](../../docs/core_catalog/bindings/net.lm2#L2501)
- [`net\Wcurl_multi_setopt_err_cb_data`](../../docs/core_catalog/bindings/net.lm2#L2506)
- [`net\Wcurl_multi_setopt_err_charpp`](../../docs/core_catalog/bindings/net.lm2#L2511)
- [`net\Wcurl_multi_setopt_err_curl_off_t`](../../docs/core_catalog/bindings/net.lm2#L2516)
- [`net\Wcurl_multi_setopt_err_long`](../../docs/core_catalog/bindings/net.lm2#L2521)
- [`net\Wcurl_multi_setopt_err_notifycb`](../../docs/core_catalog/bindings/net.lm2#L2526)
- [`net\Wcurl_multi_setopt_err_pushcb`](../../docs/core_catalog/bindings/net.lm2#L2531)
- [`net\Wcurl_multi_setopt_err_socketcb`](../../docs/core_catalog/bindings/net.lm2#L2536)
- [`net\Wcurl_multi_setopt_err_timercb`](../../docs/core_catalog/bindings/net.lm2#L2541)

### Символы, строки и преобразования

Вспомогательные функции сравнивают и преобразуют текстовые значения.

| Аргументы | Назначение и применение |
| --- | --- |
| `p`, `uri`, `hostinfo`, `uptr`, `scheme_str`, `flags` | APR parse читает uri/hostinfo и записывает части URI в uptr, используя pool p; unparse читает uptr, flags выбирает включаемые части. Scheme_str задаёт схему для запроса стандартного порта. У getdate p — строка даты. |
| `format`, `varargs`, `args`, `fd`, `buffer`, `maxlength` | Format и аргументы задают форматируемый текст. Fd — поток вывода; buffer — выходная память. Maxlength ограничивает запись в байтах, включая завершающий NUL. |
| `s1`, `s2`, `n`, `variable`, `unused` | S1/s2 — сравниваемые строки; n ограничивает длину сравнения. Variable — имя переменной окружения. Unused у getdate зарезервирован и передаётся как NULL. |
| `arg1`, `arg2`, `arg3`, `arg4` | У fread/fwrite arg1 — буфер (выход/вход), arg2 — размер элемента в байтах, arg3 — число элементов, arg4 — поток. У strcasecmp/strncasecmp arg1/arg2 — строки, arg3 — предел сравнения. |

- [`net\uri_parse`](../../docs/core_catalog/bindings/net.lm2#L988) — Разобрать URI и заполнить все переданные поля `apr_uri_t`.
- [`net\uri_parse_hostinfo`](../../docs/core_catalog/bindings/net.lm2#L976) — Разобрать адрес для `CONNECT`, содержащий только часть `hostinfo`.
- [`net\uri_port_of_scheme`](../../docs/core_catalog/bindings/net.lm2#L998)
- [`net\uri_unparse`](../../docs/core_catalog/bindings/net.lm2#L963) — Преобразовать структуру `apr_uri_t` в строку URI.
- [`net\curl_getdate`](../../docs/core_catalog/bindings/net.lm2#L2865)
- [`net\curl_getenv`](../../docs/core_catalog/bindings/net.lm2#L2976)
- [`net\curl_maprintf`](../../docs/core_catalog/bindings/net.lm2#L1708)
- [`net\curl_mfprintf`](../../docs/core_catalog/bindings/net.lm2#L1934)
- [`net\curl_mprintf`](../../docs/core_catalog/bindings/net.lm2#L1713)
- [`net\curl_msnprintf`](../../docs/core_catalog/bindings/net.lm2#L2199)
- [`net\curl_msprintf`](../../docs/core_catalog/bindings/net.lm2#L1922)
- [`net\curl_mvaprintf`](../../docs/core_catalog/bindings/net.lm2#L2168)
- [`net\curl_mvfprintf`](../../docs/core_catalog/bindings/net.lm2#L2023)
- [`net\curl_mvprintf`](../../docs/core_catalog/bindings/net.lm2#L2173)
- [`net\curl_mvsnprintf`](../../docs/core_catalog/bindings/net.lm2#L2213)
- [`net\curl_mvsprintf`](../../docs/core_catalog/bindings/net.lm2#L2011)
- [`net\curl_strequal`](../../docs/core_catalog/bindings/net.lm2#L2946)
- [`net\curl_strnequal`](../../docs/core_catalog/bindings/net.lm2#L2076)
- [`net\fread`](../../docs/core_catalog/bindings/net.lm2#L2227)
- [`net\fwrite`](../../docs/core_catalog/bindings/net.lm2#L2232)
- [`net\strcasecmp`](../../docs/core_catalog/bindings/net.lm2#L2624)
- [`net\strncasecmp`](../../docs/core_catalog/bindings/net.lm2#L2052)

<a id="example-capi_24a6fc47304e058f"></a>
#### Пример: `net\curl_strequal`

Сравнение двух ASCII-имён протоколов без учёта регистра.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: net\curl\prepared\curl_strequal(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `s1` | `"HTTP"` — ASCII-строка с завершающим нулём. |
| `s2` | `"http"` — Те же буквы в другом регистре. |

Условия примера:

- Используйте закреплённый символ совместимости `curl_strequal`. Передача по сети не выполняется.

В проверке примера ожидается: `1`.

[Пример на LMX](../../docs/core_catalog/bindings/base_curl.help.lmx#L55) · [Тест на LMX](../../docs/core_catalog/bindings/base_curl.help.lmx#L71)


### Одна передача: easy

Создайте easy-объект, задайте параметры, выполните передачу и запросите её результат.

| Аргументы | Назначение и применение |
| --- | --- |
| `curl`, `option`, `info`, `varargs` | Curl — easy handle. Option определяет тип входного аргумента setopt; info — тип выходного указателя getinfo. |
| `id`, `name`, `prev`, `action`, `error` | Id/name выбирает описание option; next продолжает обход после prev. Action — маска pause/resume. Error — код для текстового описания. |
| `buffer`, `buflen`, `n` | Send читает buffer, recv заполняет его; buflen — число доступных байтов. N получает фактическое число переданных байтов. |
| `export_fn`, `userptr`, `session_key`, `shmac`, `shmac_len`, `sdata`, `sdata_len` | Export_fn получает сохранённые TLS sessions вместе с userptr. Import принимает ранее экспортированные session_key, shmac и sdata; две длины измеряются в байтах. |

- [`net\curl_easy_cleanup`](../../docs/core_catalog/bindings/net.lm2#L2644)
- [`net\curl_easy_duphandle`](../../docs/core_catalog/bindings/net.lm2#L2649)
- [`net\curl_easy_getinfo`](../../docs/core_catalog/bindings/net.lm2#L1787)
- [`net\curl_easy_init`](../../docs/core_catalog/bindings/net.lm2#L2546)
- [`net\curl_easy_option_by_id`](../../docs/core_catalog/bindings/net.lm2#L2602)
- [`net\curl_easy_option_by_name`](../../docs/core_catalog/bindings/net.lm2#L2844)
- [`net\curl_easy_option_next`](../../docs/core_catalog/bindings/net.lm2#L2935)
- [`net\curl_easy_pause`](../../docs/core_catalog/bindings/net.lm2#L1725)
- [`net\curl_easy_recv`](../../docs/core_catalog/bindings/net.lm2#L2121)
- [`net\curl_easy_reset`](../../docs/core_catalog/bindings/net.lm2#L2659)
- [`net\curl_easy_send`](../../docs/core_catalog/bindings/net.lm2#L2126)
- [`net\curl_easy_setopt`](../../docs/core_catalog/bindings/net.lm2#L1799)
- [`net\curl_easy_ssls_export`](../../docs/core_catalog/bindings/net.lm2#L1754)
- [`net\curl_easy_ssls_import`](../../docs/core_catalog/bindings/net.lm2#L2039)
- [`net\curl_easy_strerror`](../../docs/core_catalog/bindings/net.lm2#L2577)
- [`net\curl_easy_upkeep`](../../docs/core_catalog/bindings/net.lm2#L2664)

### URL и заголовки

Разбор и кодирование URL отделены от формирования и чтения заголовков запроса.

| Аргументы | Назначение и применение |
| --- | --- |
| `curl`, `string`, `length`, `inlength`, `outlength` | Escape/unescape читает string заданной байтовой длины; нулевая входная длина означает строку до NUL. Outlength получает длину декодированных байтов. Возвращённая строка освобождается curl_free. |
| `name`, `nameindex`, `origin`, `request`, `hout`, `prev`, `h`, `num` | Header выбирает name и его вхождение nameindex, источник origin и номер request, возвращая запись через hout. Nextheader продолжает после prev. Pushheader ищет в h по name либо индексу num. |
| `list`, `data`, `u`, `in`, `what`, `part`, `flags`, `error` | Slist_append добавляет строку data к list. U/in — URL object; what выбирает часть URL. Set читает part, get возвращает выделенную строку через part; flags задаёт режим. Error выбирает текст ошибки. |
| `p`, `q`, `header_size_increment`, `header_size`, `size` | P/q — pbuf. Add_header резервирует header_size_increment байтов перед payload; remove/free_header убирает указанное число байтов. У pbuf_header положительный header_size добавляет место, отрицательный убирает. |

- [`net\curl_easy_escape`](../../docs/core_catalog/bindings/net.lm2#L1959)
- [`net\curl_easy_header`](../../docs/core_catalog/bindings/net.lm2#L2142)
- [`net\curl_easy_nextheader`](../../docs/core_catalog/bindings/net.lm2#L2263)
- [`net\curl_easy_unescape`](../../docs/core_catalog/bindings/net.lm2#L1985)
- [`net\curl_escape`](../../docs/core_catalog/bindings/net.lm2#L1736)
- [`net\curl_pushheader_byname`](../../docs/core_catalog/bindings/net.lm2#L2700)
- [`net\curl_pushheader_bynum`](../../docs/core_catalog/bindings/net.lm2#L2185)
- [`net\curl_slist_append`](../../docs/core_catalog/bindings/net.lm2#L2731)
- [`net\curl_slist_free_all`](../../docs/core_catalog/bindings/net.lm2#L2720)
- [`net\curl_unescape`](../../docs/core_catalog/bindings/net.lm2#L1741)
- [`net\curl_url`](../../docs/core_catalog/bindings/net.lm2#L2561) — Создать новый дескриптор `CURLU` через `curl_url()` и вернуть указатель на него.
- [`net\curl_url_cleanup`](../../docs/core_catalog/bindings/net.lm2#L2966) — Освободить дескриптор `CURLU` и ресурсы разбора URL через `curl_url_cleanup()`.
- [`net\curl_url_dup`](../../docs/core_catalog/bindings/net.lm2#L2710) — Скопировать дескриптор `CURLU` через `curl_url_dup()` и вернуть новую копию.
- [`net\curl_url_get`](../../docs/core_catalog/bindings/net.lm2#L1867) — Извлечь указанную часть URL из дескриптора `CURLU` через `curl_url_get()`.
- [`net\curl_url_set`](../../docs/core_catalog/bindings/net.lm2#L1872) — Задать указанную часть URL в дескрипторе `CURLU` через `curl_url_set()`.
- [`net\curl_url_strerror`](../../docs/core_catalog/bindings/net.lm2#L2592) — Получить понятное человеку сообщение об ошибке по `CURLUcode` через `curl_url_strerror()`.
- [`net\pbuf_add_header`](../../docs/core_catalog/bindings/net.lm2#L21783)
- [`net\pbuf_add_header_force`](../../docs/core_catalog/bindings/net.lm2#L21788)
- [`net\pbuf_free_header`](../../docs/core_catalog/bindings/net.lm2#L21918)
- [`net\pbuf_header`](../../docs/core_catalog/bindings/net.lm2#L20470)
- [`net\pbuf_header_force`](../../docs/core_catalog/bindings/net.lm2#L20475)
- [`net\pbuf_remove_header`](../../docs/core_catalog/bindings/net.lm2#L21772)

### Тело запроса и multipart

Части multipart задают данные, имя поля и связанные заголовки тела запроса.

| Аргументы | Назначение и применение |
| --- | --- |
| `curl`, `easy`, `mime`, `part`, `subparts`, `form`, `httppost`, `last_post` | Easy/curl выбирает передачу; mime/form хранит multipart-тело, part — его часть. Formadd обновляет начало httppost и конец last_post; subparts вкладывает другое MIME-тело. |
| `data`, `datasize`, `filename`, `name`, `mimetype`, `encoding` | Data — содержимое части, datasize — его длина в байтах. Filedata читает файл filename; mime_filename задаёт имя файла для получателя. Name/mimetype/encoding задают имя поля, MIME type и кодирование. |
| `readfunc`, `seekfunc`, `freefunc`, `append`, `arg`, `varargs` | Data_cb получает callbacks чтения, перемещения и освобождения с общим arg. Formget передаёт сериализованные части callback append с arg. Varargs у formadd задаёт свойства добавляемой части. |
| `headers`, `take_ownership` | Headers — список заголовков части; take_ownership определяет, освобождает ли его MIME object. |

- [`net\curl_easy_perform`](../../docs/core_catalog/bindings/net.lm2#L2654)
- [`net\curl_formadd`](../../docs/core_catalog/bindings/net.lm2#L1946)
- [`net\curl_formfree`](../../docs/core_catalog/bindings/net.lm2#L2689)
- [`net\curl_formget`](../../docs/core_catalog/bindings/net.lm2#L1998)
- [`net\curl_mime_addpart`](../../docs/core_catalog/bindings/net.lm2#L2829)
- [`net\curl_mime_data`](../../docs/core_catalog/bindings/net.lm2#L2064)
- [`net\curl_mime_data_cb`](../../docs/core_catalog/bindings/net.lm2#L1853)
- [`net\curl_mime_encoder`](../../docs/core_catalog/bindings/net.lm2#L2876)
- [`net\curl_mime_filedata`](../../docs/core_catalog/bindings/net.lm2#L2887)
- [`net\curl_mime_filename`](../../docs/core_catalog/bindings/net.lm2#L2892)
- [`net\curl_mime_free`](../../docs/core_catalog/bindings/net.lm2#L2834)
- [`net\curl_mime_headers`](../../docs/core_catalog/bindings/net.lm2#L1971)
- [`net\curl_mime_init`](../../docs/core_catalog/bindings/net.lm2#L2679)
- [`net\curl_mime_name`](../../docs/core_catalog/bindings/net.lm2#L2914)
- [`net\curl_mime_subparts`](../../docs/core_catalog/bindings/net.lm2#L2925)
- [`net\curl_mime_type`](../../docs/core_catalog/bindings/net.lm2#L2903)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`p` — адрес памяти, которую вернула выделяющая память функция libcurl; curl_free освобождает этот участок.

- [`net\curl_free`](../../docs/core_catalog/bindings/net.lm2#L2854)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

| Аргументы | Назначение и применение |
| --- | --- |
| `flags`, `m`, `f`, `r`, `s`, `c` | Flags выбирает глобальные подсистемы. Init_mem получает callbacks malloc/free/realloc/strdup/calloc в m/f/r/s/c. |
| `id`, `name`, `avail` | Sslset выбирает TLS backend по id или name; avail возвращает список доступных backends. |
| `config`, `stamp` | Config задаёт категории трассировки. Stamp указывает версию структуры сведений, запрашиваемой через version_info. |

- [`net\curl_global_cleanup`](../../docs/core_catalog/bindings/net.lm2#L2984)
- [`net\curl_global_init`](../../docs/core_catalog/bindings/net.lm2#L1667)
- [`net\curl_global_init_mem`](../../docs/core_catalog/bindings/net.lm2#L1683)
- [`net\curl_global_sslset`](../../docs/core_catalog/bindings/net.lm2#L1696)
- [`net\curl_global_trace`](../../docs/core_catalog/bindings/net.lm2#L2634)
- [`net\curl_version`](../../docs/core_catalog/bindings/net.lm2#L2566)
- [`net\curl_version_info`](../../docs/core_catalog/bindings/net.lm2#L2612)

### Несколько передач: multi

Multi объединяет передачи и сообщает, когда им требуется сокет, таймер или обработка завершения.

| Аргументы | Назначение и применение |
| --- | --- |
| `m`, `curl`, `option`, `varargs`, `info`, `pvalue`, `notification`, `error` | M управляет набором easy handles curl. Option выбирает вход setopt; info выбирает показатель, записываемый в pvalue. Notification выбирает уведомления; error — код ошибки. |
| `sockfd`, `sockp`, `s`, `ev_bitmask` | Assign связывает sockp с сокетом sockfd. Socket_action получает сокет s и маску готовности ev_bitmask. |
| `read_fd_set`, `write_fd_set`, `exc_fd_set`, `max_fd`, `running_handles`, `msgs_in_queue` | Fdset заполняет наборы ожидания и max_fd. Running_handles получает число незавершённых передач; msgs_in_queue — число оставшихся сообщений после info_read. |
| `extra_fds`, `extra_nfds`, `timeout_ms`, `ret` | Poll/wait учитывает extra_nfds дополнительных дескрипторов extra_fds, ждёт до timeout_ms миллисекунд и возвращает число готовых через ret. Multi_timeout записывает рекомендованное ожидание в timeout_ms. |
| `ufds`, `size`, `fd_count` | Waitfds заполняет массив ufds ёмкостью size элементов; fd_count сообщает число требуемых дескрипторов. |

- [`net\curl_multi_add_handle`](../../docs/core_catalog/bindings/net.lm2#L2762)
- [`net\curl_multi_assign`](../../docs/core_catalog/bindings/net.lm2#L1909)
- [`net\curl_multi_cleanup`](../../docs/core_catalog/bindings/net.lm2#L2741)
- [`net\curl_multi_fdset`](../../docs/core_catalog/bindings/net.lm2#L2792)
- [`net\curl_multi_get_handles`](../../docs/core_catalog/bindings/net.lm2#L2746)
- [`net\curl_multi_get_offt`](../../docs/core_catalog/bindings/net.lm2#L1885)
- [`net\curl_multi_info_read`](../../docs/core_catalog/bindings/net.lm2#L2778)
- [`net\curl_multi_init`](../../docs/core_catalog/bindings/net.lm2#L2551)
- [`net\curl_multi_notify_disable`](../../docs/core_catalog/bindings/net.lm2#L2244)
- [`net\curl_multi_notify_enable`](../../docs/core_catalog/bindings/net.lm2#L2249)
- [`net\curl_multi_perform`](../../docs/core_catalog/bindings/net.lm2#L2803)
- [`net\curl_multi_poll`](../../docs/core_catalog/bindings/net.lm2#L1769)
- [`net\curl_multi_remove_handle`](../../docs/core_catalog/bindings/net.lm2#L2767)
- [`net\curl_multi_setopt`](../../docs/core_catalog/bindings/net.lm2#L1811)
- [`net\curl_multi_socket`](../../docs/core_catalog/bindings/net.lm2#L1897)
- [`net\curl_multi_socket_action`](../../docs/core_catalog/bindings/net.lm2#L1837)
- [`net\curl_multi_socket_all`](../../docs/core_catalog/bindings/net.lm2#L2808)
- [`net\curl_multi_strerror`](../../docs/core_catalog/bindings/net.lm2#L2582)
- [`net\curl_multi_timeout`](../../docs/core_catalog/bindings/net.lm2#L2819)
- [`net\curl_multi_wait`](../../docs/core_catalog/bindings/net.lm2#L1774)
- [`net\curl_multi_waitfds`](../../docs/core_catalog/bindings/net.lm2#L2156)
- [`net\curl_multi_wakeup`](../../docs/core_catalog/bindings/net.lm2#L2751)

### Общие данные передач

Объект share объединяет выбранные данные между передачами и задаёт обработчики их блокировки.

`sh`, `option`, `varargs`, `error` — Sh хранит общие данные передач. Option выбирает вид общих данных либо callback синхронизации и определяет дополнительный аргумент. Error задаёт код для текстового описания.

- [`net\curl_share_cleanup`](../../docs/core_catalog/bindings/net.lm2#L2956)
- [`net\curl_share_init`](../../docs/core_catalog/bindings/net.lm2#L2556)
- [`net\curl_share_setopt`](../../docs/core_catalog/bindings/net.lm2#L1823)
- [`net\curl_share_strerror`](../../docs/core_catalog/bindings/net.lm2#L2587)

### Передача и приём данных

Операции передают очередной блок или сообщают о полученных данных; результат учитывают вместе с длиной передачи.

| Аргументы | Назначение и применение |
| --- | --- |
| `curl`, `buffer`, `buffer_arg`, `buflen`, `recv`, `sent`, `metap` | Curl — соединение WebSocket. Recv заполняет buffer и возвращает число байтов через recv, метаданные frame — через metap. Send читает buflen байтов buffer_arg и возвращает sent. |
| `flags`, `fragsize`, `frame_len` | Flags задаёт тип frame и режим отправки. При CURLWS_OFFSET fragsize объявляет полный размер frame, передаваемого частями; frame_len задаёт размер payload для start_frame. Размеры измеряются в байтах. |

- [`net\curl_ws_meta`](../../docs/core_catalog/bindings/net.lm2#L2669)
- [`net\curl_ws_recv`](../../docs/core_catalog/bindings/net.lm2#L2091)
- [`net\curl_ws_send`](../../docs/core_catalog/bindings/net.lm2#L2107)
- [`net\curl_ws_start_frame`](../../docs/core_catalog/bindings/net.lm2#L2276)

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
