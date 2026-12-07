# systems:libssh2 — справка по методам

Закреплённая версия исходников: `libssh2-1.11.1`. Лицензия: BSD-3-Clause.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_f4a34fad7704030c"></a>
## `libssh2_agent_connect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `agent` | `LIBSSH2_AGENT *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_agent_connect ( LIBSSH2_AGENT * agent )
```

libssh2_agent_connect()

Подключитесь к ssh-агенту.

Возвращает 0 в случае успеха или отрицательное значение в случае ошибки.

libssh2_agent_connect

Подключитесь к ssh-агенту.

Возвращает 0 в случае успеха или отрицательное значение в случае ошибки.

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\agent_connect(agent := input_agent)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [agent.c:808](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/agent.c#L808) · [libssh2.h:1355](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1355) · [libssh2.h:1363](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1363)


<a id="method-capi_1ecb223bb7401e6e"></a>
## `libssh2_agent_disconnect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `agent` | `LIBSSH2_AGENT *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_agent_disconnect ( LIBSSH2_AGENT * agent )
```

libssh2_agent_disconnect()

Закройте соединение с ssh-агентом.

Возвращает 0 в случае успеха или отрицательное значение в случае ошибки.

libssh2_agent_disconnect

Закройте соединение с ssh-агентом.

Возвращает 0 в случае успеха или отрицательное значение в случае ошибки.

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\agent_disconnect(agent := input_agent)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [agent.c:962](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/agent.c#L962) · [libssh2.h:1421](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1421) · [libssh2.h:1429](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1429)


<a id="method-capi_a612651f2d8bd1a7"></a>
## `libssh2_agent_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `agent` | `LIBSSH2_AGENT *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API void libssh2_agent_free ( LIBSSH2_AGENT * agent )
```

libssh2_agent_free()

Освободите handle ssh-агента.  Эта function также освобождает внутреннюю коллекцию public key.

libssh2_agent_free

Освободите handle ssh-агента.  Эта function также освобождает внутреннюю коллекцию public key.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\ssh\libssh2\agent_free(agent := input_agent)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [agent.c:977](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/agent.c#L977) · [libssh2.h:1431](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1431) · [libssh2.h:1438](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1438)


<a id="method-capi_c8fb2fa8cd8e04e5"></a>
## `libssh2_agent_get_identity`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `agent` | `LIBSSH2_AGENT *` | Параметр исходного C-объявления. |
| `store` | `struct libssh2_agent_publickey * *` | Параметр исходного C-объявления. |
| `prev` | `struct libssh2_agent_publickey *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_agent_get_identity ( LIBSSH2_AGENT * agent , struct libssh2_agent_publickey * * store , struct libssh2_agent_publickey * prev )
```

libssh2_agent_get_identity()

Просмотрите внутренний список public key. Передайте NULL 'prev', чтобы получить первый. Или передайте pointer на ранее возвращенный, чтобы получить следующий.

libssh2_agent_get_identity

Просмотрите внутренний список public key. Передайте NULL 'prev', чтобы получить первый. Или передайте pointer на ранее возвращенный, чтобы получить следующий.

**Результат:** 0, если точный public key был сохранен в 'store'
1 , если конец public key [отрицательный] при ошибках

**Форма вызова:**

```lm2
net\ssh\libssh2\agent_get_identity(agent := input_agent; store := input_store; prev := input_prev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [agent.c:844](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/agent.c#L844) · [libssh2.h:1375](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1375) · [libssh2.h:1388](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1388)


<a id="method-capi_6278d81e00628fa5"></a>
## `libssh2_agent_get_identity_path`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `agent` | `LIBSSH2_AGENT *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API const char * libssh2_agent_get_identity_path ( LIBSSH2_AGENT * agent )
```

libssh2_agent_get_identity_path()

Возвращает путь к socket пользовательского идентификатора агента, если он установлен.

libssh2_agent_get_identity_path

Возвращает путь к пользовательскому socket агента, если он установлен

**Native result:** `const char *`.

**Форма вызова:**

```lm2
net\ssh\libssh2\agent_get_identity_path(agent := input_agent)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [agent.c:1023](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/agent.c#L1023) · [libssh2.h:1450](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1450) · [libssh2.h:1457](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1457)


<a id="method-capi_227f387c01fc0796"></a>
## `libssh2_agent_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API LIBSSH2_AGENT * libssh2_agent_init ( LIBSSH2_SESSION * session )
```

libssh2_agent_init()

Инициализируйте handle ssh-агента. Возвращает pointer на handle.

libssh2_agent_init

Инициализируйте handle ssh-агента. Возвращает pointer на handle.

**Native result:** `LIBSSH2_AGENT *`.

**Форма вызова:**

```lm2
net\ssh\libssh2\agent_init(session := input_session)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [agent.c:777](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/agent.c#L777) · [libssh2.h:1346](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1346) · [libssh2.h:1353](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1353)


<a id="method-capi_3b175b5881bd333f"></a>
## `libssh2_agent_list_identities`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `agent` | `LIBSSH2_AGENT *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_agent_list_identities ( LIBSSH2_AGENT * agent )
```

libssh2_agent_list_identities()

Запросите ssh-агент для получения списка идентификаторов.

Возвращает 0 в случае успеха или отрицательное значение в случае ошибки.

libssh2_agent_list_identities

Запросите ssh-агента для получения списка идентификаторов.

Возвращает 0 в случае успеха или отрицательное значение в случае ошибки.

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\agent_list_identities(agent := input_agent)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [agent.c:828](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/agent.c#L828) · [libssh2.h:1365](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1365) · [libssh2.h:1373](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1373)


<a id="method-capi_ac1ee00684dbfb77"></a>
## `libssh2_agent_set_identity_path`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `agent` | `LIBSSH2_AGENT *` | Параметр исходного C-объявления. |
| `path` | `const char *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API void libssh2_agent_set_identity_path ( LIBSSH2_AGENT * agent , const char * path )
```

libssh2_agent_set_identity_path()

Позволяет использовать собственный путь к socket идентификатора агента за пределами среды SSH_AUTH_SOCK.

libssh2_agent_set_identity_path

Позволяет использовать собственный путь к socket агента за пределами среды SSH_AUTH_SOCK.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\ssh\libssh2\agent_set_identity_path(agent := input_agent; path := input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [agent.c:998](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/agent.c#L998) · [libssh2.h:1440](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1440) · [libssh2.h:1447](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1447)


<a id="method-capi_c14b67e02db40f2d"></a>
## `libssh2_agent_sign`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `agent` | `LIBSSH2_AGENT *` | Параметр исходного C-объявления. |
| `identity` | `struct libssh2_agent_publickey *` | Параметр исходного C-объявления. |
| `sig` | `unsigned char * *` | Параметр исходного C-объявления. |
| `s_len` | `size_t *` | Параметр исходного C-объявления. |
| `data` | `const unsigned char *` | Параметр исходного C-объявления. |
| `d_len` | `size_t` | Параметр исходного C-объявления. |
| `method` | `const char *` | Параметр исходного C-объявления. |
| `method_len` | `unsigned int` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_agent_sign ( LIBSSH2_AGENT * agent , struct libssh2_agent_publickey * identity , unsigned char * * sig , size_t * s_len , const unsigned char * data , size_t d_len , const char * method , unsigned int method_len )
```

libssh2_agent_sign()

Подпишите payload с помощью установленного в системе ssh-агента.

Возвращает 0 в случае успеха или отрицательное значение в случае ошибки.

libssh2_agent_sign

Подпишите payload с помощью установленного в системе ssh-агента.

Возвращает 0 в случае успеха или отрицательное значение в случае ошибки.

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\agent_sign(agent := input_agent; identity := input_identity; sig := input_sig; s_len := input_s_len; data := input_data; d_len := input_d_len; method := input_method; method_len := input_method_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [agent.c:911](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/agent.c#L911) · [libssh2.h:1404](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1404) · [libssh2.h:1412](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1412)


<a id="method-capi_cef5e4bd797a009c"></a>
## `libssh2_agent_userauth`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `agent` | `LIBSSH2_AGENT *` | Параметр исходного C-объявления. |
| `username` | `const char *` | Параметр исходного C-объявления. |
| `identity` | `struct libssh2_agent_publickey *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_agent_userauth ( LIBSSH2_AGENT * agent , const char * username , struct libssh2_agent_publickey * identity )
```

libssh2_agent_userauth()

Выполните аутентификацию пользователя с открытым ключом с помощью ssh-агента.

Возвращает 0 в случае успеха или отрицательное значение в случае ошибки.

libssh2_agent_userauth

Выполните аутентификацию пользователя с открытым ключом с помощью ssh-агента.

Возвращает 0 в случае успеха или отрицательное значение в случае ошибки.

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\agent_userauth(agent := input_agent; username := input_username; identity := input_identity)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [agent.c:881](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/agent.c#L881) · [libssh2.h:1392](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1392) · [libssh2.h:1400](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1400)


<a id="method-capi_cdf0133956abeb3e"></a>
## `libssh2_banner_set`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |
| `banner` | `const char *` | Параметр исходного C-объявления. |

```c
LIBSSH2_DEPRECATED ( 1.4 . 0 , "Use libssh2_session_banner_set()" ) LIBSSH2_API int libssh2_banner_set ( LIBSSH2_SESSION * session , const char * banner )
```

libssh2_banner_set Установить локальный баннер. устаревший VERSION

**Native result:** `( 1.4 . 0 , "Use libssh2_session_banner_set()" ) int`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

Источник: [session.c:422](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L422) · [libssh2.h:666](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L666)


<a id="method-capi_cf3ddf31bace3461"></a>
## `libssh2_base64_decode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |
| `dest` | `char * *` | Параметр исходного C-объявления. |
| `dest_len` | `unsigned int *` | Параметр исходного C-объявления. |
| `src` | `const char *` | Параметр исходного C-объявления. |
| `src_len` | `unsigned int` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_base64_decode ( LIBSSH2_SESSION * session , char * * dest , unsigned int * dest_len , const char * src , unsigned int src_len )
```

устарел

libssh2_base64_decode

Унаследованная общественная function. устарел.

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\base64_decode(session := input_session; dest := input_dest; dest_len := input_dest_len; src := input_src; src_len := input_src_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [misc.c:356](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/misc.c#L356) · [libssh2.h:1070](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1070) · [libssh2.h:1071](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1071)


<a id="method-capi_29cb60341dd84180"></a>
## `libssh2_channel_close`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_channel_close ( LIBSSH2_CHANNEL * channel )
```

libssh2_channel_close

Закрыть канал

**Native result:** `int`.

**Фрагмент исходного примера:**

```c
    }
    else
        break;
}
exitcode = 127;
while((rc = libssh2_channel_close(channel)) == LIBSSH2_ERROR_EAGAIN)
    waitsocket(sock, session);

if(rc == 0) {
    exitcode = libssh2_channel_get_exit_status(channel);
    libssh2_channel_get_exit_signal(channel, &exitsignal,
                                    NULL, NULL, NULL, NULL, NULL);
}
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Собственный SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды и пути задаются исходником и argv.

**Форма вызова:**

```lm2
net\ssh\libssh2\channel_close(channel := input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [channel.c:2729](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L2729) · [libssh2.h:1045](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1045) · [ssh2_exec.c:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/ssh2_exec.c#L276)


<a id="method-capi_5b4de338abe80f04"></a>
## `libssh2_channel_direct_streamlocal_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |
| `socket_path` | `const char *` | Параметр исходного C-объявления. |
| `shost` | `const char *` | Параметр исходного C-объявления. |
| `sport` | `int` | Параметр исходного C-объявления. |

```c
LIBSSH2_API LIBSSH2_CHANNEL * libssh2_channel_direct_streamlocal_ex ( LIBSSH2_SESSION * session , const char * socket_path , const char * shost , int sport )
```

libssh2_channel_direct_streamlocal_ex

Туннель TCP/IP подключитесь через сеанс SSH к прямому socket UNIX.

**Native result:** `LIBSSH2_CHANNEL *`.

**Форма вызова:**

```lm2
net\ssh\libssh2\channel_direct_streamlocal_ex(session := input_session; socket_path := input_socket_path; shost := input_shost; sport := input_sport)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [channel.c:515](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L515) · [libssh2.h:856](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L856)


<a id="method-capi_0d07ae9c9df07499"></a>
## `libssh2_channel_direct_tcpip_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |
| `host` | `const char *` | Параметр исходного C-объявления. |
| `port` | `int` | Параметр исходного C-объявления. |
| `shost` | `const char *` | Параметр исходного C-объявления. |
| `sport` | `int` | Параметр исходного C-объявления. |

```c
LIBSSH2_API LIBSSH2_CHANNEL * libssh2_channel_direct_tcpip_ex ( LIBSSH2_SESSION * session , const char * host , int port , const char * shost , int sport )
```

libssh2_channel_direct_tcpip_ex

Туннель TCP/IP подключитесь через сеанс SSH к прямому хосту/порту.

**Native result:** `LIBSSH2_CHANNEL *`.

**Форма вызова:**

```lm2
net\ssh\libssh2\channel_direct_tcpip_ex(session := input_session; host := input_host; port := input_port; shost := input_shost; sport := input_sport)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [channel.c:437](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L437) · [libssh2.h:850](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L850)


<a id="method-capi_4bbed693c5d12453"></a>
## `libssh2_channel_eof`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_channel_eof ( LIBSSH2_CHANNEL * channel )
```

libssh2_channel_eof

Чтение статуса eof канала

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\channel_eof(channel := input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [channel.c:2538](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L2538) · [libssh2.h:1043](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1043)


<a id="method-capi_c7a3771913413b26"></a>
## `libssh2_channel_flush_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Параметр исходного C-объявления. |
| `streamid` | `int` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_channel_flush_ex ( LIBSSH2_CHANNEL * channel , int streamid )
```

libssh2_channel_flush_ex

Сбросить данные из одного (или всех) stream. Возвращает количество сброшенных byte или отрицательное значение в случае сбоя.

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\channel_flush_ex(channel := input_channel; streamid := input_streamid)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [channel.c:1761](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L1761) · [libssh2.h:1028](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1028)


<a id="method-capi_a7569e0363015ed4"></a>
## `libssh2_channel_forward_accept`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `listener` | `LIBSSH2_LISTENER *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API LIBSSH2_CHANNEL * libssh2_channel_forward_accept ( LIBSSH2_LISTENER * listener )
```

libssh2_channel_forward_accept

Принять соединение

**Native result:** `LIBSSH2_CHANNEL *`.

**Форма вызова:**

```lm2
net\ssh\libssh2\channel_forward_accept(listener := input_listener)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [channel.c:859](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L859) · [libssh2.h:870](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L870)


<a id="method-capi_84ab3728bf1adf4e"></a>
## `libssh2_channel_forward_cancel`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `listener` | `LIBSSH2_LISTENER *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_channel_forward_cancel ( LIBSSH2_LISTENER * listener )
```

libssh2_channel_forward_cancel

Прекратить прослушивание удаленного порта и освободить прослушиватель. Отбросить все ожидающие (un-accept()) соединения.

Возвращает 0 в случае успеха, LIBSSH2_ERROR_EAGAIN в случае блокировки, -1 в случае ошибки.

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\channel_forward_cancel(listener := input_listener)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [channel.c:800](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L800) · [libssh2.h:867](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L867)


<a id="method-capi_646dc8de5f49b8cb"></a>
## `libssh2_channel_forward_listen_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |
| `host` | `const char *` | Параметр исходного C-объявления. |
| `port` | `int` | Параметр исходного C-объявления. |
| `bound_port` | `int *` | Параметр исходного C-объявления. |
| `queue_maxsize` | `int` | Параметр исходного C-объявления. |

```c
LIBSSH2_API LIBSSH2_LISTENER * libssh2_channel_forward_listen_ex ( LIBSSH2_SESSION * session , const char * host , int port , int * bound_port , int queue_maxsize )
```

libssh2_channel_forward_listen_ex

Привяжите порт на удаленном хосте и прослушивайте соединения

**Native result:** `LIBSSH2_LISTENER *`.

**Форма вызова:**

```lm2
net\ssh\libssh2\channel_forward_listen_ex(session := input_session; host := input_host; port := input_port; bound_port := input_bound_port; queue_maxsize := input_queue_maxsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [channel.c:690](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L690) · [libssh2.h:861](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L861)


<a id="method-capi_f1699f30b1988a24"></a>
## `libssh2_channel_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_channel_free ( LIBSSH2_CHANNEL * channel )
```

libssh2_channel_free

Убедитесь, что канал закрыт, затем удалите канал из сеанса и освободите его ресурсы.

Возвращает 0 в случае успеха, отрицательный результат в случае неудачи.

**Native result:** `int`.

**Фрагмент исходного примера:**

```c
        fprintf(stderr, "\nGot signal: %s\n", exitsignal);
    else
        fprintf(stderr, "\nEXIT: %d bytecount: %ld\n",
                exitcode, (long)bytecount);

    libssh2_channel_free(channel);
    channel = NULL;

shutdown:

    if(session) {
        libssh2_session_disconnect(session, "Normal Shutdown");
        libssh2_session_free(session);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Собственный SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды и пути задаются исходником и argv.

**Форма вызова:**

```lm2
net\ssh\libssh2\channel_free(channel := input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [channel.c:2893](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L2893) · [libssh2.h:1047](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1047) · [ssh2_exec.c:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/ssh2_exec.c#L291)


<a id="method-capi_c869d83719fe01ea"></a>
## `libssh2_channel_get_exit_signal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Параметр исходного C-объявления. |
| `exitsignal` | `char * *` | Параметр исходного C-объявления. |
| `exitsignal_len` | `size_t *` | Параметр исходного C-объявления. |
| `errmsg` | `char * *` | Параметр исходного C-объявления. |
| `errmsg_len` | `size_t *` | Параметр исходного C-объявления. |
| `langtag` | `char * *` | Параметр исходного C-объявления. |
| `langtag_len` | `size_t *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_channel_get_exit_signal ( LIBSSH2_CHANNEL * channel , char * * exitsignal , size_t * exitsignal_len , char * * errmsg , size_t * errmsg_len , char * * langtag , size_t * langtag_len )
```

libssh2_channel_get_exit_signal

Получите сигнал выхода (без начального "SIG"), сообщение об ошибке и языковой тег во вновь выделенные buffer указанной длины.  Вызывающий объект может использовать pointer NULL, чтобы указать, что значение не следует устанавливать.
Переменные *_len устанавливаются, если они не являются NULL, даже если соответствующий строковый parameter равен NULL.  Возвращает LIBSSH2_ERROR_NONE в случае успеха или error code API.

**Native result:** `int`.

**Фрагмент исходного примера:**

```c
while((rc = libssh2_channel_close(channel)) == LIBSSH2_ERROR_EAGAIN)
    waitsocket(sock, session);

if(rc == 0) {
    exitcode = libssh2_channel_get_exit_status(channel);
    libssh2_channel_get_exit_signal(channel, &exitsignal,
                                    NULL, NULL, NULL, NULL, NULL);
}

if(exitsignal)
    fprintf(stderr, "\nGot signal: %s\n", exitsignal);
else
    fprintf(stderr, "\nEXIT: %d bytecount: %ld\n",
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Собственный SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды и пути задаются исходником и argv.

**Форма вызова:**

```lm2
net\ssh\libssh2\channel_get_exit_signal(channel := input_channel; exitsignal := input_exitsignal; exitsignal_len := input_exitsignal_len; errmsg := input_errmsg; errmsg_len := input_errmsg_len; langtag := input_langtag; langtag_len := input_langtag_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [channel.c:1797](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L1797) · [libssh2.h:1035](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1035) · [ssh2_exec.c:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/ssh2_exec.c#L281)


<a id="method-capi_8c6a767239004f0c"></a>
## `libssh2_channel_get_exit_status`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_channel_get_exit_status ( LIBSSH2_CHANNEL * channel )
```

libssh2_channel_get_exit_status

Вернуть статус выхода программы канала. Обратите внимание, что фактический протокол предоставляет полный 32-битный код, возвращаемый этой function.  Мы не можем злоупотреблять этим, чтобы возвращать значения ошибок в случае ошибок, поэтому мы возвращаем ноль, если канал NULL.

**Native result:** `int`.

**Фрагмент исходного примера:**

```c
exitcode = 127;
while((rc = libssh2_channel_close(channel)) == LIBSSH2_ERROR_EAGAIN)
    waitsocket(sock, session);

if(rc == 0) {
    exitcode = libssh2_channel_get_exit_status(channel);
    libssh2_channel_get_exit_signal(channel, &exitsignal,
                                    NULL, NULL, NULL, NULL, NULL);
}

if(exitsignal)
    fprintf(stderr, "\nGot signal: %s\n", exitsignal);
else
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Собственный SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды и пути задаются исходником и argv.

**Форма вызова:**

```lm2
net\ssh\libssh2\channel_get_exit_status(channel := input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [channel.c:1780](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L1780) · [libssh2.h:1034](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1034) · [ssh2_exec.c:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/ssh2_exec.c#L280)


<a id="method-capi_a327227147429239"></a>
## `libssh2_channel_handle_extended_data`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Параметр исходного C-объявления. |
| `ignore_mode` | `int` | Параметр исходного C-объявления. |

```c
LIBSSH2_DEPRECATED ( 1.1 . 0 , "libssh2_channel_handle_extended_data2()" ) LIBSSH2_API void libssh2_channel_handle_extended_data ( LIBSSH2_CHANNEL * channel , int ignore_mode )
```

libssh2_channel_handle_extended_data (устарело, не используйте!)

Как extended data должны представляться вызывающему приложению? Оставить их в отдельных
channels[_read() _read_stdder()]? (NORMAL) Объединить extended data со
standard data? [всё через _read()]? (MERGE) Полностью игнорировать [отбрасывать
поступающие packets]? (IGNORE)

**Native result:** `( 1.1 . 0 , "libssh2_channel_handle_extended_data2()" ) void`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

Источник: [channel.c:2042](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L2042) · [libssh2.h:1005](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1005)


<a id="method-capi_efdfa59577d4b8a1"></a>
## `libssh2_channel_handle_extended_data2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Параметр исходного C-объявления. |
| `ignore_mode` | `int` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_channel_handle_extended_data2 ( LIBSSH2_CHANNEL * channel , int ignore_mode )
```

libssh2_channel_handle_extended_data2

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\channel_handle_extended_data2(channel := input_channel; ignore_mode := input_ignore_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [channel.c:2023](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L2023) · [libssh2.h:1008](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1008)


<a id="method-capi_8795cf0e3701a886"></a>
## `libssh2_channel_open_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |
| `channel_type` | `const char *` | Параметр исходного C-объявления. |
| `channel_type_len` | `unsigned int` | Параметр исходного C-объявления. |
| `window_size` | `unsigned int` | Параметр исходного C-объявления. |
| `packet_size` | `unsigned int` | Параметр исходного C-объявления. |
| `message` | `const char *` | Параметр исходного C-объявления. |
| `message_len` | `unsigned int` | Параметр исходного C-объявления. |

```c
LIBSSH2_API LIBSSH2_CHANNEL * libssh2_channel_open_ex ( LIBSSH2_SESSION * session , const char * channel_type , unsigned int channel_type_len , unsigned int window_size , unsigned int packet_size , const char * message , unsigned int message_len )
```

Возвращается любой function, которая блокируется во время операции чтения/записи.

libssh2_channel_open_ex

Установите общий канал сеанса

**Native result:** `LIBSSH2_CHANNEL *`.

**Форма вызова:**

```lm2
net\ssh\libssh2\channel_open_ex(session := input_session; channel_type := input_channel_type; channel_type_len := input_channel_type_len; window_size := input_window_size; packet_size := input_packet_size; message := input_message; message_len := input_message_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [channel.c:352](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L352) · [libssh2.h:835](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L835) · [libssh2.h:839](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L839)


<a id="method-capi_ae41489e08b6da18"></a>
## `libssh2_channel_process_startup`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Параметр исходного C-объявления. |
| `request` | `const char *` | Параметр исходного C-объявления. |
| `request_len` | `unsigned int` | Параметр исходного C-объявления. |
| `message` | `const char *` | Параметр исходного C-объявления. |
| `message_len` | `unsigned int` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_channel_process_startup ( LIBSSH2_CHANNEL * channel , const char * request , unsigned int request_len , const char * message , unsigned int message_len )
```

libssh2_channel_process_startup

Примитив для libssh2_channel_(оболочка|exec|подсистема)

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\channel_process_startup(channel := input_channel; request := input_request; request_len := input_request_len; message := input_message; message_len := input_message_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [channel.c:1628](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L1628) · [libssh2.h:922](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L922)


<a id="method-capi_201906a64d697ce9"></a>
## `libssh2_channel_read_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Параметр исходного C-объявления. |
| `stream_id` | `int` | Параметр исходного C-объявления. |
| `buf` | `char *` | Параметр исходного C-объявления. |
| `buflen` | `size_t` | Параметр исходного C-объявления. |

```c
LIBSSH2_API ssize_t libssh2_channel_read_ex ( LIBSSH2_CHANNEL * channel , int stream_id , char * buf , size_t buflen )
```

libssh2_channel_read_ex

Чтение данных из канала (блокировка или неблокировка в зависимости от установленного состояния)

Когда это делается без блокировки, важно не возвращать 0 до тех пор, пока текущий канал чтения не будет завершен. Если мы читаем данные из сети, но в buffer нет payload, мы должны обязательно вернуть LIBSSH2_ERROR_EAGAIN.

Эта function сначала проверяет наличие достаточного окна приема для приема всего содержимого buffer. Приложение может выбрать
отрегулируйте окно приема, чтобы повысить производительность передачи.

**Native result:** `ssize_t`.

**Форма вызова:**

```lm2
net\ssh\libssh2\channel_read_ex(channel := input_channel; stream_id := input_stream_id; buf := input_buf; buflen := input_buflen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [channel.c:2227](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L2227) · [libssh2.h:938](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L938)


<a id="method-capi_6aca0076577e2710"></a>
## `libssh2_channel_receive_window_adjust`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Параметр исходного C-объявления. |
| `adjustment` | `unsigned long` | Параметр исходного C-объявления. |
| `force` | `unsigned char` | Параметр исходного C-объявления. |

```c
LIBSSH2_DEPRECATED ( 1.1 . 0 , "Use libssh2_channel_receive_window_adjust2()" ) LIBSSH2_API unsigned long libssh2_channel_receive_window_adjust ( LIBSSH2_CHANNEL * channel , unsigned long adjustment , unsigned char force )
```

libssh2_channel_receive_window_adjust (устарело, не используйте!)

Настройте окно приема для канала с помощью регулировочных byte. Если сумма, подлежащая корректировке, меньше LIBSSH2_CHANNEL_MINADJUST, а принудительное значение равно 0, сумма корректировки будет поставлена ​​в очередь для следующего packet.

Возвращает новый размер окна приема (в понимании удаленной стороны).
Обратите внимание, что он также может вернуть EAGAIN, что очень глупо.

**Native result:** `( 1.1 . 0 , "Use libssh2_channel_receive_window_adjust2()" ) unsigned long`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

Источник: [channel.c:1934](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L1934) · [libssh2.h:961](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L961)


<a id="method-capi_557b5bc57d5cd720"></a>
## `libssh2_channel_receive_window_adjust2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Параметр исходного C-объявления. |
| `adjustment` | `unsigned long` | Параметр исходного C-объявления. |
| `force` | `unsigned char` | Параметр исходного C-объявления. |
| `storewindow` | `unsigned int *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_channel_receive_window_adjust2 ( LIBSSH2_CHANNEL * channel , unsigned long adjustment , unsigned char force , unsigned int * storewindow )
```

libssh2_channel_receive_window_adjust2

Настройте окно приема для канала с помощью регулировочных byte. Если сумма, подлежащая корректировке, меньше LIBSSH2_CHANNEL_MINADJUST, а принудительное значение равно 0, сумма корректировки будет поставлена ​​в очередь для следующего packet.

Сохраняет новый размер окна приема в данных, на которые указывает 'window'.

Возвращает error code "normal": 0 — в случае успеха, отрицательный — в случае неудачи.

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\channel_receive_window_adjust2(channel := input_channel; adjustment := input_adjustment; force := input_force; storewindow := input_storewindow)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [channel.c:1967](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L1967) · [libssh2.h:966](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L966)


<a id="method-capi_1a92a97867dee381"></a>
## `libssh2_channel_request_auth_agent`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_channel_request_auth_agent ( LIBSSH2_CHANNEL * channel )
```

libssh2_channel_request_auth_agent

Запрашивает, чтобы для сеанса была включена переадресация агента. Запрос должен быть отправлен по определенному каналу, который запускает прослушиватель агента на удаленной стороне. После закрытия канала прослушиватель агента продолжает существовать.

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\channel_request_auth_agent(channel := input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [channel.c:1213](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L1213) · [libssh2.h:883](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L883)


<a id="method-capi_d46838c0bd6285d1"></a>
## `libssh2_channel_request_pty_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Параметр исходного C-объявления. |
| `term` | `const char *` | Параметр исходного C-объявления. |
| `term_len` | `unsigned int` | Параметр исходного C-объявления. |
| `modes` | `const char *` | Параметр исходного C-объявления. |
| `modes_len` | `unsigned int` | Параметр исходного C-объявления. |
| `width` | `int` | Параметр исходного C-объявления. |
| `height` | `int` | Параметр исходного C-объявления. |
| `width_px` | `int` | Параметр исходного C-объявления. |
| `height_px` | `int` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_channel_request_pty_ex ( LIBSSH2_CHANNEL * channel , const char * term , unsigned int term_len , const char * modes , unsigned int modes_len , int width , int height , int width_px , int height_px )
```

libssh2_channel_request_pty_ex Да... Запросить PTY

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\channel_request_pty_ex(channel := input_channel; term := input_term; term_len := input_term_len; modes := input_modes; modes_len := input_modes_len; width := input_width; height := input_height; width_px := input_width_px; height_px := input_height_px)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [channel.c:1267](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L1267) · [libssh2.h:885](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L885)


<a id="method-capi_b28aafd557264b20"></a>
## `libssh2_channel_request_pty_size_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Параметр исходного C-объявления. |
| `width` | `int` | Параметр исходного C-объявления. |
| `height` | `int` | Параметр исходного C-объявления. |
| `width_px` | `int` | Параметр исходного C-объявления. |
| `height_px` | `int` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_channel_request_pty_size_ex ( LIBSSH2_CHANNEL * channel , int width , int height , int width_px , int height_px )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\channel_request_pty_size_ex(channel := input_channel; width := input_width; height := input_height; width_px := input_width_px; height_px := input_height_px)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libssh2.h:901](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L901)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c7dea1e9c895aacf"></a>
## `libssh2_channel_send_eof`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_channel_send_eof ( LIBSSH2_CHANNEL * channel )
```

libssh2_channel_send_eof

Отправить EOF на канал

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\channel_send_eof(channel := input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [channel.c:2521](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L2521) · [libssh2.h:1042](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1042)


<a id="method-capi_076f159eff9774af"></a>
## `libssh2_channel_set_blocking`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Параметр исходного C-объявления. |
| `blocking` | `int` | Параметр исходного C-объявления. |

```c
LIBSSH2_API void libssh2_channel_set_blocking ( LIBSSH2_CHANNEL * channel , int blocking )
```

libssh2_channel_set_blocking

Включите или выключите блокировку канала BEHAVIOR. socket останется неблокирующим.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\ssh\libssh2\channel_set_blocking(channel := input_channel; blocking := input_blocking)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [channel.c:1650](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L1650) · [libssh2.h:992](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L992)


<a id="method-capi_a893b43d8abf410e"></a>
## `libssh2_channel_setenv_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Параметр исходного C-объявления. |
| `varname` | `const char *` | Параметр исходного C-объявления. |
| `varname_len` | `unsigned int` | Параметр исходного C-объявления. |
| `value` | `const char *` | Параметр исходного C-объявления. |
| `value_len` | `unsigned int` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_channel_setenv_ex ( LIBSSH2_CHANNEL * channel , const char * varname , unsigned int varname_len , const char * value , unsigned int value_len )
```

libssh2_channel_setenv_ex

Установите переменную среды перед запросом оболочки/программы/подсистемы

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\channel_setenv_ex(channel := input_channel; varname := input_varname; varname_len := input_varname_len; value := input_value; value_len := input_value_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [channel.c:986](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L986) · [libssh2.h:872](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L872)


<a id="method-capi_617e229cdc8a9574"></a>
## `libssh2_channel_signal_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Параметр исходного C-объявления. |
| `signame` | `const char *` | Параметр исходного C-объявления. |
| `signame_len` | `size_t` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_channel_signal_ex ( LIBSSH2_CHANNEL * channel , const char * signame , size_t signame_len )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\channel_signal_ex(channel := input_channel; signame := input_signame; signame_len := input_signame_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libssh2.h:916](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L916)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bc98da778b57d7d3"></a>
## `libssh2_channel_wait_closed`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_channel_wait_closed ( LIBSSH2_CHANNEL * channel )
```

libssh2_channel_wait_closed

Ожидание закрытия канала после EOF

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\channel_wait_closed(channel := input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [channel.c:2790](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L2790) · [libssh2.h:1046](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1046)


<a id="method-capi_f4f7fb14a0a26456"></a>
## `libssh2_channel_wait_eof`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_channel_wait_eof ( LIBSSH2_CHANNEL * channel )
```

libssh2_channel_wait_eof

Ожидаю канал EOF

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\channel_wait_eof(channel := input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [channel.c:2629](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L2629) · [libssh2.h:1044](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1044)


<a id="method-capi_00a091b3db677d48"></a>
## `libssh2_channel_window_read_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Параметр исходного C-объявления. |
| `read_avail` | `unsigned long *` | Параметр исходного C-объявления. |
| `window_size_initial` | `unsigned long *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API unsigned long libssh2_channel_window_read_ex ( LIBSSH2_CHANNEL * channel , unsigned long * read_avail , unsigned long * window_size_initial )
```

**Native result:** `unsigned long`.

**Форма вызова:**

```lm2
net\ssh\libssh2\channel_window_read_ex(channel := input_channel; read_avail := input_read_avail; window_size_initial := input_window_size_initial)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libssh2.h:952](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L952)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_98c75183f8d2440e"></a>
## `libssh2_channel_window_write_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Параметр исходного C-объявления. |
| `window_size_initial` | `unsigned long *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API unsigned long libssh2_channel_window_write_ex ( LIBSSH2_CHANNEL * channel , unsigned long * window_size_initial )
```

libssh2_channel_window_write_ex

Проверить состояние окна записи. Возвращает количество byte, которые можно безопасно записать в канал без блокировки. window_size_initial (если передан) будет заполнен размером начального окна, как определено запросом channel_open.

**Native result:** `unsigned long`.

**Форма вызова:**

```lm2
net\ssh\libssh2\channel_window_write_ex(channel := input_channel; window_size_initial := input_window_size_initial)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [channel.c:2969](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L2969) · [libssh2.h:983](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L983)


<a id="method-capi_33ed26c8697e55d6"></a>
## `libssh2_channel_write_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Параметр исходного C-объявления. |
| `stream_id` | `int` | Параметр исходного C-объявления. |
| `buf` | `const char *` | Параметр исходного C-объявления. |
| `buflen` | `size_t` | Параметр исходного C-объявления. |

```c
LIBSSH2_API ssize_t libssh2_channel_write_ex ( LIBSSH2_CHANNEL * channel , int stream_id , const char * buf , size_t buflen )
```

libssh2_channel_write_ex

Отправка данных в канал

**Native result:** `ssize_t`.

**Форма вызова:**

```lm2
net\ssh\libssh2\channel_write_ex(channel := input_channel; stream_id := input_stream_id; buf := input_buf; buflen := input_buflen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [channel.c:2470](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L2470) · [libssh2.h:971](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L971)


<a id="method-capi_313bc317232d20b7"></a>
## `libssh2_channel_x11_req_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Параметр исходного C-объявления. |
| `single_connection` | `int` | Параметр исходного C-объявления. |
| `auth_proto` | `const char *` | Параметр исходного C-объявления. |
| `auth_cookie` | `const char *` | Параметр исходного C-объявления. |
| `screen_number` | `int` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_channel_x11_req_ex ( LIBSSH2_CHANNEL * channel , int single_connection , const char * auth_proto , const char * auth_cookie , int screen_number )
```

libssh2_channel_x11_req_ex Переадресация запроса X11

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\channel_x11_req_ex(channel := input_channel; single_connection := input_single_connection; auth_proto := input_auth_proto; auth_cookie := input_auth_cookie; screen_number := input_screen_number)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [channel.c:1499](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L1499) · [libssh2.h:908](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L908)


<a id="method-capi_d2ae6c00b02086bd"></a>
## `libssh2_crypto_engine`

### Аргументы

Без аргументов.

```c
LIBSSH2_API libssh2_crypto_engine_t libssh2_crypto_engine ( void )
```

**Native result:** `libssh2_crypto_engine_t`.

**Форма вызова:**

```lm2
net\ssh\libssh2\crypto_engine()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [libssh2.h:1088](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1088)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1b35217636878d6a"></a>
## `libssh2_exit`

### Аргументы

Без аргументов.

```c
LIBSSH2_API void libssh2_exit ( void )
```

libssh2_exit()

Выйдите из function libssh2 и освободите всю внутреннюю memory.

**Native result:** `void`.

**Фрагмент исходного примера:**

```c
        LIBSSH2_SOCKET_CLOSE(sock);
    }

    fprintf(stderr, "all done\n");

    libssh2_exit();

#ifdef _WIN32
    WSACleanup();
#endif

    return 0;
}
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Собственный SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды и пути задаются исходником и argv.

**Форма вызова:**

```lm2
net\ssh\libssh2\exit()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [libssh2.h:616](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L616) · [libssh2.h:621](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L621) · [sftp.c:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/sftp.c#L302)


<a id="method-capi_09cc2e799c91c792"></a>
## `libssh2_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |
| `ptr` | `void *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API void libssh2_free ( LIBSSH2_SESSION * session , void * ptr )
```

libssh2_free()

Освободить memory, выделенную предыдущим вызовом function libssh2.

---- Конец кодировки Base64 ----

**Native result:** `void`.

**Форма вызова:**

```lm2
net\ssh\libssh2\free(session := input_session; ptr := input_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [misc.c:509](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/misc.c#L509) · [libssh2.h:623](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L623) · [libssh2.h:628](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L628)


<a id="method-capi_b29d195275c1b6a0"></a>
## `libssh2_hostkey_hash`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |
| `hash_type` | `int` | Параметр исходного C-объявления. |

```c
LIBSSH2_API const char * libssh2_hostkey_hash ( LIBSSH2_SESSION * session , int hash_type )
```

libssh2_hostkey_hash

Возвращает хэш-подпись. Возвращенный buffer не должен освобождаться. Длина buffer определяется type хеша, т. е. MD5 == 16, SHA1 == 20, SHA256 == 32.

**Native result:** `const char *`.

**Фрагмент исходного примера:**

```c
/* At this point we have not yet authenticated.  The first thing to do
 * is check the hostkey's fingerprint against our known hosts Your app
 * may have it hard coded, may go to a file, may present it to the
 * user, that's your call
 */
fingerprint = libssh2_hostkey_hash(session, LIBSSH2_HOSTKEY_HASH_SHA1);
fprintf(stderr, "Fingerprint: ");
for(i = 0; i < 20; i++) {
    fprintf(stderr, "%02X ", (unsigned char)fingerprint[i]);
}
fprintf(stderr, "\n");

/* check what authentication methods are available */
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Собственный SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды и пути задаются исходником и argv.

**Форма вызова:**

```lm2
net\ssh\libssh2\hostkey_hash(session := input_session; hash_type := input_hash_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [hostkey.c:1383](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/hostkey.c#L1383) · [libssh2.h:684](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L684) · [sftp.c:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/sftp.c#L178)


<a id="method-capi_d2e2a72555aba9ee"></a>
## `libssh2_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `flags` | `int` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_init ( int flags )
```

libssh2_init()

Инициализируйте function libssh2.  Обычно это инициализирует криптобиблиотеку.  Он использует глобальное состояние и не является thread-safe — вы должны убедиться, что эта function не вызывается одновременно.

flag могут быть:
0: Обычная инициализация LIBSSH2_INIT_NO_CRYPTO: Не инициализировать криптобиблиотеку (т.
OPENSSL_add_cipher_algoritms() для OpenSSL

Возвращает 0 в случае успеха или отрицательное значение в случае ошибки.

**Native result:** `int`.

**Фрагмент исходного примера:**

```c
}
if(argc > 4) {
    sftppath = argv[4];
}

rc = libssh2_init(0);
if(rc) {
    fprintf(stderr, "libssh2 initialization failed (%d)\n", rc);
    return 1;
}

/*
 * The application code is responsible for creating the socket
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Собственный SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды и пути задаются исходником и argv.

**Форма вызова:**

```lm2
net\ssh\libssh2\init(flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libssh2.h:600](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L600) · [libssh2.h:614](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L614) · [sftp.c:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/sftp.c#L130)


<a id="method-capi_922b44198dec93cf"></a>
## `libssh2_keepalive_config`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |
| `want_reply` | `int` | Параметр исходного C-объявления. |
| `interval` | `unsigned int` | Параметр исходного C-объявления. |

```c
LIBSSH2_API void libssh2_keepalive_config ( LIBSSH2_SESSION * session , int want_reply , unsigned int interval )
```

libssh2_keepalive_config()

Установите, как часто следует отправлять сообщения поддержки активности.  WANT_REPLY указывает, должны ли сообщения поддержки активности запрашивать ответ от сервера.  INTERVAL — это количество секунд, которое может пройти без каких-либо операций ввода-вывода. Используйте 0 (по умолчанию), чтобы отключить проверки активности.  Чтобы избежать некоторых угловых случаев цикла занятости, если вы укажете интервал 1, он будет обрабатываться как 2.

Обратите внимание, что неблокирующие приложения отвечают за отправку сообщений поддержки активности с помощью libssh2_keepalive_send().

Поддерживающая жизнь штука.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\ssh\libssh2\keepalive_config(session := input_session; want_reply := input_want_reply; interval := input_interval)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [keepalive.c:43](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/keepalive.c#L43) · [libssh2.h:1459](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1459) · [libssh2.h:1472](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1472)


<a id="method-capi_b3e06160e6e38e7b"></a>
## `libssh2_keepalive_send`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |
| `seconds_to_next` | `int *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_keepalive_send ( LIBSSH2_SESSION * session , int * seconds_to_next )
```

libssh2_keepalive_send()

При необходимости отправьте сообщение поддержки активности.  SECONDS_TO_NEXT указывает, сколько секунд вы можете спать после этого звонка, прежде чем вам нужно будет позвонить еще раз.  Возвращает 0 в случае успеха или LIBSSH2_ERROR_SOCKET_SEND в случае ошибок ввода-вывода.

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\keepalive_send(session := input_session; seconds_to_next := input_seconds_to_next)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libssh2.h:1476](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1476) · [libssh2.h:1484](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1484)


<a id="method-capi_25c6910a61a3edcb"></a>
## `libssh2_knownhost_add`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `hosts` | `LIBSSH2_KNOWNHOSTS *` | Параметр исходного C-объявления. |
| `host` | `const char *` | Параметр исходного C-объявления. |
| `salt` | `const char *` | Параметр исходного C-объявления. |
| `key` | `const char *` | Параметр исходного C-объявления. |
| `keylen` | `size_t` | Параметр исходного C-объявления. |
| `typemask` | `int` | Параметр исходного C-объявления. |
| `store` | `struct libssh2_knownhost * *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_knownhost_add ( LIBSSH2_KNOWNHOSTS * hosts , const char * host , const char * salt , const char * key , size_t keylen , int typemask , struct libssh2_knownhost * * store )
```

libssh2_knownhost_add

Добавьте хост и связанный с ним ключ в коллекцию известных хостов.

argument 'type' указывает format данного хоста и ключей:

plain — ascii "hostname.domain.tld" sha1 — SHA1(<salt> <host>) в кодировке base64!
custom — другой hash

Если в качестве type выбран 'sha1', salt должен быть указан в argument salt. Это тоже в кодировке base64.

SHA-1 hash — это то, что OpenSSH можно использовать в файлах known_hosts.  Если используется пользовательский type, соль игнорируется, и вы должны предоставить предварительно хешированный хост при проверке его в function libssh2_knownhost_check().

parameter keylen можно опустить (ноль), если ключ предоставляется в виде string в кодировке base64, завершающейся NULL.

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\knownhost_add(hosts := input_hosts; host := input_host; salt := input_salt; key := input_key; keylen := input_keylen; typemask := input_typemask; store := input_store)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [knownhost.c:261](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/knownhost.c#L261) · [libssh2.h:1158](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1158)


<a id="method-capi_b36be01363a6c0ad"></a>
## `libssh2_knownhost_addc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `hosts` | `LIBSSH2_KNOWNHOSTS *` | Параметр исходного C-объявления. |
| `host` | `const char *` | Параметр исходного C-объявления. |
| `salt` | `const char *` | Параметр исходного C-объявления. |
| `key` | `const char *` | Параметр исходного C-объявления. |
| `keylen` | `size_t` | Параметр исходного C-объявления. |
| `comment` | `const char *` | Параметр исходного C-объявления. |
| `commentlen` | `size_t` | Параметр исходного C-объявления. |
| `typemask` | `int` | Параметр исходного C-объявления. |
| `store` | `struct libssh2_knownhost * *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_knownhost_addc ( LIBSSH2_KNOWNHOSTS * hosts , const char * host , const char * salt , const char * key , size_t keylen , const char * comment , size_t commentlen , int typemask , struct libssh2_knownhost * * store )
```

libssh2_knownhost_addc()

Добавьте хост и связанный с ним ключ в коллекцию известных хостов.

Принимает argument комментария, который может быть NULL.  Комментарий NULL указывает на отсутствие комментария и запись заканчивается сразу после ключа при записи в файл.  Пустая string комментария "" будет обозначать пустой комментарий, который приведет к написанию одного пробела после ключа.

argument 'type' указывает format данного хоста и ключей:

обычный — ascii "hostname.domain.tld" sha1 — SHA1(<salt> <host>) base64 в кодировке!
кастом - другой хэш

Если в качестве type выбран 'sha1', соль должна быть указана в argument соли. Это тоже в кодировке base64.

SHA-1 hash — это то, что OpenSSH можно использовать в файлах known_hosts.
Если используется пользовательский type, соль игнорируется, и вы должны предоставить предварительно хешированный хост при проверке его в function libssh2_knownhost_check().

parameter keylen можно опустить (ноль), если ключ предоставляется в виде string в кодировке base64, завершающейся NULL.

libssh2_knownhost_addc

Добавьте хост и связанный с ним ключ в коллекцию известных хостов.

Принимает argument комментария, который может быть NULL.  Комментарий NULL указывает на отсутствие комментария и запись заканчивается сразу после ключа при записи в файл.  Пустая string комментария "" будет обозначать пустой комментарий, который приведет к написанию одного пробела после ключа.

argument 'type' указывает format данного хоста и ключей:

обычный — ascii "hostname.domain.tld" sha1 — SHA1(<salt> <host>) base64 в кодировке!
кастом - другой хеш

Если в качестве type выбран 'sha1', соль должна быть указана в argument соли. Это тоже в кодировке base64.

SHA-1 hash — это то, что OpenSSH можно использовать в файлах known_hosts.  Если используется пользовательский type, соль игнорируется, и вы должны предоставить предварительно хешированный хост при проверке его в function libssh2_knownhost_check().

parameter keylen можно опустить (ноль), если ключ предоставляется в виде string в кодировке base64, завершающейся NULL.

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\knownhost_addc(hosts := input_hosts; host := input_host; salt := input_salt; key := input_key; keylen := input_keylen; comment := input_comment; commentlen := input_commentlen; typemask := input_typemask; store := input_store)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [knownhost.c:294](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/knownhost.c#L294) · [libssh2.h:1164](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1164) · [libssh2.h:1192](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1192)


<a id="method-capi_7dabfdfc1ca7606c"></a>
## `libssh2_knownhost_check`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `hosts` | `LIBSSH2_KNOWNHOSTS *` | Параметр исходного C-объявления. |
| `host` | `const char *` | Параметр исходного C-объявления. |
| `key` | `const char *` | Параметр исходного C-объявления. |
| `keylen` | `size_t` | Параметр исходного C-объявления. |
| `typemask` | `int` | Параметр исходного C-объявления. |
| `knownhost` | `struct libssh2_knownhost * *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_knownhost_check ( LIBSSH2_KNOWNHOSTS * hosts , const char * host , const char * key , size_t keylen , int typemask , struct libssh2_knownhost * * knownhost )
```

libssh2_knownhost_check()

Проверьте хост и связанный с ним ключ по коллекции известных хостов.

type — это type/format данного имени хоста.

plain — ascii "hostname.domain.tld"
custom — предварительно хешированный в кодировке base64. Обратите внимание, что при этом нельзя использовать соли.

'knownhost' можно установить на NULL, если эта информация вас не волнует.

libssh2_knownhost_check

Проверьте хост и связанный с ним ключ по коллекции известных хостов.

Маска type — это type/format данного имени хоста и ключа.

plain — ascii "hostname.domain.tld"
sha1 — НЕ ПОДДЕРЖИВАЕТСЯ НА ВХОДЕ
custom — предварительно хешированная кодировка base64. Обратите внимание, что при этом нельзя использовать соли.

**Результат:** Значения LIBSSH2_KNOWNHOST_CHECK_* см. ниже.

LIBSSH2_KNOWNHOST_CHECK_FAILURE
LIBSSH2_KNOWNHOST_CHECK_NOTFOUND
LIBSSH2_KNOWNHOST_CHECK_MATCH
LIBSSH2_KNOWNHOST_CHECK_MISMATCH

**Форма вызова:**

```lm2
net\ssh\libssh2\knownhost_check(hosts := input_hosts; host := input_host; key := input_key; keylen := input_keylen; typemask := input_typemask; knownhost := input_knownhost)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [knownhost.c:499](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/knownhost.c#L499) · [libssh2.h:1199](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1199) · [libssh2.h:1224](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1224)


<a id="method-capi_4bf9e2b984771692"></a>
## `libssh2_knownhost_checkp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `hosts` | `LIBSSH2_KNOWNHOSTS *` | Параметр исходного C-объявления. |
| `host` | `const char *` | Параметр исходного C-объявления. |
| `port` | `int` | Параметр исходного C-объявления. |
| `key` | `const char *` | Параметр исходного C-объявления. |
| `keylen` | `size_t` | Параметр исходного C-объявления. |
| `typemask` | `int` | Параметр исходного C-объявления. |
| `knownhost` | `struct libssh2_knownhost * *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_knownhost_checkp ( LIBSSH2_KNOWNHOSTS * hosts , const char * host , int port , const char * key , size_t keylen , int typemask , struct libssh2_knownhost * * knownhost )
```

эта function идентична приведенной выше, но также принимает argument порта, который позволяет libssh2 лучше проверять

libssh2_knownhost_checkp

Проверьте хост+порт и связанный с ним ключ по набору известных хостов.

Обратите внимание: если для 'port' указано значение больше нуля, function проверки сможет проверять выделенный ключ для этой конкретной комбинации хост+порт, а если 'port' имеет отрицательное значение, она проверяет только общий ключ хоста.

Маска type — это type/format данного имени хоста и ключа.

plain — ascii "hostname.domain.tld"
sha1 — НЕ ПОДДЕРЖИВАЕТСЯ НА ВХОДЕ
custom — предварительно хешированный в кодировке base64. Обратите внимание, что при этом нельзя использовать соли.

**Результат:** LIBSSH2_KNOWNHOST_CHECK_FAILURE
LIBSSH2_KNOWNHOST_CHECK_NOTFOUND
LIBSSH2_KNOWNHOST_CHECK_MATCH
LIBSSH2_KNOWNHOST_CHECK_MISMATCH

**Фрагмент исходного примера:**

```c
                            LIBSSH2_KNOWNHOST_FILE_OPENSSH);

fingerprint = libssh2_session_hostkey(session, &len, &type);
if(fingerprint) {
    struct libssh2_knownhost *host;
    int check = libssh2_knownhost_checkp(nh, hostname, 22,
                                         fingerprint, len,
                                         LIBSSH2_KNOWNHOST_TYPE_PLAIN|
                                         LIBSSH2_KNOWNHOST_KEYENC_RAW,
                                         &host);

    fprintf(stderr, "Host check: %d, key: %s\n", check,
            (check <= LIBSSH2_KNOWNHOST_CHECK_MISMATCH) ?
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Собственный SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды и пути задаются исходником и argv.

**Форма вызова:**

```lm2
net\ssh\libssh2\knownhost_checkp(hosts := input_hosts; host := input_host; port := input_port; key := input_key; keylen := input_keylen; typemask := input_typemask; knownhost := input_knownhost)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [knownhost.c:527](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/knownhost.c#L527) · [libssh2.h:1229](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1229) · [libssh2.h:1232](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1232) · [ssh2_exec.c:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/ssh2_exec.c#L178)


<a id="method-capi_2bfbf83ba1fdf475"></a>
## `libssh2_knownhost_del`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `hosts` | `LIBSSH2_KNOWNHOSTS *` | Параметр исходного C-объявления. |
| `entry` | `struct libssh2_knownhost *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_knownhost_del ( LIBSSH2_KNOWNHOSTS * hosts , struct libssh2_knownhost * entry )
```

libssh2_knownhost_del()

Удалить хост из коллекции известных хостов. Структура 'entry' извлекается путем вызова libssh2_knownhost_check().

libssh2_knownhost_del

Remove хоста из коллекции известных хостов.

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\knownhost_del(hosts := input_hosts; entry := input_entry)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [knownhost.c:562](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/knownhost.c#L562) · [libssh2.h:1238](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1238) · [libssh2.h:1246](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1246)


<a id="method-capi_16a9392296e547b5"></a>
## `libssh2_knownhost_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `hosts` | `LIBSSH2_KNOWNHOSTS *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API void libssh2_knownhost_free ( LIBSSH2_KNOWNHOSTS * hosts )
```

libssh2_knownhost_free()

Бесплатная целая коллекция известных хостов.

libssh2_knownhost_free

Бесплатная целая коллекция известных хостов.

**Native result:** `void`.

**Фрагмент исходного примера:**

```c
}
else {
    /* eeek, do cleanup here */
    return 3;
}
libssh2_knownhost_free(nh);

if(strlen(password) != 0) {
    /* We could authenticate via password */
    while((rc = libssh2_userauth_password(session, username, password)) ==
          LIBSSH2_ERROR_EAGAIN);
    if(rc) {
        fprintf(stderr, "Authentication by password failed.\n");
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Собственный SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды и пути задаются исходником и argv.

**Форма вызова:**

```lm2
net\ssh\libssh2\knownhost_free(hosts := input_hosts)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [knownhost.c:595](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/knownhost.c#L595) · [libssh2.h:1249](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1249) · [libssh2.h:1256](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1256) · [ssh2_exec.c:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/ssh2_exec.c#L197)


<a id="method-capi_df235e6d19d02f1c"></a>
## `libssh2_knownhost_get`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `hosts` | `LIBSSH2_KNOWNHOSTS *` | Параметр исходного C-объявления. |
| `store` | `struct libssh2_knownhost * *` | Параметр исходного C-объявления. |
| `prev` | `struct libssh2_knownhost *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_knownhost_get ( LIBSSH2_KNOWNHOSTS * hosts , struct libssh2_knownhost * * store , struct libssh2_knownhost * prev )
```

libssh2_knownhost_get()

Просмотрите внутренний список известных хостов. Передайте NULL 'prev', чтобы получить первый. Или передайте pointer на ранее возвращенный, чтобы получить следующий.

libssh2_knownhost_get

Просмотрите внутренний список известных хостов. Передайте NULL 'prev', чтобы получить первый.

**Результат:** 0, если в 'store'
1  был сохранен точный хост, если конец хостов [отрицательный] при ошибках

**Форма вызова:**

```lm2
net\ssh\libssh2\knownhost_get(hosts := input_hosts; store := input_store; prev := input_prev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [knownhost.c:1245](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/knownhost.c#L1245) · [libssh2.h:1319](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1319) · [libssh2.h:1332](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1332)


<a id="method-capi_6c838e22d303555a"></a>
## `libssh2_knownhost_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API LIBSSH2_KNOWNHOSTS * libssh2_knownhost_init ( LIBSSH2_SESSION * session )
```

libssh2_knownhost_init()

Инициализировать коллекцию известных хостов. Возвращает pointer на коллекцию.

libssh2_knownhost_init

Инициализировать коллекцию известных хостов. Возвращает pointer на коллекцию.

**Native result:** `LIBSSH2_KNOWNHOSTS *`.

**Фрагмент исходного примера:**

```c
if(rc) {
    fprintf(stderr, "Failure establishing SSH session: %d\n", rc);
    goto shutdown;
}

nh = libssh2_knownhost_init(session);
if(!nh) {
    /* eeek, do cleanup here */
    return 2;
}

/* read all hosts from here */
libssh2_knownhost_readfile(nh, "known_hosts",
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Собственный SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды и пути задаются исходником и argv.

**Форма вызова:**

```lm2
net\ssh\libssh2\knownhost_init(session := input_session)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [knownhost.c:87](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/knownhost.c#L87) · [libssh2.h:1103](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1103) · [libssh2.h:1110](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1110) · [ssh2_exec.c:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/ssh2_exec.c#L161)


<a id="method-capi_fb03d0be8dc139a2"></a>
## `libssh2_knownhost_readfile`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `hosts` | `LIBSSH2_KNOWNHOSTS *` | Параметр исходного C-объявления. |
| `filename` | `const char *` | Параметр исходного C-объявления. |
| `type` | `int` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_knownhost_readfile ( LIBSSH2_KNOWNHOSTS * hosts , const char * filename , int type )
```

libssh2_knownhost_readfile()

Добавьте пары хостов+ключей из данного файла.

Возвращает отрицательное значение для ошибки или количества успешно добавленных хостов.

В настоящее время эта реализация знает только один 'type' (openssh), все остальные зарезервированы для использования в будущем.

libssh2_knownhost_readfile

Чтение пар хост+ключ из заданного файла.

Возвращает отрицательное значение для ошибки или количества успешно добавленных хостов.

**Native result:** `int`.

**Фрагмент исходного примера:**

```c
    /* eeek, do cleanup here */
    return 2;
}

/* read all hosts from here */
libssh2_knownhost_readfile(nh, "known_hosts",
                           LIBSSH2_KNOWNHOST_FILE_OPENSSH);

/* store all known hosts to here */
libssh2_knownhost_writefile(nh, "dumpfile",
                            LIBSSH2_KNOWNHOST_FILE_OPENSSH);

fingerprint = libssh2_session_hostkey(session, &len, &type);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Собственный SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды и пути задаются исходником и argv.

**Форма вызова:**

```lm2
net\ssh\libssh2\knownhost_readfile(hosts := input_hosts; filename := input_filename; type := input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [knownhost.c:950](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/knownhost.c#L950) · [libssh2.h:1270](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1270) · [libssh2.h:1284](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1284) · [ssh2_exec.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/ssh2_exec.c#L168)


<a id="method-capi_3d2af56b34609659"></a>
## `libssh2_knownhost_readline`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `hosts` | `LIBSSH2_KNOWNHOSTS *` | Параметр исходного C-объявления. |
| `line` | `const char *` | Параметр исходного C-объявления. |
| `len` | `size_t` | Параметр исходного C-объявления. |
| `type` | `int` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_knownhost_readline ( LIBSSH2_KNOWNHOSTS * hosts , const char * line , size_t len , int type )
```

libssh2_knownhost_readline()

Передать строку файла с 'type'. Это заставляет libssh2 прочитать эту строку.

Поддерживается только type LIBSSH2_KNOWNHOST_FILE_OPENSSH.

libssh2_knownhost_readline

Передать строку файла с 'type'.

Поддерживается только type LIBSSH2_KNOWNHOST_FILE_OPENSSH.

Format строки OpenSSH:

<host> <key>

Две части формируются следующим образом:

<host> может быть
<name> или <hash>

<name> состоит из
[name], после которого необязательно следует [,name] один или несколько раз

<hash> состоит из
|1|<salt>|hash

<key> может быть одним из следующих:
[bit RSA] [e] [n как десятичное число] 'ssh-dss' [ключ в кодировке Base64] 'ssh-rsa' [ключ в кодировке Base64]

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\knownhost_readline(hosts := input_hosts; line := input_line; len := input_len; type := input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [knownhost.c:850](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/knownhost.c#L850) · [libssh2.h:1258](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1258) · [libssh2.h:1267](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1267)


<a id="method-capi_2c138bfd0cd9a675"></a>
## `libssh2_knownhost_writefile`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `hosts` | `LIBSSH2_KNOWNHOSTS *` | Параметр исходного C-объявления. |
| `filename` | `const char *` | Параметр исходного C-объявления. |
| `type` | `int` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_knownhost_writefile ( LIBSSH2_KNOWNHOSTS * hosts , const char * filename , int type )
```

libssh2_knownhost_writefile()

Запишите пары хост+ключ в данный файл.

В настоящее время эта реализация знает только один 'type' (openssh), все остальные зарезервированы для использования в будущем.

libssh2_knownhost_writefile

Запишите пары хост+ключ в данный файл.

**Native result:** `int`.

**Фрагмент исходного примера:**

```c
/* read all hosts from here */
libssh2_knownhost_readfile(nh, "known_hosts",
                           LIBSSH2_KNOWNHOST_FILE_OPENSSH);

/* store all known hosts to here */
libssh2_knownhost_writefile(nh, "dumpfile",
                            LIBSSH2_KNOWNHOST_FILE_OPENSSH);

fingerprint = libssh2_session_hostkey(session, &len, &type);
if(fingerprint) {
    struct libssh2_knownhost *host;
    int check = libssh2_knownhost_checkp(nh, hostname, 22,
                                         fingerprint, len,
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Собственный SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды и пути задаются исходником и argv.

**Форма вызова:**

```lm2
net\ssh\libssh2\knownhost_writefile(hosts := input_hosts; filename := input_filename; type := input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [knownhost.c:1194](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/knownhost.c#L1194) · [libssh2.h:1306](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1306) · [libssh2.h:1316](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1316) · [ssh2_exec.c:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/ssh2_exec.c#L172)


<a id="method-capi_959f615e4685c70b"></a>
## `libssh2_knownhost_writeline`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `hosts` | `LIBSSH2_KNOWNHOSTS *` | Параметр исходного C-объявления. |
| `known` | `struct libssh2_knownhost *` | Параметр исходного C-объявления. |
| `buffer` | `char *` | Параметр исходного C-объявления. |
| `buflen` | `size_t` | Параметр исходного C-объявления. |
| `outlen` | `size_t *` | Параметр исходного C-объявления. |
| `type` | `int` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_knownhost_writeline ( LIBSSH2_KNOWNHOSTS * hosts , struct libssh2_knownhost * known , char * buffer , size_t buflen , size_t * outlen , int type )
```

libssh2_knownhost_writeline()

Попросите libssh2 преобразовать известный хост в выходную строку для хранения.

Обратите внимание, что эта function возвращает LIBSSH2_ERROR_BUFFER_TOO_SMALL, если данный output buffer слишком мал для хранения желаемого вывода.

В настоящее время эта реализация знает только один 'type' (openssh), все остальные зарезервированы для использования в будущем.

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\knownhost_writeline(hosts := input_hosts; known := input_known; buffer := input_buffer; buflen := input_buflen; outlen := input_outlen; type := input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libssh2.h:1287](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1287) · [libssh2.h:1300](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1300)


<a id="method-capi_11a50de4e7a9fece"></a>
## `libssh2_poll`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fds` | `LIBSSH2_POLLFD *` | Параметр исходного C-объявления. |
| `nfds` | `unsigned int` | Параметр исходного C-объявления. |
| `timeout` | `long` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_poll ( LIBSSH2_POLLFD * fds , unsigned int nfds , long timeout )
```

libssh2_poll

Опрос socket, каналов и прослушивателей на предмет активности

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\poll(fds := input_fds; nfds := input_nfds; timeout := input_timeout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [session.c:1590](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1590) · [libssh2.h:820](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L820)


<a id="method-capi_ced40319b1b973c0"></a>
## `libssh2_poll_channel_read`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Параметр исходного C-объявления. |
| `extended` | `int` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_poll_channel_read ( LIBSSH2_CHANNEL * channel , int extended )
```

libssh2_poll_channel_read

Возвращает 0, если на канале не ожидаются данные, и не 0, если данные доступны.

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\poll_channel_read(channel := input_channel; extended := input_extended)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [session.c:1525](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1525) · [libssh2.h:948](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L948)


<a id="method-capi_c8fc0a4d736106dd"></a>
## `libssh2_publickey_add_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pkey` | `LIBSSH2_PUBLICKEY *` | Параметр исходного C-объявления. |
| `name` | `const unsigned char *` | Параметр исходного C-объявления. |
| `name_len` | `unsigned long` | Параметр исходного C-объявления. |
| `blob` | `const unsigned char *` | Параметр исходного C-объявления. |
| `blob_len` | `unsigned long` | Параметр исходного C-объявления. |
| `overwrite` | `char` | Параметр исходного C-объявления. |
| `num_attrs` | `unsigned long` | Параметр исходного C-объявления. |
| `attrs` | `const libssh2_publickey_attribute [ ]` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_publickey_add_ex ( LIBSSH2_PUBLICKEY * pkey , const unsigned char * name , unsigned long name_len , const unsigned char * blob , unsigned long blob_len , char overwrite , unsigned long num_attrs , const libssh2_publickey_attribute attrs [ ] )
```

libssh2_publickey_add_ex

Добавить новую запись public key

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\publickey_add_ex(pkey := input_pkey; name := input_name; name_len := input_name_len; blob := input_blob; blob_len := input_blob_len; overwrite := input_overwrite; num_attrs := input_num_attrs; attrs := input_attrs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [publickey.c:583](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/publickey.c#L583) · [libssh2_publickey.h:90](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_publickey.h#L90)


<a id="method-capi_46bcbc15085bfab4"></a>
## `libssh2_publickey_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API LIBSSH2_PUBLICKEY * libssh2_publickey_init ( LIBSSH2_SESSION * session )
```

Подсистема открытых ключей

libssh2_publickey_init

Запуск подсистемы открытых ключей

**Native result:** `LIBSSH2_PUBLICKEY *`.

**Форма вызова:**

```lm2
net\ssh\libssh2\publickey_init(session := input_session)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [publickey.c:566](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/publickey.c#L566) · [libssh2_publickey.h:85](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_publickey.h#L85) · [libssh2_publickey.h:87](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_publickey.h#L87)


<a id="method-capi_b5dba35622047202"></a>
## `libssh2_publickey_list_fetch`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pkey` | `LIBSSH2_PUBLICKEY *` | Параметр исходного C-объявления. |
| `num_keys` | `unsigned long *` | Параметр исходного C-объявления. |
| `pkey_list` | `libssh2_publickey_list * *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_publickey_list_fetch ( LIBSSH2_PUBLICKEY * pkey , unsigned long * num_keys , libssh2_publickey_list * * pkey_list )
```

libssh2_publickey_list_fetch Получить список поддерживаемых public key с сервера.

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\publickey_list_fetch(pkey := input_pkey; num_keys := input_num_keys; pkey_list := input_pkey_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [publickey.c:818](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/publickey.c#L818) · [libssh2_publickey.h:115](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_publickey.h#L115)


<a id="method-capi_12c83ff6bd789d63"></a>
## `libssh2_publickey_list_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pkey` | `LIBSSH2_PUBLICKEY *` | Параметр исходного C-объявления. |
| `pkey_list` | `libssh2_publickey_list *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API void libssh2_publickey_list_free ( LIBSSH2_PUBLICKEY * pkey , libssh2_publickey_list * pkey_list )
```

libssh2_publickey_list_free Освободить ранее полученный список public key.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\ssh\libssh2\publickey_list_free(pkey := input_pkey; pkey_list := input_pkey_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [publickey.c:1218](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/publickey.c#L1218) · [libssh2_publickey.h:119](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_publickey.h#L119)


<a id="method-capi_787cf16e0a8d3973"></a>
## `libssh2_publickey_remove_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pkey` | `LIBSSH2_PUBLICKEY *` | Параметр исходного C-объявления. |
| `name` | `const unsigned char *` | Параметр исходного C-объявления. |
| `name_len` | `unsigned long` | Параметр исходного C-объявления. |
| `blob` | `const unsigned char *` | Параметр исходного C-объявления. |
| `blob_len` | `unsigned long` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_publickey_remove_ex ( LIBSSH2_PUBLICKEY * pkey , const unsigned char * name , unsigned long name_len , const unsigned char * blob , unsigned long blob_len )
```

libssh2_publickey_remove_ex Удалите существующий открытый ключ, чтобы с его помощью больше нельзя было выполнять аутентификацию.

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\publickey_remove_ex(pkey := input_pkey; name := input_name; name_len := input_name_len; blob := input_blob; blob_len := input_blob_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [publickey.c:732](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/publickey.c#L732) · [libssh2_publickey.h:104](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_publickey.h#L104)


<a id="method-capi_4a312f4dbe0b3300"></a>
## `libssh2_publickey_shutdown`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pkey` | `LIBSSH2_PUBLICKEY *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_publickey_shutdown ( LIBSSH2_PUBLICKEY * pkey )
```

libssh2_publickey_shutdown Завершите работу подсистемы открытых ключей.

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\publickey_shutdown(pkey := input_pkey)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [publickey.c:1244](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/publickey.c#L1244) · [libssh2_publickey.h:122](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_publickey.h#L122)


<a id="method-capi_f28f18025ebd8d5b"></a>
## `libssh2_scp_recv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |
| `path` | `const char *` | Параметр исходного C-объявления. |
| `sb` | `struct stat *` | Параметр исходного C-объявления. |

```c
LIBSSH2_DEPRECATED ( 1.7 . 0 , "Use libssh2_scp_recv2()" ) LIBSSH2_API LIBSSH2_CHANNEL * libssh2_scp_recv ( LIBSSH2_SESSION * session , const char * path , struct stat * sb )
```

libssh2_scp_recv

устарел

Откройте канал и запросите удаленный файл через SCP.  При этом принимаются файлы размером более 2 GB, , но невозможно сообщить правильный размер на платформах, где member st_size структуры stat ограничен 2 GB (e.g. окна).

**Native result:** `( 1.7 . 0 , "Use libssh2_scp_recv2()" ) LIBSSH2_CHANNEL *`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

Источник: [scp.c:796](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/scp.c#L796) · [libssh2.h:1051](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1051)


<a id="method-capi_10b582d6f0c5d488"></a>
## `libssh2_scp_recv2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |
| `path` | `const char *` | Параметр исходного C-объявления. |
| `sb` | `libssh2_struct_stat *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API LIBSSH2_CHANNEL * libssh2_scp_recv2 ( LIBSSH2_SESSION * session , const char * path , libssh2_struct_stat * sb )
```

Используйте libssh2_scp_recv2() для поддержки больших (> 2 ГБ) файлов в Windows.

libssh2_scp_recv2

Откройте канал и запросите удаленный файл через SCP.  Это поддерживает файлы размером > 2 ГБ на платформах, которые это поддерживают.

**Native result:** `LIBSSH2_CHANNEL *`.

**Форма вызова:**

```lm2
net\ssh\libssh2\scp_recv2(session := input_session; path := input_path; sb := input_sb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [scp.c:834](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/scp.c#L834) · [libssh2.h:1055](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1055) · [libssh2.h:1056](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1056)


<a id="method-capi_f7c5ff43bfaa6a6e"></a>
## `libssh2_scp_send64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |
| `path` | `const char *` | Параметр исходного C-объявления. |
| `mode` | `int` | Параметр исходного C-объявления. |
| `size` | `libssh2_int64_t` | Параметр исходного C-объявления. |
| `mtime` | `time_t` | Параметр исходного C-объявления. |
| `atime` | `time_t` | Параметр исходного C-объявления. |

```c
LIBSSH2_API LIBSSH2_CHANNEL * libssh2_scp_send64 ( LIBSSH2_SESSION * session , const char * path , int mode , libssh2_int64_t size , time_t mtime , time_t atime )
```

libssh2_scp_send64

Отправьте файл с помощью SCP.

**Native result:** `LIBSSH2_CHANNEL *`.

**Форма вызова:**

```lm2
net\ssh\libssh2\scp_send64(session := input_session; path := input_path; mode := input_mode; size := input_size; mtime := input_mtime; atime := input_atime)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [scp.c:1172](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/scp.c#L1172) · [libssh2.h:1064](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1064)


<a id="method-capi_bdd56adb547cf008"></a>
## `libssh2_scp_send_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |
| `path` | `const char *` | Параметр исходного C-объявления. |
| `mode` | `int` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |
| `mtime` | `long` | Параметр исходного C-объявления. |
| `atime` | `long` | Параметр исходного C-объявления. |

```c
LIBSSH2_API LIBSSH2_CHANNEL * libssh2_scp_send_ex ( LIBSSH2_SESSION * session , const char * path , int mode , size_t size , long mtime , long atime )
```

libssh2_scp_send_ex

Отправьте файл, используя SCP. Старый API.

**Native result:** `LIBSSH2_CHANNEL *`.

**Форма вызова:**

```lm2
net\ssh\libssh2\scp_send_ex(session := input_session; path := input_path; mode := input_mode; size := input_size; mtime := input_mtime; atime := input_atime)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [scp.c:1156](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/scp.c#L1156) · [libssh2.h:1059](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1059)


<a id="method-capi_47aa38ff0fa10c0f"></a>
## `libssh2_session_abstract`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API void * * libssh2_session_abstract ( LIBSSH2_SESSION * session )
```

libssh2_session_abstract Получить pointer на абстрактное свойство.

**Native result:** `void * *`.

**Форма вызова:**

```lm2
net\ssh\libssh2\session_abstract(session := input_session)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [session.c:1323](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1323) · [libssh2.h:651](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L651)


<a id="method-capi_6e6338cbe1ee54d4"></a>
## `libssh2_session_banner_get`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API const char * libssh2_session_banner_get ( LIBSSH2_SESSION * session )
```

libssh2_session_banner_get Получить удаленный баннер (string сервера ID)

**Native result:** `const char *`.

**Форма вызова:**

```lm2
net\ssh\libssh2\session_banner_get(session := input_session)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [session.c:1943](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1943) · [libssh2.h:706](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L706)


<a id="method-capi_d49326b6895bfa61"></a>
## `libssh2_session_banner_set`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |
| `banner` | `const char *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_session_banner_set ( LIBSSH2_SESSION * session , const char * banner )
```

libssh2_session_banner_set Установите локальный баннер, который будет использоваться при подтверждении связи с сервером.

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\session_banner_set(session := input_session; banner := input_banner)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [session.c:386](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L386) · [libssh2.h:662](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L662)


<a id="method-capi_155648a6f97585a5"></a>
## `libssh2_session_block_directions`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_session_block_directions ( LIBSSH2_SESSION * session )
```

libssh2_session_block_directions

Получить заблокированное направление, когда function возвращает LIBSSH2_ERROR_EAGAIN. Возвращает LIBSSH2_SOCKET_BLOCK_INBOUND, если Recv() заблокирован, или LIBSSH2_SOCKET_BLOCK_OUTBOUND, если send() заблокирован.

**Native result:** `int`.

**Фрагмент исходного примера:**

```c
#if defined(__GNUC__)
#pragma GCC diagnostic pop
#endif

    /* now make sure we wait in the correct direction */
    dir = libssh2_session_block_directions(session);

    if(dir & LIBSSH2_SESSION_BLOCK_INBOUND)
        readfd = &fd;

    if(dir & LIBSSH2_SESSION_BLOCK_OUTBOUND)
        writefd = &fd;

```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Собственный SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды и пути задаются исходником и argv.

**Форма вызова:**

```lm2
net\ssh\libssh2\session_block_directions(session := input_session)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [session.c:1930](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1930) · [libssh2.h:702](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L702) · [sftp_nonblock.c:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/sftp_nonblock.c#L78)


<a id="method-capi_d434939f4decbffd"></a>
## `libssh2_session_callback_set`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |
| `cbtype` | `int` | Параметр исходного C-объявления. |
| `callback` | `void *` | Параметр исходного C-объявления. |

```c
LIBSSH2_DEPRECATED ( 1.11 . 1 , "Use libssh2_session_callback_set2()" ) LIBSSH2_API void * libssh2_session_callback_set ( LIBSSH2_SESSION * session , int cbtype , void * callback )
```

'приведение type': от pointer function к pointer данных

**Native result:** `( 1.11 . 1 , "Use libssh2_session_callback_set2()" ) void *`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

Источник: [session.c:569](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L569) · [libssh2.h:660](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L660)


<a id="method-capi_41d2708655d39350"></a>
## `libssh2_session_callback_set2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |
| `cbtype` | `int` | Параметр исходного C-объявления. |
| `callback` | `libssh2_cb_generic *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API libssh2_cb_generic * libssh2_session_callback_set2 ( LIBSSH2_SESSION * session , int cbtype , libssh2_cb_generic * callback )
```

libssh2_session_callback_set2

Установить (или сбросить) callback. Возвращает предыдущий адрес.

**Native result:** `libssh2_cb_generic *`.

**Форма вызова:**

```lm2
net\ssh\libssh2\session_callback_set2(session := input_session; cbtype := input_cbtype; callback := input_callback)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [session.c:485](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L485) · [libssh2.h:656](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L656)


<a id="method-capi_b2a6c5a7294a0702"></a>
## `libssh2_session_disconnect_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |
| `reason` | `int` | Параметр исходного C-объявления. |
| `description` | `const char *` | Параметр исходного C-объявления. |
| `lang` | `const char *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_session_disconnect_ex ( LIBSSH2_SESSION * session , int reason , const char * description , const char * lang )
```

libssh2_session_disconnect_ex

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\session_disconnect_ex(session := input_session; reason := input_reason; description := input_description; lang := input_lang)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [session.c:1240](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1240) · [libssh2.h:674](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L674)


<a id="method-capi_b1ea56fab3b87cda"></a>
## `libssh2_session_flag`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |
| `flag` | `int` | Параметр исходного C-объявления. |
| `value` | `int` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_session_flag ( LIBSSH2_SESSION * session , int flag , int value )
```

libssh2_session_flag

Установить/получить flag сеанса

Вернуть error code.

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\session_flag(session := input_session; flag := input_flag; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [session.c:1414](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1414) · [libssh2.h:704](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L704)


<a id="method-capi_b648ae195fcbd073"></a>
## `libssh2_session_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_session_free ( LIBSSH2_SESSION * session )
```

libssh2_session_free

Освобождает memory, выделенную для сеанса. Также закрывает и освобождает все каналы, подключенные к этому сеансу.

**Native result:** `int`.

**Фрагмент исходного примера:**

```c

shutdown:

    if(session) {
        libssh2_session_disconnect(session, "Normal Shutdown");
        libssh2_session_free(session);
    }

    if(sock != LIBSSH2_INVALID_SOCKET) {
        shutdown(sock, 2);
        LIBSSH2_SOCKET_CLOSE(sock);
    }

```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Собственный SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды и пути задаются исходником и argv.

**Форма вызова:**

```lm2
net\ssh\libssh2\session_free(session := input_session)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [session.c:1169](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1169) · [libssh2.h:682](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L682) · [sftp.c:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/sftp.c#L292)


<a id="method-capi_a6a231b558cfc21e"></a>
## `libssh2_session_get_blocking`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_session_get_blocking ( LIBSSH2_SESSION * session )
```

libssh2_session_get_blocking

Возвращает режим блокировки сеанса вкл. или выкл.

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\session_get_blocking(session := input_session)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [session.c:1469](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1469) · [libssh2.h:990](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L990)


<a id="method-capi_4b844768fb82112d"></a>
## `libssh2_session_get_read_timeout`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API long libssh2_session_get_read_timeout ( LIBSSH2_SESSION * session )
```

libssh2_session_get_read_timeout

Возвращает timeout сеанса. По умолчанию — 60 секунд.

**Native result:** `long`.

**Форма вызова:**

```lm2
net\ssh\libssh2\session_get_read_timeout(session := input_session)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [session.c:1515](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1515) · [libssh2.h:1001](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1001)


<a id="method-capi_9804452fd85ac2ba"></a>
## `libssh2_session_get_timeout`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API long libssh2_session_get_timeout ( LIBSSH2_SESSION * session )
```

libssh2_session_get_timeout

Возвращает timeout сеанса или 0, если отключено.

**Native result:** `long`.

**Форма вызова:**

```lm2
net\ssh\libssh2\session_get_timeout(session := input_session)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [session.c:1491](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1491) · [libssh2.h:997](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L997)


<a id="method-capi_0f77e79cdd32c328"></a>
## `libssh2_session_handshake`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |
| `sock` | `libssh2_socket_t` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_session_handshake ( LIBSSH2_SESSION * session , libssh2_socket_t sock )
```

libssh2_session_handshake

**Результат:** 0 в случае успеха или ненулевое значение в случае неудачи.

**Фрагмент исходного примера:**

```c
libssh2_session_set_blocking(session, 1);

/* ... start it up. This will trade welcome banners, exchange keys,
 * and setup crypto, compression, and MAC layers
 */
rc = libssh2_session_handshake(session, sock);
if(rc) {
    fprintf(stderr, "Failure establishing SSH session: %d\n", rc);
    goto shutdown;
}

/* At this point we have not yet authenticated.  The first thing to do
 * is check the hostkey's fingerprint against our known hosts Your app
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Собственный SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды и пути задаются исходником и argv.

**Форма вызова:**

```lm2
net\ssh\libssh2\session_handshake(session := input_session; sock := input_sock)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [session.c:865](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L865) · [libssh2.h:672](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L672) · [sftp.c:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/sftp.c#L167)


<a id="method-capi_1ca62bf4663872fe"></a>
## `libssh2_session_hostkey`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |
| `len` | `size_t *` | Параметр исходного C-объявления. |
| `type` | `int *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API const char * libssh2_session_hostkey ( LIBSSH2_SESSION * session , size_t * len , int * type )
```

libssh2_session_hostkey

Возвращает ключ и длину сервера.

**Native result:** `const char *`.

**Фрагмент исходного примера:**

```c

/* store all known hosts to here */
libssh2_knownhost_writefile(nh, "dumpfile",
                            LIBSSH2_KNOWNHOST_FILE_OPENSSH);

fingerprint = libssh2_session_hostkey(session, &len, &type);
if(fingerprint) {
    struct libssh2_knownhost *host;
    int check = libssh2_knownhost_checkp(nh, hostname, 22,
                                         fingerprint, len,
                                         LIBSSH2_KNOWNHOST_TYPE_PLAIN|
                                         LIBSSH2_KNOWNHOST_KEYENC_RAW,
                                         &host);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Собственный SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды и пути задаются исходником и argv.

**Форма вызова:**

```lm2
net\ssh\libssh2\session_hostkey(session := input_session; len := input_len; type := input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [hostkey.c:1472](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/hostkey.c#L1472) · [libssh2.h:687](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L687) · [ssh2_exec.c:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/ssh2_exec.c#L175)


<a id="method-capi_1db83bfcf9a7d16e"></a>
## `libssh2_session_init_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `abstract` | `LIBSSH2_ALLOC_FUNC ( ( * ) )` | Параметр исходного C-объявления. |
| `my_free` | `LIBSSH2_FREE_FUNC ( ( * ) )` | Параметр исходного C-объявления. |
| `my_realloc` | `LIBSSH2_REALLOC_FUNC ( ( * ) )` | Параметр исходного C-объявления. |
| `abstract` | `void *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API LIBSSH2_SESSION * libssh2_session_init_ex ( LIBSSH2_ALLOC_FUNC ( ( * my_alloc ) ) , LIBSSH2_FREE_FUNC ( ( * my_free ) ) , LIBSSH2_REALLOC_FUNC ( ( * my_realloc ) ) , void * abstract )
```

Сеанс API

libssh2_session_init_ex

Выделите и инициализируйте structure сеанса libssh2. Разрешает callback malloc в случае, если у вызывающей программы есть собственный менеджер memory. Допустимо (но не рекомендуется) определять некоторые, но не все callback malloc. Дополнительное значение pointer может быть дополнительно передано для отправки в callback (чтобы они знали, кто запрашивает).

**Native result:** `LIBSSH2_SESSION *`.

**Форма вызова:** argument my_alloc: составное объявление C необходимо уточнить по исходникам; argument my_free: составное объявление C необходимо уточнить по исходникам; argument my_realloc: составное объявление C необходимо уточнить по исходникам

Источник: [session.c:432](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L432) · [libssh2.h:644](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L644) · [libssh2.h:646](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L646)


<a id="method-capi_3ec512da8f82916d"></a>
## `libssh2_session_last_errno`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_session_last_errno ( LIBSSH2_SESSION * session )
```

libssh2_session_last_errno

Возвращает error code

**Native result:** `int`.

**Фрагмент исходного примера:**

```c
fprintf(stderr, "libssh2_sftp_init().\n");
do {
    sftp_session = libssh2_sftp_init(session);

    if(!sftp_session) {
        if(libssh2_session_last_errno(session) == LIBSSH2_ERROR_EAGAIN) {
            fprintf(stderr, "non-blocking init\n");
            waitsocket(sock, session); /* now we wait */
        }
        else {
            fprintf(stderr, "Unable to init SFTP session\n");
            goto shutdown;
        }
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Собственный SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды и пути задаются исходником и argv.

**Форма вызова:**

```lm2
net\ssh\libssh2\session_last_errno(session := input_session)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [session.c:1387](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1387) · [libssh2.h:698](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L698) · [sftp_nonblock.c:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/sftp_nonblock.c#L225)


<a id="method-capi_0ce0e800cd9a0091"></a>
## `libssh2_session_last_error`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |
| `errmsg` | `char * *` | Параметр исходного C-объявления. |
| `errmsg_len` | `int *` | Параметр исходного C-объявления. |
| `want_buf` | `int` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_session_last_error ( LIBSSH2_SESSION * session , char * * errmsg , int * errmsg_len , int want_buf )
```

libssh2_session_last_error

Возвращает error code и заполняет string ошибки в errmsg. Если want_buf не равно нулю, то string, помещенная в errmsg, должна быть освобождена вызывающей программой. В противном случае предполагается, что он принадлежит libssh2.

**Native result:** `int`.

**Фрагмент исходного примера:**

```c

/* Exec non-blocking on the remote host */
do {
    channel = libssh2_channel_open_session(session);
    if(channel ||
       libssh2_session_last_error(session, NULL, NULL, 0) !=
       LIBSSH2_ERROR_EAGAIN)
        break;
    waitsocket(sock, session);
} while(1);
if(!channel) {
    fprintf(stderr, "Error\n");
    exit(1);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Собственный SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды и пути задаются исходником и argv.

**Форма вызова:**

```lm2
net\ssh\libssh2\session_last_error(session := input_session; errmsg := input_errmsg; errmsg_len := input_errmsg_len; want_buf := input_want_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [session.c:1332](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1332) · [libssh2.h:695](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L695) · [ssh2_exec.c:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/ssh2_exec.c#L228)


<a id="method-capi_719b0229e833d928"></a>
## `libssh2_session_method_pref`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |
| `method_type` | `int` | Параметр исходного C-объявления. |
| `prefs` | `const char *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_session_method_pref ( LIBSSH2_SESSION * session , int method_type , const char * prefs )
```

libssh2_session_method_pref Установить предпочтительный method

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\session_method_pref(session := input_session; method_type := input_method_type; prefs := input_prefs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kex.c:4188](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/kex.c#L4188) · [libssh2.h:690](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L690)


<a id="method-capi_acda8a99e838a70d"></a>
## `libssh2_session_methods`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |
| `method_type` | `int` | Параметр исходного C-объявления. |

```c
LIBSSH2_API const char * libssh2_session_methods ( LIBSSH2_SESSION * session , int method_type )
```

libssh2_session_methods

Вернуть текущие активные method для method_type.

примечание: в настоящее время lang_cs и lang_sc всегда имеют пустую string независимо от фактического согласования. string не должны освобождаться.

**Native result:** `const char *`.

**Форма вызова:**

```lm2
net\ssh\libssh2\session_methods(session := input_session; method_type := input_method_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [session.c:1256](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1256) · [libssh2.h:693](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L693)


<a id="method-capi_dec40dc1cf20fe86"></a>
## `libssh2_session_set_blocking`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |
| `blocking` | `int` | Параметр исходного C-объявления. |

```c
LIBSSH2_API void libssh2_session_set_blocking ( LIBSSH2_SESSION * session , int blocking )
```

libssh2_session_set_blocking

Включите или выключите режим блокировки канала, аналогично команде socket fcntl(fd, F_SETFL, O_NONBLOCK); type).

**Native result:** `void`.

**Фрагмент исходного примера:**

```c
    fprintf(stderr, "Could not initialize SSH session.\n");
    goto shutdown;
}

/* Since we have set non-blocking, tell libssh2 we are blocking */
libssh2_session_set_blocking(session, 1);

/* ... start it up. This will trade welcome banners, exchange keys,
 * and setup crypto, compression, and MAC layers
 */
rc = libssh2_session_handshake(session, sock);
if(rc) {
    fprintf(stderr, "Failure establishing SSH session: %d\n", rc);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Собственный SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды и пути задаются исходником и argv.

**Форма вызова:**

```lm2
net\ssh\libssh2\session_set_blocking(session := input_session; blocking := input_blocking)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [session.c:1458](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1458) · [libssh2.h:988](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L988) · [sftp.c:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/sftp.c#L162)


<a id="method-capi_08db38349e9ff476"></a>
## `libssh2_session_set_last_error`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |
| `errcode` | `int` | Параметр исходного C-объявления. |
| `errmsg` | `const char *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_session_set_last_error ( LIBSSH2_SESSION * session , int errcode , const char * errmsg )
```

libssh2_session_set_last_error

Устанавливает внутренний error code для сеанса.

Эта function доступна специально для использования оболочками языка высокого уровня (например, Python или Perl), которые могут расширять возможности библиотеки, по-прежнему полагаясь на ее механизм сообщения об ошибках.

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\session_set_last_error(session := input_session; errcode := input_errcode; errmsg := input_errmsg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [session.c:1397](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1397) · [libssh2.h:699](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L699)


<a id="method-capi_206ddc39c1b4d003"></a>
## `libssh2_session_set_read_timeout`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |
| `timeout` | `long` | Параметр исходного C-объявления. |

```c
LIBSSH2_API void libssh2_session_set_read_timeout ( LIBSSH2_SESSION * session , long timeout )
```

libssh2_session_set_read_timeout

Установите timeout сеанса (в секундах) при чтении packet или 0, чтобы использовать значение по умолчанию 60 секунд.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\ssh\libssh2\session_set_read_timeout(session := input_session; timeout := input_timeout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [session.c:1501](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1501) · [libssh2.h:999](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L999)


<a id="method-capi_3c73ef10426fa31a"></a>
## `libssh2_session_set_timeout`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |
| `timeout` | `long` | Параметр исходного C-объявления. |

```c
LIBSSH2_API void libssh2_session_set_timeout ( LIBSSH2_SESSION * session , long timeout )
```

libssh2_session_set_timeout

Установите timeout сеанса (в мсек) для режима блокировки или 0 для отключения timeout.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\ssh\libssh2\session_set_timeout(session := input_session; timeout := input_timeout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [session.c:1480](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1480) · [libssh2.h:995](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L995)


<a id="method-capi_2e7e2cc2bee2615a"></a>
## `libssh2_session_startup`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |
| `sock` | `int` | Параметр исходного C-объявления. |

```c
LIBSSH2_DEPRECATED ( 1.2 . 8 , "Use libssh2_session_handshake()" ) LIBSSH2_API int libssh2_session_startup ( LIBSSH2_SESSION * session , int sock )
```

libssh2_session_startup

устарел. Вместо этого используйте libssh2_session_handshake()! Эта function недостаточно портативна.

**Результат:** 0 в случае успеха или ненулевое значение в случае неудачи.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

Источник: [session.c:884](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L884) · [libssh2.h:670](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L670)


<a id="method-capi_cfa87105ea531c6e"></a>
## `libssh2_session_supported_algs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |
| `method_type` | `int` | Параметр исходного C-объявления. |
| `algs` | `const char * * *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_session_supported_algs ( LIBSSH2_SESSION * session , int method_type , const char * * * algs )
```

libssh2_session_supported_algs()

Заполняет алгоритмы списком поддерживаемых акриптографических алгоритмов. Возвращает неотрицательное число (количество поддерживаемых алгоритмов) в случае успеха или отрицательное число (error code) в случае неудачи.

примечание: в случае успеха алгоритмы должны быть освобождены (путем вызова libssh2_free), когда они больше не нужны.

libssh2_session_supported_algs возвращает количество возвращенных алгоритмов (положительное число) в случае успеха и отрицательное число в случае неудачи.

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\session_supported_algs(session := input_session; method_type := input_method_type; algs := input_algs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kex.c:4325](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/kex.c#L4325) · [libssh2.h:630](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L630) · [libssh2.h:640](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L640)


<a id="method-capi_e16496f5ee64722b"></a>
## `libssh2_sftp_close_handle`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `handle` | `LIBSSH2_SFTP_HANDLE *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_sftp_close_handle ( LIBSSH2_SFTP_HANDLE * handle )
```

libssh2_sftp_close_handle

Закрыть handle файла или каталога. Также освобождает ресурс handle и отключает его от structure SFTP.

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\sftp_close_handle(handle := input_handle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sftp.c:2760](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L2760) · [libssh2_sftp.h:271](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L271)


<a id="method-capi_bcd4fd3e5b3d0d83"></a>
## `libssh2_sftp_fstat_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `handle` | `LIBSSH2_SFTP_HANDLE *` | Параметр исходного C-объявления. |
| `attrs` | `LIBSSH2_SFTP_ATTRIBUTES *` | Параметр исходного C-объявления. |
| `setstat` | `int` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_sftp_fstat_ex ( LIBSSH2_SFTP_HANDLE * handle , LIBSSH2_SFTP_ATTRIBUTES * attrs , int setstat )
```

libssh2_sftp_fstat_ex Получить или установить статистику файла

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\sftp_fstat_ex(handle := input_handle; attrs := input_attrs; setstat := input_setstat)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sftp.c:2523](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L2523) · [libssh2_sftp.h:283](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L283)


<a id="method-capi_4271df1d8bf7937a"></a>
## `libssh2_sftp_fstatvfs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `handle` | `LIBSSH2_SFTP_HANDLE *` | Параметр исходного C-объявления. |
| `st` | `LIBSSH2_SFTP_STATVFS *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_sftp_fstatvfs ( LIBSSH2_SFTP_HANDLE * handle , LIBSSH2_SFTP_STATVFS * st )
```

libssh2_sftp_fstatvfs Получить пространство файловой системы и использование индексного дескриптора (требуется поддержка fstatvfs@openssh.com на сервере)

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\sftp_fstatvfs(handle := input_handle; st := input_st)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sftp.c:3272](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L3272) · [libssh2_sftp.h:321](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L321)


<a id="method-capi_e5b955b2b6204c5a"></a>
## `libssh2_sftp_fsync`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `handle` | `LIBSSH2_SFTP_HANDLE *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_sftp_fsync ( LIBSSH2_SFTP_HANDLE * handle )
```

libssh2_sftp_fsync Зафиксировать данные handle на диске.

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\sftp_fsync(handle := input_handle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sftp.c:2399](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L2399) · [libssh2_sftp.h:269](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L269)


<a id="method-capi_1f9eb3e647267e4f"></a>
## `libssh2_sftp_get_channel`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sftp` | `LIBSSH2_SFTP *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API LIBSSH2_CHANNEL * libssh2_sftp_get_channel ( LIBSSH2_SFTP * sftp )
```

libssh2_sftp_get_channel Верните канал sftp, тогда вызывающий абонент сможет управлять поведением канала.

**Native result:** `LIBSSH2_CHANNEL *`.

**Форма вызова:**

```lm2
net\ssh\libssh2\sftp_get_channel(sftp := input_sftp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sftp.c:3964](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L3964) · [libssh2_sftp.h:226](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L226)


<a id="method-capi_dcb0478dd26d6763"></a>
## `libssh2_sftp_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API LIBSSH2_SFTP * libssh2_sftp_init ( LIBSSH2_SESSION * session )
```

SFTP API

libssh2_sftp_init Запуск сеанса SFTP

**Native result:** `LIBSSH2_SFTP *`.

**Фрагмент исходного примера:**

```c
        goto shutdown;
    }
}

fprintf(stderr, "libssh2_sftp_init().\n");
sftp_session = libssh2_sftp_init(session);

if(!sftp_session) {
    fprintf(stderr, "Unable to init SFTP session\n");
    goto shutdown;
}

fprintf(stderr, "libssh2_sftp_open().\n");
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Собственный SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды и пути задаются исходником и argv.

**Форма вызова:**

```lm2
net\ssh\libssh2\sftp_init(session := input_session)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sftp.c:1031](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L1031) · [libssh2_sftp.h:222](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L222) · [libssh2_sftp.h:223](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L223) · [sftp.c:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/sftp.c#L252)


<a id="method-capi_2179e8f3ca5e952b"></a>
## `libssh2_sftp_last_error`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sftp` | `LIBSSH2_SFTP *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API unsigned long libssh2_sftp_last_error ( LIBSSH2_SFTP * sftp )
```

libssh2_sftp_last_error Возвращает последний error code, о котором сообщил SFTP.

**Native result:** `unsigned long`.

**Фрагмент исходного примера:**

```c
/* Request a file via SFTP */
sftp_handle = libssh2_sftp_open(sftp_session, sftppath,
                                LIBSSH2_FXF_READ, 0);
if(!sftp_handle) {
    fprintf(stderr, "Unable to open file with SFTP: %ld\n",
            libssh2_sftp_last_error(sftp_session));
    goto shutdown;
}

fprintf(stderr, "libssh2_sftp_open() is done, now receive data.\n");
do {
    char mem[1024];
    ssize_t nread;
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Собственный SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды и пути задаются исходником и argv.

**Форма вызова:**

```lm2
net\ssh\libssh2\sftp_last_error(sftp := input_sftp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sftp.c:3952](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L3952) · [libssh2_sftp.h:225](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L225) · [sftp.c:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/sftp.c#L265)


<a id="method-capi_4b193c5b48d3f857"></a>
## `libssh2_sftp_mkdir_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sftp` | `LIBSSH2_SFTP *` | Параметр исходного C-объявления. |
| `path` | `const char *` | Параметр исходного C-объявления. |
| `path_len` | `unsigned int` | Параметр исходного C-объявления. |
| `mode` | `long` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_sftp_mkdir_ex ( LIBSSH2_SFTP * sftp , const char * path , unsigned int path_len , long mode )
```

libssh2_sftp_mkdir_ex Создайте каталог SFTP.

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\sftp_mkdir_ex(sftp := input_sftp; path := input_path; path_len := input_path_len; mode := input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sftp.c:3528](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L3528) · [libssh2_sftp.h:329](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L329)


<a id="method-capi_447cc4fe1e29752f"></a>
## `libssh2_sftp_open_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sftp` | `LIBSSH2_SFTP *` | Параметр исходного C-объявления. |
| `filename` | `const char *` | Параметр исходного C-объявления. |
| `filename_len` | `unsigned int` | Параметр исходного C-объявления. |
| `flags` | `unsigned long` | Параметр исходного C-объявления. |
| `mode` | `long` | Параметр исходного C-объявления. |
| `open_type` | `int` | Параметр исходного C-объявления. |

```c
LIBSSH2_API LIBSSH2_SFTP_HANDLE * libssh2_sftp_open_ex ( LIBSSH2_SFTP * sftp , const char * filename , unsigned int filename_len , unsigned long flags , long mode , int open_type )
```

Операции с файлами/каталогами

libssh2_sftp_open_ex

**Native result:** `LIBSSH2_SFTP_HANDLE *`.

**Форма вызова:**

```lm2
net\ssh\libssh2\sftp_open_ex(sftp := input_sftp; filename := input_filename; filename_len := input_filename_len; flags := input_flags; mode := input_mode; open_type := input_open_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sftp.c:1361](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L1361) · [libssh2_sftp.h:228](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L228) · [libssh2_sftp.h:230](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L230)


<a id="method-capi_85130bc48d4a9b2e"></a>
## `libssh2_sftp_open_ex_r`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sftp` | `LIBSSH2_SFTP *` | Параметр исходного C-объявления. |
| `filename` | `const char *` | Параметр исходного C-объявления. |
| `filename_len` | `size_t` | Параметр исходного C-объявления. |
| `flags` | `unsigned long` | Параметр исходного C-объявления. |
| `mode` | `long` | Параметр исходного C-объявления. |
| `open_type` | `int` | Параметр исходного C-объявления. |
| `attrs` | `LIBSSH2_SFTP_ATTRIBUTES *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API LIBSSH2_SFTP_HANDLE * libssh2_sftp_open_ex_r ( LIBSSH2_SFTP * sftp , const char * filename , size_t filename_len , unsigned long flags , long mode , int open_type , LIBSSH2_SFTP_ATTRIBUTES * attrs )
```

libssh2_sftp_open_ex_r

**Native result:** `LIBSSH2_SFTP_HANDLE *`.

**Форма вызова:**

```lm2
net\ssh\libssh2\sftp_open_ex_r(sftp := input_sftp; filename := input_filename; filename_len := input_filename_len; flags := input_flags; mode := input_mode; open_type := input_open_type; attrs := input_attrs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sftp.c:1379](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L1379) · [libssh2_sftp.h:244](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L244)


<a id="method-capi_825dc0350b0b3808"></a>
## `libssh2_sftp_posix_rename_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sftp` | `LIBSSH2_SFTP *` | Параметр исходного C-объявления. |
| `source_filename` | `const char *` | Параметр исходного C-объявления. |
| `srouce_filename_len` | `size_t` | Параметр исходного C-объявления. |
| `dest_filename` | `const char *` | Параметр исходного C-объявления. |
| `dest_filename_len` | `size_t` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_sftp_posix_rename_ex ( LIBSSH2_SFTP * sftp , const char * source_filename , size_t srouce_filename_len , const char * dest_filename , size_t dest_filename_len )
```

libssh2_sftp_posix_rename_ex Переименуйте файл на удаленном сервере, используя расширение posix-rename@openssh.com.

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\sftp_posix_rename_ex(sftp := input_sftp; source_filename := input_source_filename; srouce_filename_len := input_srouce_filename_len; dest_filename := input_dest_filename; dest_filename_len := input_dest_filename_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sftp.c:3132](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L3132) · [libssh2_sftp.h:306](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L306)


<a id="method-capi_93a9ba4deae5aca9"></a>
## `libssh2_sftp_read`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `handle` | `LIBSSH2_SFTP_HANDLE *` | Параметр исходного C-объявления. |
| `buffer` | `char *` | Параметр исходного C-объявления. |
| `buffer_maxlen` | `size_t` | Параметр исходного C-объявления. |

```c
LIBSSH2_API ssize_t libssh2_sftp_read ( LIBSSH2_SFTP_HANDLE * handle , char * buffer , size_t buffer_maxlen )
```

libssh2_sftp_read Чтение из file handle SFTP.

**Native result:** `ssize_t`.

**Фрагмент исходного примера:**

```c
    char mem[1024];
    ssize_t nread;

    /* loop until we fail */
    fprintf(stderr, "libssh2_sftp_read().\n");
    nread = libssh2_sftp_read(sftp_handle, mem, sizeof(mem));
    if(nread > 0) {
        write(1, mem, (size_t)nread);
    }
    else {
        break;
    }
} while(1);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Собственный SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды и пути задаются исходником и argv.

**Форма вызова:**

```lm2
net\ssh\libssh2\sftp_read(handle := input_handle; buffer := input_buffer; buffer_maxlen := input_buffer_maxlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sftp.c:1793](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L1793) · [libssh2_sftp.h:255](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L255) · [sftp.c:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/sftp.c#L276)


<a id="method-capi_57278a8942ada1d9"></a>
## `libssh2_sftp_readdir_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `handle` | `LIBSSH2_SFTP_HANDLE *` | Параметр исходного C-объявления. |
| `buffer_maxlen` | `\ char *` | Параметр исходного C-объявления. |
| `longentry` | `size_t` | Параметр исходного C-объявления. |
| `longentry_maxlen` | `char *` | Параметр исходного C-объявления. |
| `attrs` | `size_t` | Параметр исходного C-объявления. |
| `attrs` | `LIBSSH2_SFTP_ATTRIBUTES *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_sftp_readdir_ex ( LIBSSH2_SFTP_HANDLE * handle , \ char * buffer , size_t buffer_maxlen , char * longentry , size_t longentry_maxlen , LIBSSH2_SFTP_ATTRIBUTES * attrs )
```

**Native result:** `int`.

**Форма вызова:** argument buffer: неподдерживаемый спецификатор type C

Источник: [libssh2_sftp.h:258](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L258)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0a968e5e684d38e2"></a>
## `libssh2_sftp_rename_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sftp` | `LIBSSH2_SFTP *` | Параметр исходного C-объявления. |
| `source_filename` | `const char *` | Параметр исходного C-объявления. |
| `srouce_filename_len` | `unsigned int` | Параметр исходного C-объявления. |
| `dest_filename` | `const char *` | Параметр исходного C-объявления. |
| `dest_filename_len` | `unsigned int` | Параметр исходного C-объявления. |
| `flags` | `long` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_sftp_rename_ex ( LIBSSH2_SFTP * sftp , const char * source_filename , unsigned int srouce_filename_len , const char * dest_filename , unsigned int dest_filename_len , long flags )
```

Разные операции

libssh2_sftp_rename_ex Переименование файла на удаленном сервере.

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\sftp_rename_ex(sftp := input_sftp; source_filename := input_source_filename; srouce_filename_len := input_srouce_filename_len; dest_filename := input_dest_filename; dest_filename_len := input_dest_filename_len; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sftp.c:3003](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L3003) · [libssh2_sftp.h:291](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L291) · [libssh2_sftp.h:292](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L292)


<a id="method-capi_4ad12504d74337fe"></a>
## `libssh2_sftp_rmdir_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sftp` | `LIBSSH2_SFTP *` | Параметр исходного C-объявления. |
| `path` | `const char *` | Параметр исходного C-объявления. |
| `path_len` | `unsigned int` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_sftp_rmdir_ex ( LIBSSH2_SFTP * sftp , const char * path , unsigned int path_len )
```

libssh2_sftp_rmdir_ex Удалить каталог

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\sftp_rmdir_ex(sftp := input_sftp; path := input_path; path_len := input_path_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sftp.c:3632](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L3632) · [libssh2_sftp.h:335](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L335)


<a id="method-capi_b6a32bd3b0c4746a"></a>
## `libssh2_sftp_seek`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `handle` | `LIBSSH2_SFTP_HANDLE *` | Параметр исходного C-объявления. |
| `offset` | `size_t` | Параметр исходного C-объявления. |

```c
LIBSSH2_API void libssh2_sftp_seek ( LIBSSH2_SFTP_HANDLE * handle , size_t offset )
```

libssh2_sftp_seek Установить pointer чтения/записи в произвольную позицию в файле.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\ssh\libssh2\sftp_seek(handle := input_handle; offset := input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sftp.c:2565](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L2565) · [libssh2_sftp.h:275](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L275)


<a id="method-capi_5d90aa1cc207e87c"></a>
## `libssh2_sftp_seek64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `handle` | `LIBSSH2_SFTP_HANDLE *` | Параметр исходного C-объявления. |
| `offset` | `libssh2_uint64_t` | Параметр исходного C-объявления. |

```c
LIBSSH2_API void libssh2_sftp_seek64 ( LIBSSH2_SFTP_HANDLE * handle , libssh2_uint64_t offset )
```

libssh2_sftp_seek64 Установить pointer чтения/записи в произвольную позицию в файле.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\ssh\libssh2\sftp_seek64(handle := input_handle; offset := input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sftp.c:2539](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L2539) · [libssh2_sftp.h:276](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L276)


<a id="method-capi_366f8f706ec4ad61"></a>
## `libssh2_sftp_shutdown`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sftp` | `LIBSSH2_SFTP *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_sftp_shutdown ( LIBSSH2_SFTP * sftp )
```

libssh2_sftp_shutdown Отключает подсистему SFTP.

**Native result:** `int`.

**Фрагмент исходного примера:**

```c
            break;
        }
    } while(1);

    libssh2_sftp_close(sftp_handle);
    libssh2_sftp_shutdown(sftp_session);

shutdown:

    if(session) {
        libssh2_session_disconnect(session, "Normal Shutdown");
        libssh2_session_free(session);
    }
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Собственный SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды и пути задаются исходником и argv.

**Форма вызова:**

```lm2
net\ssh\libssh2\sftp_shutdown(sftp := input_sftp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sftp.c:1125](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L1125) · [libssh2_sftp.h:224](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L224) · [sftp.c:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/sftp.c#L286)


<a id="method-capi_5ba3b6e6b339c446"></a>
## `libssh2_sftp_stat_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sftp` | `LIBSSH2_SFTP *` | Параметр исходного C-объявления. |
| `path` | `const char *` | Параметр исходного C-объявления. |
| `path_len` | `unsigned int` | Параметр исходного C-объявления. |
| `stat_type` | `int` | Параметр исходного C-объявления. |
| `attrs` | `LIBSSH2_SFTP_ATTRIBUTES *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_sftp_stat_ex ( LIBSSH2_SFTP * sftp , const char * path , unsigned int path_len , int stat_type , LIBSSH2_SFTP_ATTRIBUTES * attrs )
```

libssh2_sftp_stat_ex Статус файла или символической ссылки

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\sftp_stat_ex(sftp := input_sftp; path := input_path; path_len := input_path_len; stat_type := input_stat_type; attrs := input_attrs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sftp.c:3773](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L3773) · [libssh2_sftp.h:341](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L341)


<a id="method-capi_84afa6da9808c7ce"></a>
## `libssh2_sftp_statvfs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sftp` | `LIBSSH2_SFTP *` | Параметр исходного C-объявления. |
| `path` | `const char *` | Параметр исходного C-объявления. |
| `path_len` | `size_t` | Параметр исходного C-объявления. |
| `st` | `LIBSSH2_SFTP_STATVFS *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_sftp_statvfs ( LIBSSH2_SFTP * sftp , const char * path , size_t path_len , LIBSSH2_SFTP_STATVFS * st )
```

libssh2_sftp_statvfs_ex Получить пространство файловой системы и использование индексного дескриптора (требуется поддержка statvfs@openssh.com на сервере)

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\sftp_statvfs(sftp := input_sftp; path := input_path; path_len := input_path_len; st := input_st)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sftp.c:3407](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L3407) · [libssh2_sftp.h:324](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L324)


<a id="method-capi_a3007cba8463940d"></a>
## `libssh2_sftp_symlink_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sftp` | `LIBSSH2_SFTP *` | Параметр исходного C-объявления. |
| `path` | `const char *` | Параметр исходного C-объявления. |
| `path_len` | `unsigned int` | Параметр исходного C-объявления. |
| `target` | `char *` | Параметр исходного C-объявления. |
| `target_len` | `unsigned int` | Параметр исходного C-объявления. |
| `link_type` | `int` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_sftp_symlink_ex ( LIBSSH2_SFTP * sftp , const char * path , unsigned int path_len , char * target , unsigned int target_len , int link_type )
```

libssh2_sftp_symlink_ex Чтение или установка символической ссылки

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\sftp_symlink_ex(sftp := input_sftp; path := input_path; path_len := input_path_len; target := input_target; target_len := input_target_len; link_type := input_link_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sftp.c:3935](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L3935) · [libssh2_sftp.h:356](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L356)


<a id="method-capi_94d3e65703ee3026"></a>
## `libssh2_sftp_tell`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `handle` | `LIBSSH2_SFTP_HANDLE *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API size_t libssh2_sftp_tell ( LIBSSH2_SFTP_HANDLE * handle )
```

libssh2_sftp_tell Возвращает текущее offset pointer чтения/записи.

**Native result:** `size_t`.

**Форма вызова:**

```lm2
net\ssh\libssh2\sftp_tell(handle := input_handle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sftp.c:2574](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L2574) · [libssh2_sftp.h:280](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L280)


<a id="method-capi_b507f35658462b24"></a>
## `libssh2_sftp_tell64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `handle` | `LIBSSH2_SFTP_HANDLE *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API libssh2_uint64_t libssh2_sftp_tell64 ( LIBSSH2_SFTP_HANDLE * handle )
```

libssh2_sftp_tell64 Возвращает текущее offset pointer чтения/записи.

**Native result:** `libssh2_uint64_t`.

**Форма вызова:**

```lm2
net\ssh\libssh2\sftp_tell64(handle := input_handle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sftp.c:2589](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L2589) · [libssh2_sftp.h:281](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L281)


<a id="method-capi_c5b364146b72541b"></a>
## `libssh2_sftp_unlink_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sftp` | `LIBSSH2_SFTP *` | Параметр исходного C-объявления. |
| `filename` | `const char *` | Параметр исходного C-объявления. |
| `filename_len` | `unsigned int` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_sftp_unlink_ex ( LIBSSH2_SFTP * sftp , const char * filename , unsigned int filename_len )
```

libssh2_sftp_unlink_ex Удалить файл с удаленного сервера

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\sftp_unlink_ex(sftp := input_sftp; filename := input_filename; filename_len := input_filename_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sftp.c:2864](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L2864) · [libssh2_sftp.h:315](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L315)


<a id="method-capi_f73e2d46aa018fb8"></a>
## `libssh2_sftp_write`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `handle` | `LIBSSH2_SFTP_HANDLE *` | Параметр исходного C-объявления. |
| `buffer` | `const char *` | Параметр исходного C-объявления. |
| `count` | `size_t` | Параметр исходного C-объявления. |

```c
LIBSSH2_API ssize_t libssh2_sftp_write ( LIBSSH2_SFTP_HANDLE * handle , const char * buffer , size_t count )
```

libssh2_sftp_write Запись данных в file handle.

**Native result:** `ssize_t`.

**Форма вызова:**

```lm2
net\ssh\libssh2\sftp_write(handle := input_handle; buffer := input_buffer; count := input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sftp.c:2294](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L2294) · [libssh2_sftp.h:267](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L267)


<a id="method-capi_bab9f4e3f5f3c953"></a>
## `libssh2_sign_sk`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |
| `sig` | `unsigned char * *` | Параметр исходного C-объявления. |
| `sig_len` | `size_t *` | Параметр исходного C-объявления. |
| `data` | `const unsigned char *` | Параметр исходного C-объявления. |
| `data_len` | `size_t` | Параметр исходного C-объявления. |
| `abstract` | `void * *` | Параметр исходного C-объявления. |

```c
int libssh2_sign_sk ( LIBSSH2_SESSION * session , unsigned char * * sig , size_t * sig_len , const unsigned char * data , size_t data_len , void * * abstract )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\sign_sk(session := input_session; sig := input_sig; sig_len := input_sig_len; data := input_data; data_len := input_data_len; abstract := input_abstract)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libssh2.h:442](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L442)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b2920da4f2ecf27d"></a>
## `libssh2_trace`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |
| `bitmask` | `int` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_trace ( LIBSSH2_SESSION * session , int bitmask )
```

примечание примечание примечание libssh2_trace() не имеет function в сборках, которые не построены с включенной отладкой

**Native result:** `int`.

**Фрагмент исходного примера:**

```c
            fprintf(stderr, "Authentication by public key failed.\n");
            goto shutdown;
        }
    }
#if 0
    libssh2_trace(session, LIBSSH2_TRACE_CONN);
#endif
    fprintf(stderr, "libssh2_sftp_init().\n");
    do {
        sftp_session = libssh2_sftp_init(session);

        if(!sftp_session) {
            if(libssh2_session_last_errno(session) == LIBSSH2_ERROR_EAGAIN) {
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Собственный SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды и пути задаются исходником и argv.

**Форма вызова:**

```lm2
net\ssh\libssh2\trace(session := input_session; bitmask := input_bitmask)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libssh2.h:1487](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1487) · [libssh2.h:1491](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1491) · [sftp_nonblock.c:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/sftp_nonblock.c#L218)


<a id="method-capi_d3d7d932e64b5a15"></a>
## `libssh2_trace_sethandler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |
| `context` | `void *` | Параметр исходного C-объявления. |
| `callback` | `libssh2_trace_handler_func` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_trace_sethandler ( LIBSSH2_SESSION * session , void * context , libssh2_trace_handler_func callback )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\trace_sethandler(session := input_session; context := input_context; callback := input_callback)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libssh2.h:1506](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1506)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dcbe8b7dab6343f5"></a>
## `libssh2_userauth_authenticated`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_userauth_authenticated ( LIBSSH2_SESSION * session )
```

libssh2_userauth_authenticated

**Результат:** 0, если еще не аутентифицирован 1, если аутентифицирован уже

**Форма вызова:**

```lm2
net\ssh\libssh2\userauth_authenticated(session := input_session)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [userauth.c:271](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/userauth.c#L271) · [libssh2.h:714](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L714)


<a id="method-capi_2f63f6fe3c1e96a0"></a>
## `libssh2_userauth_banner`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |
| `banner` | `char * *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_userauth_banner ( LIBSSH2_SESSION * session , char * * banner )
```

libssh2_userauth_banner

Получить баннерное сообщение с сервера, если оно доступно.
Если такое сообщение не отправлено сервером или попытка аутентификации не была предпринята, эта function возвращает LIBSSH2_ERROR_MISSING_AUTH_BANNER.

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\userauth_banner(session := input_session; banner := input_banner)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [userauth.c:247](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/userauth.c#L247) · [libssh2.h:712](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L712)


<a id="method-capi_7f2103dcb411aac4"></a>
## `libssh2_userauth_hostbased_fromfile_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |
| `username` | `const char *` | Параметр исходного C-объявления. |
| `username_len` | `unsigned int` | Параметр исходного C-объявления. |
| `publickey` | `const char *` | Параметр исходного C-объявления. |
| `privatekey` | `const char *` | Параметр исходного C-объявления. |
| `passphrase` | `const char *` | Параметр исходного C-объявления. |
| `hostname` | `const char *` | Параметр исходного C-объявления. |
| `hostname_len` | `unsigned int` | Параметр исходного C-объявления. |
| `local_username` | `const char *` | Параметр исходного C-объявления. |
| `local_username_len` | `unsigned int` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_userauth_hostbased_fromfile_ex ( LIBSSH2_SESSION * session , const char * username , unsigned int username_len , const char * publickey , const char * privatekey , const char * passphrase , const char * hostname , unsigned int hostname_len , const char * local_username , unsigned int local_username_len )
```

libssh2_userauth_hostbased_fromfile_ex Аутентификация с использованием пары ключей, найденной в названных файлах.

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\userauth_hostbased_fromfile_ex(session := input_session; username := input_username; username_len := input_username_len; publickey := input_publickey; privatekey := input_privatekey; passphrase := input_passphrase; hostname := input_hostname; hostname_len := input_hostname_len; local_username := input_local_username; local_username_len := input_local_username_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [userauth.c:1235](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/userauth.c#L1235) · [libssh2.h:756](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L756)


<a id="method-capi_5c25bd71c5fa0b69"></a>
## `libssh2_userauth_keyboard_interactive_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |
| `username` | `const char *` | Параметр исходного C-объявления. |
| `username_len` | `unsigned int` | Параметр исходного C-объявления. |
| `response_callback` | `LIBSSH2_USERAUTH_KBDINT_RESPONSE_FUNC ( ( * ) )` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_userauth_keyboard_interactive_ex ( LIBSSH2_SESSION * session , const char * username , unsigned int username_len , LIBSSH2_USERAUTH_KBDINT_RESPONSE_FUNC ( ( * response_callback ) ) )
```

response_callback снабжен заполненным array подсказок библиотеки, но клиент должен выделить и заполнить отдельные ответы. array ответов уже выделен. Данные ответов будут освобождены libssh2 после возврата callback, но до последующего вызова callback.

libssh2_userauth_keyboard_interactive_ex

Аутентификация с использованием аутентификации «запрос-ответ».

**Native result:** `int`.

**Форма вызова:** argument response_callback: составное объявление C необходимо уточнить по исходникам

Источник: [userauth.c:2368](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/userauth.c#L2368) · [libssh2.h:788](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L788) · [libssh2.h:795](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L795)


<a id="method-capi_39c7acb5656ff490"></a>
## `libssh2_userauth_list`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |
| `username` | `const char *` | Параметр исходного C-объявления. |
| `username_len` | `unsigned int` | Параметр исходного C-объявления. |

```c
LIBSSH2_API char * libssh2_userauth_list ( LIBSSH2_SESSION * session , const char * username , unsigned int username_len )
```

Пользовательская аутентификация API

libssh2_userauth_list

Список method аутентификации приведет к успешному входу в систему, если "none" разрешен для этого пользователя. Не является общей конфигурацией для любого сервера SSH, хотя имя пользователя должно быть NULL или string с нулевым завершением.

**Native result:** `char *`.

**Фрагмент исходного примера:**

```c
    fprintf(stderr, "%02X ", (unsigned char)fingerprint[i]);
}
fprintf(stderr, "\n");

/* check what authentication methods are available */
userauthlist = libssh2_userauth_list(session, username,
                                     (unsigned int)strlen(username));
if(userauthlist) {
    fprintf(stderr, "Authentication methods: %s\n", userauthlist);
    if(strstr(userauthlist, "password")) {
        auth_pw |= 1;
    }
    if(strstr(userauthlist, "keyboard-interactive")) {
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Собственный SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды и пути задаются исходником и argv.

**Форма вызова:**

```lm2
net\ssh\libssh2\userauth_list(session := input_session; username := input_username; username_len := input_username_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [userauth.c:230](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/userauth.c#L230) · [libssh2.h:708](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L708) · [libssh2.h:709](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L709) · [sftp.c:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/sftp.c#L186)


<a id="method-capi_6d47999b1b28d253"></a>
## `libssh2_userauth_password_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |
| `username` | `const char *` | Параметр исходного C-объявления. |
| `username_len` | `unsigned int` | Параметр исходного C-объявления. |
| `password` | `const char *` | Параметр исходного C-объявления. |
| `password_len` | `unsigned int` | Параметр исходного C-объявления. |
| `passwd_change_cb` | `LIBSSH2_PASSWD_CHANGEREQ_FUNC ( ( * ) )` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_userauth_password_ex ( LIBSSH2_SESSION * session , const char * username , unsigned int username_len , const char * password , unsigned int password_len , LIBSSH2_PASSWD_CHANGEREQ_FUNC ( ( * passwd_change_cb ) ) )
```

libssh2_userauth_password_ex

Старый простой вход

**Native result:** `int`.

**Форма вызова:** argument passwd_change_cb: составное объявление C необходимо уточнить по исходникам

Источник: [userauth.c:541](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/userauth.c#L541) · [libssh2.h:717](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L717)


<a id="method-capi_80c74a563918c3b1"></a>
## `libssh2_userauth_publickey`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |
| `username` | `const char *` | Параметр исходного C-объявления. |
| `pubkeydata` | `const unsigned char *` | Параметр исходного C-объявления. |
| `pubkeydata_len` | `size_t` | Параметр исходного C-объявления. |
| `abstract` | `LIBSSH2_USERAUTH_PUBLICKEY_SIGN_FUNC ( ( * ) )` | Параметр исходного C-объявления. |
| `abstract` | `void * *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_userauth_publickey ( LIBSSH2_SESSION * session , const char * username , const unsigned char * pubkeydata , size_t pubkeydata_len , LIBSSH2_USERAUTH_PUBLICKEY_SIGN_FUNC ( ( * sign_callback ) ) , void * * abstract )
```

libssh2_userauth_publickey_ex Аутентификация с использованием внешней callback.

**Native result:** `int`.

**Форма вызова:** argument sign_callback: составное объявление C необходимо уточнить по исходникам

Источник: [userauth.c:2068](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/userauth.c#L2068) · [libssh2.h:747](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L747)


<a id="method-capi_4c6e8a25c016e258"></a>
## `libssh2_userauth_publickey_fromfile_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |
| `username` | `const char *` | Параметр исходного C-объявления. |
| `username_len` | `unsigned int` | Параметр исходного C-объявления. |
| `publickey` | `const char *` | Параметр исходного C-объявления. |
| `privatekey` | `const char *` | Параметр исходного C-объявления. |
| `passphrase` | `const char *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_userauth_publickey_fromfile_ex ( LIBSSH2_SESSION * session , const char * username , unsigned int username_len , const char * publickey , const char * privatekey , const char * passphrase )
```

libssh2_userauth_publickey_fromfile_ex Аутентификация с использованием пары ключей, найденной в названных файлах.

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\userauth_publickey_fromfile_ex(session := input_session; username := input_username; username_len := input_username_len; publickey := input_publickey; privatekey := input_privatekey; passphrase := input_passphrase)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [userauth.c:2043](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/userauth.c#L2043) · [libssh2.h:732](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L732)


<a id="method-capi_53d7382f4479ca49"></a>
## `libssh2_userauth_publickey_frommemory`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |
| `username` | `const char *` | Параметр исходного C-объявления. |
| `username_len` | `size_t` | Параметр исходного C-объявления. |
| `publickeyfiledata` | `const char *` | Параметр исходного C-объявления. |
| `publickeyfiledata_len` | `size_t` | Параметр исходного C-объявления. |
| `privatekeyfiledata` | `const char *` | Параметр исходного C-объявления. |
| `privatekeyfiledata_len` | `size_t` | Параметр исходного C-объявления. |
| `passphrase` | `const char *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_userauth_publickey_frommemory ( LIBSSH2_SESSION * session , const char * username , size_t username_len , const char * publickeyfiledata , size_t publickeyfiledata_len , const char * privatekeyfiledata , size_t privatekeyfiledata_len , const char * passphrase )
```

libssh2_userauth_publickey_frommemory Аутентификация с использованием пары ключей из memory.

**Native result:** `int`.

**Форма вызова:**

```lm2
net\ssh\libssh2\userauth_publickey_frommemory(session := input_session; username := input_username; username_len := input_username_len; publickeyfiledata := input_publickeyfiledata; publickeyfiledata_len := input_publickeyfiledata_len; privatekeyfiledata := input_privatekeyfiledata; privatekeyfiledata_len := input_privatekeyfiledata_len; passphrase := input_passphrase)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [userauth.c:2013](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/userauth.c#L2013) · [libssh2.h:779](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L779)


<a id="method-capi_440751f915e4f005"></a>
## `libssh2_userauth_publickey_sk`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Параметр исходного C-объявления. |
| `username` | `const char *` | Параметр исходного C-объявления. |
| `username_len` | `size_t` | Параметр исходного C-объявления. |
| `pubkeydata` | `const unsigned char *` | Параметр исходного C-объявления. |
| `pubkeydata_len` | `size_t` | Параметр исходного C-объявления. |
| `privatekeydata` | `const char *` | Параметр исходного C-объявления. |
| `privatekeydata_len` | `size_t` | Параметр исходного C-объявления. |
| `passphrase` | `const char *` | Параметр исходного C-объявления. |
| `abstract` | `LIBSSH2_USERAUTH_SK_SIGN_FUNC ( ( * ) )` | Параметр исходного C-объявления. |
| `abstract` | `void * *` | Параметр исходного C-объявления. |

```c
LIBSSH2_API int libssh2_userauth_publickey_sk ( LIBSSH2_SESSION * session , const char * username , size_t username_len , const unsigned char * pubkeydata , size_t pubkeydata_len , const char * privatekeydata , size_t privatekeydata_len , const char * passphrase , LIBSSH2_USERAUTH_SK_SIGN_FUNC ( ( * sign_callback ) ) , void * * abstract )
```

libssh2_userauth_publickey_sk

Аутентификация с использованием внешней callback

**Native result:** `int`.

**Форма вызова:** argument sign_callback: составное объявление C необходимо уточнить по исходникам

Источник: [userauth.c:2387](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/userauth.c#L2387) · [libssh2.h:808](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L808)


<a id="method-capi_9de08b4af9d25c94"></a>
## `libssh2_version`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `req_version_num` | `int` | Параметр исходного C-объявления. |

```c
LIBSSH2_API const char * libssh2_version ( int req_version_num )
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
net\ssh\libssh2\version(req_version_num := input_req_version_num)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libssh2.h:1076](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1076)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
