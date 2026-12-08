# systems:libssh2 — справка по методам

Закреплённая версия исходников: `libssh2-1.11.1`. Лицензия: BSD-3-Clause.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_f4a34fad7704030c"></a>
## `libssh2_agent_connect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `agent` | `@LIBSSH2_AGENT` | Соединение с агентом аутентификации SSH. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_agent_connect ( LIBSSH2_AGENT * agent )
```

libssh2_agent_connect()

Подключитесь к ssh-агенту.

Возвращает 0 в случае успеха или отрицательное значение в случае ошибки.

libssh2_agent_connect

Подключитесь к ssh-агенту.

Возвращает 0 в случае успеха или отрицательное значение в случае ошибки.

**Нативный результат:** `int`.

**Форма вызова [`libssh2_agent_connect`](../net.lm2#L31556):**

```lm2
net\ssh\libssh2\agent_connect(input_agent)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [agent.c:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=ru#line-816)

Источник: [agent.c:808](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/agent.c#L808) · [libssh2.h:1355](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1355) · [libssh2.h:1363](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1363)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_agent_connect](https://libssh2.org/libssh2_agent_connect.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_1ecb223bb7401e6e"></a>
## `libssh2_agent_disconnect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `agent` | `@LIBSSH2_AGENT` | Соединение с агентом аутентификации SSH. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_agent_disconnect ( LIBSSH2_AGENT * agent )
```

libssh2_agent_disconnect()

Закройте соединение с ssh-агентом.

Возвращает 0 в случае успеха или отрицательное значение в случае ошибки.

libssh2_agent_disconnect

Закройте соединение с ssh-агентом.

Возвращает 0 в случае успеха или отрицательное значение в случае ошибки.

**Нативный результат:** `int`.

**Форма вызова [`libssh2_agent_disconnect`](../net.lm2#L31562):**

```lm2
net\ssh\libssh2\agent_disconnect(input_agent)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [agent.c:970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=ru#line-970)

Источник: [agent.c:962](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/agent.c#L962) · [libssh2.h:1421](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1421) · [libssh2.h:1429](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1429)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_agent_disconnect](https://libssh2.org/libssh2_agent_disconnect.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_a612651f2d8bd1a7"></a>
## `libssh2_agent_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `agent` | `@LIBSSH2_AGENT` | Соединение с агентом аутентификации SSH. † |

```c
LIBSSH2_API void libssh2_agent_free ( LIBSSH2_AGENT * agent )
```

libssh2_agent_free()

Освободите handle ssh-агента.  Эта function также освобождает внутреннюю коллекцию public key.

libssh2_agent_free

Освободите handle ssh-агента.  Эта function также освобождает внутреннюю коллекцию public key.

**Нативный результат:** `void`.

**Форма вызова [`libssh2_agent_free`](../net.lm2#L31577):**

```lm2
net\ssh\libssh2\agent_free(input_agent)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [agent.c:984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=ru#line-984)

Источник: [agent.c:977](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/agent.c#L977) · [libssh2.h:1431](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1431) · [libssh2.h:1438](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1438)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_agent_free](https://libssh2.org/libssh2_agent_free.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_c8fb2fa8cd8e04e5"></a>
## `libssh2_agent_get_identity`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `agent` | `@LIBSSH2_AGENT` | Соединение с агентом аутентификации SSH. † |
| `store` | `@@struct_libssh2_agent_publickey` | Принимает следующую идентичность открытого ключа SSH-агента. † |
| `prev` | `@struct_libssh2_agent_publickey` | Предыдущая идентичность агента либо начальное специальное значение для перечисления. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_agent_get_identity ( LIBSSH2_AGENT * agent , struct libssh2_agent_publickey * * store , struct libssh2_agent_publickey * prev )
```

libssh2_agent_get_identity()

Просмотрите внутренний список public key. Передайте NULL 'prev', чтобы получить первый. Или передайте pointer на ранее возвращенный, чтобы получить следующий.

libssh2_agent_get_identity

Просмотрите внутренний список public key. Передайте NULL 'prev', чтобы получить первый. Или передайте pointer на ранее возвращенный, чтобы получить следующий.

**Результат:** 0, если точный public key был сохранен в 'store'
1 , если конец public key [отрицательный] при ошибках

**Форма вызова [`libssh2_agent_get_identity`](../net.lm2#L30135):**

```lm2
net\ssh\libssh2\agent_get_identity(input_agent input_store input_prev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [agent.c:857](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=ru#line-857)

Источник: [agent.c:844](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/agent.c#L844) · [libssh2.h:1375](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1375) · [libssh2.h:1388](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1388) · [agent.c:844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/agent.c#L844) · [libssh2.h:1375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1375)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_agent_get_identity](https://libssh2.org/libssh2_agent_get_identity.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_6278d81e00628fa5"></a>
## `libssh2_agent_get_identity_path`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `agent` | `@LIBSSH2_AGENT` | Соединение с агентом аутентификации SSH. † |

**Тип результата LMX:** `const_char_ptr`.

```c
LIBSSH2_API const char * libssh2_agent_get_identity_path ( LIBSSH2_AGENT * agent )
```

libssh2_agent_get_identity_path()

Возвращает путь к socket пользовательского идентификатора агента, если он установлен.

libssh2_agent_get_identity_path

Возвращает путь к пользовательскому socket агента, если он установлен

**Нативный результат:** `const char *`.

**Форма вызова [`libssh2_agent_get_identity_path`](../net.lm2#L31546):**

```lm2
net\ssh\libssh2\agent_get_identity_path(input_agent)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [agent.c:1029](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=ru#line-1029)

Источник: [agent.c:1023](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/agent.c#L1023) · [libssh2.h:1450](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1450) · [libssh2.h:1457](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1457)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_agent_get_identity_path](https://libssh2.org/libssh2_agent_get_identity_path.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_227f387c01fc0796"></a>
## `libssh2_agent_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |

**Тип результата LMX:** `@LIBSSH2_AGENT`.

```c
LIBSSH2_API LIBSSH2_AGENT * libssh2_agent_init ( LIBSSH2_SESSION * session )
```

libssh2_agent_init()

Инициализируйте handle ssh-агента. Возвращает pointer на handle.

libssh2_agent_init

Инициализируйте handle ssh-агента. Возвращает pointer на handle.

**Нативный результат:** `LIBSSH2_AGENT *`.

**Форма вызова [`libssh2_agent_init`](../net.lm2#L31744):**

```lm2
net\ssh\libssh2\agent_init(input_session)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [agent.c:784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=ru#line-784)

Источник: [agent.c:777](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/agent.c#L777) · [libssh2.h:1346](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1346) · [libssh2.h:1353](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1353)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_agent_init](https://libssh2.org/libssh2_agent_init.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_3b175b5881bd333f"></a>
## `libssh2_agent_list_identities`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `agent` | `@LIBSSH2_AGENT` | Соединение с агентом аутентификации SSH. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_agent_list_identities ( LIBSSH2_AGENT * agent )
```

libssh2_agent_list_identities()

Запросите ssh-агент для получения списка идентификаторов.

Возвращает 0 в случае успеха или отрицательное значение в случае ошибки.

libssh2_agent_list_identities

Запросите ssh-агента для получения списка идентификаторов.

Возвращает 0 в случае успеха или отрицательное значение в случае ошибки.

**Нативный результат:** `int`.

**Форма вызова [`libssh2_agent_list_identities`](../net.lm2#L31568):**

```lm2
net\ssh\libssh2\agent_list_identities(input_agent)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [agent.c:836](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=ru#line-836)

Источник: [agent.c:828](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/agent.c#L828) · [libssh2.h:1365](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1365) · [libssh2.h:1373](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1373)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_agent_list_identities](https://libssh2.org/libssh2_agent_list_identities.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_ac1ee00684dbfb77"></a>
## `libssh2_agent_set_identity_path`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `agent` | `@LIBSSH2_AGENT` | Соединение с агентом аутентификации SSH. † |
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

```c
LIBSSH2_API void libssh2_agent_set_identity_path ( LIBSSH2_AGENT * agent , const char * path )
```

libssh2_agent_set_identity_path()

Позволяет использовать собственный путь к socket идентификатора агента за пределами среды SSH_AUTH_SOCK.

libssh2_agent_set_identity_path

Позволяет использовать собственный путь к socket агента за пределами среды SSH_AUTH_SOCK.

**Нативный результат:** `void`.

**Форма вызова [`libssh2_agent_set_identity_path`](../net.lm2#L30104):**

```lm2
net\ssh\libssh2\agent_set_identity_path(input_agent input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [agent.c:1005](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=ru#line-1005)

Источник: [agent.c:998](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/agent.c#L998) · [libssh2.h:1440](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1440) · [libssh2.h:1447](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1447)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_agent_set_identity_path](https://libssh2.org/libssh2_agent_set_identity_path.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_c14b67e02db40f2d"></a>
## `libssh2_agent_sign`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `agent` | `@LIBSSH2_AGENT` | Соединение с агентом аутентификации SSH. † |
| `identity` | `@struct_libssh2_agent_publickey` | Идентичность ключа агента, выбранная для аутентификации или подписи. † |
| `sig` | `@@uchar` | Принимает сформированные байты подписи. † |
| `s_len` | `@size_t` | Принимает длину сформированной подписи в байтах. † |
| `data` | `const_uchar_ptr` | Байты сообщения для подписи выбранным ключом аутентификации. † |
| `d_len` | `size_t` | Длина подписываемого сообщения в байтах. † |
| `method` | `const_char_ptr` | Имя алгоритма подписи SSH, запрашиваемого у агента. † |
| `method_len` | `uint` | Длина или размер данных, на которые ссылается `method`. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_agent_sign ( LIBSSH2_AGENT * agent , struct libssh2_agent_publickey * identity , unsigned char * * sig , size_t * s_len , const unsigned char * data , size_t d_len , const char * method , unsigned int method_len )
```

libssh2_agent_sign()

Подпишите payload с помощью установленного в системе ssh-агента.

Возвращает 0 в случае успеха или отрицательное значение в случае ошибки.

libssh2_agent_sign

Подпишите payload с помощью установленного в системе ssh-агента.

Возвращает 0 в случае успеха или отрицательное значение в случае ошибки.

**Нативный результат:** `int`.

**Форма вызова [`libssh2_agent_sign`](../net.lm2#L30160):**

```lm2
net\ssh\libssh2\agent_sign(input_agent input_identity input_sig input_s_len input_data input_d_len input_method input_method_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [agent.c:919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=ru#line-919)

Источник: [agent.c:911](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/agent.c#L911) · [libssh2.h:1404](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1404) · [libssh2.h:1412](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1412) · [agent.c:911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/agent.c#L911) · [libssh2.h:1404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1404)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_agent_sign](https://libssh2.org/libssh2_agent_sign.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_cef5e4bd797a009c"></a>
## `libssh2_agent_userauth`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `agent` | `@LIBSSH2_AGENT` | Соединение с агентом аутентификации SSH. † |
| `username` | `const_char_ptr` | Имя пользователя для аутентификации или настройки соединения. † |
| `identity` | `@struct_libssh2_agent_publickey` | Идентичность ключа агента, выбранная для аутентификации или подписи. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_agent_userauth ( LIBSSH2_AGENT * agent , const char * username , struct libssh2_agent_publickey * identity )
```

libssh2_agent_userauth()

Выполните аутентификацию пользователя с открытым ключом с помощью ssh-агента.

Возвращает 0 в случае успеха или отрицательное значение в случае ошибки.

libssh2_agent_userauth

Выполните аутентификацию пользователя с открытым ключом с помощью ssh-агента.

Возвращает 0 в случае успеха или отрицательное значение в случае ошибки.

**Нативный результат:** `int`.

**Форма вызова [`libssh2_agent_userauth`](../net.lm2#L30119):**

```lm2
net\ssh\libssh2\agent_userauth(input_agent input_username input_identity)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [agent.c:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=ru#line-889)

Источник: [agent.c:881](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/agent.c#L881) · [libssh2.h:1392](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1392) · [libssh2.h:1400](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1400) · [agent.c:881](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/agent.c#L881) · [libssh2.h:1392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1392)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_agent_userauth](https://libssh2.org/libssh2_agent_userauth.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_cdf0133956abeb3e"></a>
## `libssh2_banner_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |
| `banner` | `const_char_ptr` | Текст идентификационного или аутентификационного баннера SSH, задаваемый или возвращаемый этой операцией. † |

```c
LIBSSH2_DEPRECATED ( 1.4 . 0 , "Use libssh2_session_banner_set()" ) LIBSSH2_API int libssh2_banner_set ( LIBSSH2_SESSION * session , const char * banner )
```

libssh2_banner_set Установить локальный баннер. устаревший VERSION

**Нативный результат:** `( 1.4 . 0 , "Use libssh2_session_banner_set()" ) int`.

**Форма вызова `libssh2_banner_set`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [session.c:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-426)

Источник: [session.c:422](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L422) · [libssh2.h:666](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L666) · [session.c:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/session.c#L422)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_banner_set](https://libssh2.org/libssh2_banner_set.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_cf3ddf31bace3461"></a>
## `libssh2_base64_decode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |
| `dest` | `@@char` | Целевое хранилище результата операции. † |
| `dest_len` | `@uint` | Длина или размер данных, на которые ссылается `dest`. † |
| `src` | `const_char_ptr` | Исходные данные операции. † |
| `src_len` | `uint` | Длина или размер данных, на которые ссылается `src`. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_base64_decode ( LIBSSH2_SESSION * session , char * * dest , unsigned int * dest_len , const char * src , unsigned int src_len )
```

устарел

libssh2_base64_decode

Унаследованная общественная function. устарел.

**Нативный результат:** `int`.

**Форма вызова [`libssh2_base64_decode`](../net.lm2#L31212):**

```lm2
net\ssh\libssh2\base64_decode(input_session input_dest input_dest_len input_src input_src_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [misc.c:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fmisc.c&lang=ru#line-361)

Источник: [misc.c:356](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/misc.c#L356) · [libssh2.h:1070](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1070) · [libssh2.h:1071](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1071)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_base64_decode](https://libssh2.org/libssh2_base64_decode.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_29cb60341dd84180"></a>
## `libssh2_channel_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Логический канал внутри SSH-сессии. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_channel_close ( LIBSSH2_CHANNEL * channel )
```

libssh2_channel_close

Закрыть канал

**Нативный результат:** `int`.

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

**Форма вызова [`libssh2_channel_close`](../net.lm2#L31588):**

```lm2
net\ssh\libssh2\channel_close(input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [channel.c:2735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-2735)

Источник: [channel.c:2729](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L2729) · [libssh2.h:1045](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1045) · [ssh2_exec.c:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/ssh2_exec.c#L276)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_close](https://libssh2.org/libssh2_channel_close.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_5b4de338abe80f04"></a>
## `libssh2_channel_direct_streamlocal_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |
| `socket_path` | `const_char_ptr` | Путь удалённого Unix-сокета, доступного через SSH-канал direct-streamlocal. † |
| `shost` | `const_char_ptr` | Адрес исходного узла, сообщаемый для перенаправляемого соединения. † |
| `sport` | `int` | Исходный TCP-порт, сообщаемый для перенаправляемого соединения. † |

**Тип результата LMX:** `@LIBSSH2_CHANNEL`.

```c
LIBSSH2_API LIBSSH2_CHANNEL * libssh2_channel_direct_streamlocal_ex ( LIBSSH2_SESSION * session , const char * socket_path , const char * shost , int sport )
```

libssh2_channel_direct_streamlocal_ex

Туннель TCP/IP подключитесь через сеанс SSH к прямому socket UNIX.

**Нативный результат:** `LIBSSH2_CHANNEL *`.

**Форма вызова [`libssh2_channel_direct_streamlocal_ex`](../net.lm2#L30730):**

```lm2
net\ssh\libssh2\channel_direct_streamlocal_ex(input_session input_socket_path input_shost input_sport)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [channel.c:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-521)

Источник: [channel.c:515](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L515) · [libssh2.h:856](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L856) · [channel.c:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/channel.c#L515)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_direct_streamlocal_ex](https://libssh2.org/libssh2_channel_direct_streamlocal_ex.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_0d07ae9c9df07499"></a>
## `libssh2_channel_direct_tcpip_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |
| `host` | `const_char_ptr` | Имя узла или сетевой адрес другой стороны соединения. † |
| `port` | `int` | Номер сетевого порта конечной точки. † |
| `shost` | `const_char_ptr` | Адрес исходного узла, сообщаемый для перенаправляемого соединения. † |
| `sport` | `int` | Исходный TCP-порт, сообщаемый для перенаправляемого соединения. † |

**Тип результата LMX:** `@LIBSSH2_CHANNEL`.

```c
LIBSSH2_API LIBSSH2_CHANNEL * libssh2_channel_direct_tcpip_ex ( LIBSSH2_SESSION * session , const char * host , int port , const char * shost , int sport )
```

libssh2_channel_direct_tcpip_ex

Туннель TCP/IP подключитесь через сеанс SSH к прямому хосту/порту.

**Нативный результат:** `LIBSSH2_CHANNEL *`.

**Форма вызова [`libssh2_channel_direct_tcpip_ex`](../net.lm2#L30749):**

```lm2
net\ssh\libssh2\channel_direct_tcpip_ex(input_session input_host input_port input_shost input_sport)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [channel.c:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-443)

Источник: [channel.c:437](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L437) · [libssh2.h:850](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L850) · [channel.c:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/channel.c#L437)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_direct_tcpip_ex](https://libssh2.org/libssh2_channel_direct_tcpip_ex.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_4bbed693c5d12453"></a>
## `libssh2_channel_eof`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Логический канал внутри SSH-сессии. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_channel_eof ( LIBSSH2_CHANNEL * channel )
```

libssh2_channel_eof

Чтение статуса eof канала

**Нативный результат:** `int`.

**Форма вызова [`libssh2_channel_eof`](../net.lm2#L31594):**

```lm2
net\ssh\libssh2\channel_eof(input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [channel.c:2544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-2544)

Источник: [channel.c:2538](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L2538) · [libssh2.h:1043](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1043)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_eof](https://libssh2.org/libssh2_channel_eof.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_c7a3771913413b26"></a>
## `libssh2_channel_flush_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Логический канал внутри SSH-сессии. † |
| `streamid` | `int` | Идентификатор потока данных SSH-канала, выбирающий обычные или расширенные данные, например stderr. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_channel_flush_ex ( LIBSSH2_CHANNEL * channel , int streamid )
```

libssh2_channel_flush_ex

Сбросить данные из одного (или всех) stream. Возвращает количество сброшенных byte или отрицательное значение в случае сбоя.

**Нативный результат:** `int`.

**Форма вызова [`libssh2_channel_flush_ex`](../net.lm2#L30286):**

```lm2
net\ssh\libssh2\channel_flush_ex(input_channel input_streamid)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [channel.c:1768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-1768)

Источник: [channel.c:1761](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L1761) · [libssh2.h:1028](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1028) · [channel.c:1761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/channel.c#L1761)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_flush_ex](https://libssh2.org/libssh2_channel_flush_ex.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_a7569e0363015ed4"></a>
## `libssh2_channel_forward_accept`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `listener` | `@LIBSSH2_LISTENER` | Слушатель удалённого перенаправления с ожидающими соединениями перенаправленных SSH-каналов. † |

**Тип результата LMX:** `@LIBSSH2_CHANNEL`.

```c
LIBSSH2_API LIBSSH2_CHANNEL * libssh2_channel_forward_accept ( LIBSSH2_LISTENER * listener )
```

libssh2_channel_forward_accept

Принять соединение

**Нативный результат:** `LIBSSH2_CHANNEL *`.

**Форма вызова [`libssh2_channel_forward_accept`](../net.lm2#L31661):**

```lm2
net\ssh\libssh2\channel_forward_accept(input_listener)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [channel.c:865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-865)

Источник: [channel.c:859](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L859) · [libssh2.h:870](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L870) · [channel.c:859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/channel.c#L859)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_forward_accept](https://libssh2.org/libssh2_channel_forward_accept.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_84ab3728bf1adf4e"></a>
## `libssh2_channel_forward_cancel`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `listener` | `@LIBSSH2_LISTENER` | Слушатель удалённого перенаправления с ожидающими соединениями перенаправленных SSH-каналов. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_channel_forward_cancel ( LIBSSH2_LISTENER * listener )
```

libssh2_channel_forward_cancel

Прекратить прослушивание удаленного порта и освободить прослушиватель. Отбросить все ожидающие (un-accept()) соединения.

Возвращает 0 в случае успеха, LIBSSH2_ERROR_EAGAIN в случае блокировки, -1 в случае ошибки.

**Нативный результат:** `int`.

**Форма вызова [`libssh2_channel_forward_cancel`](../net.lm2#L31651):**

```lm2
net\ssh\libssh2\channel_forward_cancel(input_listener)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [channel.c:809](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-809)

Источник: [channel.c:800](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L800) · [libssh2.h:867](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L867) · [channel.c:800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/channel.c#L800)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_forward_cancel](https://libssh2.org/libssh2_channel_forward_cancel.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_646dc8de5f49b8cb"></a>
## `libssh2_channel_forward_listen_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |
| `host` | `const_char_ptr` | Имя узла или сетевой адрес другой стороны соединения. † |
| `port` | `int` | Номер сетевого порта конечной точки. † |
| `bound_port` | `@int` | Принимает фактический удалённый TCP-порт, привязанный для перенаправления канала. † |
| `queue_maxsize` | `int` | Максимальное число ожидающих перенаправляемых соединений в очереди. † |

**Тип результата LMX:** `@LIBSSH2_LISTENER`.

```c
LIBSSH2_API LIBSSH2_LISTENER * libssh2_channel_forward_listen_ex ( LIBSSH2_SESSION * session , const char * host , int port , int * bound_port , int queue_maxsize )
```

libssh2_channel_forward_listen_ex

Привяжите порт на удаленном хосте и прослушивайте соединения

**Нативный результат:** `LIBSSH2_LISTENER *`.

**Форма вызова [`libssh2_channel_forward_listen_ex`](../net.lm2#L30789):**

```lm2
net\ssh\libssh2\channel_forward_listen_ex(input_session input_host input_port input_bound_port input_queue_maxsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [channel.c:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-696)

Источник: [channel.c:690](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L690) · [libssh2.h:861](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L861) · [channel.c:690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/channel.c#L690)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_forward_listen_ex](https://libssh2.org/libssh2_channel_forward_listen_ex.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_f1699f30b1988a24"></a>
## `libssh2_channel_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Логический канал внутри SSH-сессии. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_channel_free ( LIBSSH2_CHANNEL * channel )
```

libssh2_channel_free

Убедитесь, что канал закрыт, затем удалите канал из сеанса и освободите его ресурсы.

Возвращает 0 в случае успеха, отрицательный результат в случае неудачи.

**Нативный результат:** `int`.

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

**Форма вызова [`libssh2_channel_free`](../net.lm2#L31600):**

```lm2
net\ssh\libssh2\channel_free(input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [channel.c:2902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-2902)

Источник: [channel.c:2893](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L2893) · [libssh2.h:1047](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1047) · [ssh2_exec.c:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/ssh2_exec.c#L291)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_free](https://libssh2.org/libssh2_channel_free.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_c869d83719fe01ea"></a>
## `libssh2_channel_get_exit_signal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Логический канал внутри SSH-сессии. † |
| `exitsignal` | `@@char` | Принимает имя сигнала завершения удалённого процесса. † |
| `exitsignal_len` | `@size_t` | Длина или размер данных, на которые ссылается `exitsignal`. † |
| `errmsg` | `@@char` | Принимает объяснение ошибки завершения удалённого процесса. † |
| `errmsg_len` | `@size_t` | Длина или размер данных, на которые ссылается `errmsg`. † |
| `langtag` | `@@char` | Принимает языковую метку удалённого текста ошибки завершения. † |
| `langtag_len` | `@size_t` | Длина или размер данных, на которые ссылается `langtag`. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_channel_get_exit_signal ( LIBSSH2_CHANNEL * channel , char * * exitsignal , size_t * exitsignal_len , char * * errmsg , size_t * errmsg_len , char * * langtag , size_t * langtag_len )
```

libssh2_channel_get_exit_signal

Получите сигнал выхода (без начального "SIG"), сообщение об ошибке и языковой тег во вновь выделенные buffer указанной длины.  Вызывающий объект может использовать pointer NULL, чтобы указать, что значение не следует устанавливать.
Переменные *_len устанавливаются, если они не являются NULL, даже если соответствующий строковый parameter равен NULL.  Возвращает LIBSSH2_ERROR_NONE в случае успеха или error code API.

**Нативный результат:** `int`.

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

**Форма вызова [`libssh2_channel_get_exit_signal`](../net.lm2#L30380):**

```lm2
net\ssh\libssh2\channel_get_exit_signal(input_channel input_exitsignal input_exitsignal_len input_errmsg input_errmsg_len input_langtag input_langtag_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [channel.c:1808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-1808)

Источник: [channel.c:1797](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L1797) · [libssh2.h:1035](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1035) · [ssh2_exec.c:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/ssh2_exec.c#L281) · [channel.c:1797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/channel.c#L1797)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_get_exit_signal](https://libssh2.org/libssh2_channel_get_exit_signal.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_8c6a767239004f0c"></a>
## `libssh2_channel_get_exit_status`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Логический канал внутри SSH-сессии. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_channel_get_exit_status ( LIBSSH2_CHANNEL * channel )
```

libssh2_channel_get_exit_status

Вернуть статус выхода программы канала. Обратите внимание, что фактический протокол предоставляет полный 32-битный код, возвращаемый этой function.  Мы не можем злоупотреблять этим, чтобы возвращать значения ошибок в случае ошибок, поэтому мы возвращаем ноль, если канал NULL.

**Нативный результат:** `int`.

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

**Форма вызова [`libssh2_channel_get_exit_status`](../net.lm2#L31606):**

```lm2
net\ssh\libssh2\channel_get_exit_status(input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [channel.c:1789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-1789)

Источник: [channel.c:1780](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L1780) · [libssh2.h:1034](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1034) · [ssh2_exec.c:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/ssh2_exec.c#L280)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_get_exit_status](https://libssh2.org/libssh2_channel_get_exit_status.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_a327227147429239"></a>
## `libssh2_channel_handle_extended_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Логический канал внутри SSH-сессии. † |
| `ignore_mode` | `int` | Правило расширенных данных канала: отдельная обработка, объединение с обычными данными или игнорирование. † |

```c
LIBSSH2_DEPRECATED ( 1.1 . 0 , "libssh2_channel_handle_extended_data2()" ) LIBSSH2_API void libssh2_channel_handle_extended_data ( LIBSSH2_CHANNEL * channel , int ignore_mode )
```

libssh2_channel_handle_extended_data (устарело, не используйте!)

Как extended data должны представляться вызывающему приложению? Оставить их в отдельных
channels[_read() _read_stdder()]? (NORMAL) Объединить extended data со
standard data? [всё через _read()]? (MERGE) Полностью игнорировать [отбрасывать
поступающие packets]? (IGNORE)

**Нативный результат:** `( 1.1 . 0 , "libssh2_channel_handle_extended_data2()" ) void`.

**Форма вызова `libssh2_channel_handle_extended_data`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [channel.c:2051](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-2051)

Источник: [channel.c:2042](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L2042) · [libssh2.h:1005](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1005) · [channel.c:2042](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/channel.c#L2042)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_handle_extended_data](https://libssh2.org/libssh2_channel_handle_extended_data.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_efdfa59577d4b8a1"></a>
## `libssh2_channel_handle_extended_data2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Логический канал внутри SSH-сессии. † |
| `ignore_mode` | `int` | Правило расширенных данных канала: отдельная обработка, объединение с обычными данными или игнорирование. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_channel_handle_extended_data2 ( LIBSSH2_CHANNEL * channel , int ignore_mode )
```

libssh2_channel_handle_extended_data2

**Нативный результат:** `int`.

**Форма вызова [`libssh2_channel_handle_extended_data2`](../net.lm2#L30274):**

```lm2
net\ssh\libssh2\channel_handle_extended_data2(input_channel input_ignore_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [channel.c:2028](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-2028)

Источник: [channel.c:2023](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L2023) · [libssh2.h:1008](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1008) · [channel.c:2023](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/channel.c#L2023)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_handle_extended_data2](https://libssh2.org/libssh2_channel_handle_extended_data2.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_8795cf0e3701a886"></a>
## `libssh2_channel_open_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |
| `channel_type` | `const_char_ptr` | Строка типа SSH-канала, например session или direct-tcpip. † |
| `channel_type_len` | `uint` | Длина или размер данных, на которые ссылается `channel_type`. † |
| `window_size` | `uint` | Исходный размер окна приёма, предлагаемый при открытии SSH-канала, в байтах. † |
| `packet_size` | `uint` | Максимальный размер пакета данных SSH-канала, предлагаемый собеседнику, в байтах. † |
| `message` | `const_char_ptr` | Полезные данные конкретного запроса SSH-канала, например команда или имя подсистемы. † |
| `message_len` | `uint` | Длина или размер данных, на которые ссылается `message`. † |

**Тип результата LMX:** `@LIBSSH2_CHANNEL`.

```c
LIBSSH2_API LIBSSH2_CHANNEL * libssh2_channel_open_ex ( LIBSSH2_SESSION * session , const char * channel_type , unsigned int channel_type_len , unsigned int window_size , unsigned int packet_size , const char * message , unsigned int message_len )
```

Возвращается любой function, которая блокируется во время операции чтения/записи.

libssh2_channel_open_ex

Установите общий канал сеанса

**Нативный результат:** `LIBSSH2_CHANNEL *`.

**Форма вызова [`libssh2_channel_open_ex`](../net.lm2#L30938):**

```lm2
net\ssh\libssh2\channel_open_ex(input_session input_channel_type input_channel_type_len input_window_size input_packet_size input_message input_message_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [channel.c:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-358)

Источник: [channel.c:352](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L352) · [libssh2.h:835](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L835) · [libssh2.h:839](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L839) · [channel.c:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/channel.c#L352) · [libssh2.h:835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L835)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_open_ex](https://libssh2.org/libssh2_channel_open_ex.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_ae41489e08b6da18"></a>
## `libssh2_channel_process_startup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Логический канал внутри SSH-сессии. † |
| `request` | `const_char_ptr` | Имя запроса SSH-канала, например shell, exec или subsystem. † |
| `request_len` | `uint` | Длина или размер данных, на которые ссылается `request`. † |
| `message` | `const_char_ptr` | Полезные данные конкретного запроса SSH-канала, например команда или имя подсистемы. † |
| `message_len` | `uint` | Длина или размер данных, на которые ссылается `message`. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_channel_process_startup ( LIBSSH2_CHANNEL * channel , const char * request , unsigned int request_len , const char * message , unsigned int message_len )
```

libssh2_channel_process_startup

Примитив для libssh2_channel_(оболочка|exec|подсистема)

**Нативный результат:** `int`.

**Форма вызова [`libssh2_channel_process_startup`](../net.lm2#L30193):**

```lm2
net\ssh\libssh2\channel_process_startup(input_channel input_request input_request_len input_message input_message_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [channel.c:1634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-1634)

Источник: [channel.c:1628](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L1628) · [libssh2.h:922](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L922) · [channel.c:1628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/channel.c#L1628)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_process_startup](https://libssh2.org/libssh2_channel_process_startup.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_201906a64d697ce9"></a>
## `libssh2_channel_read_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Логический канал внутри SSH-сессии. † |
| `stream_id` | `int` | Идентификатор потока данных SSH-канала, выбирающий обычные или расширенные данные, например stderr. † |
| `buf` | `@char` | Место записи байтов, прочитанных из выбранного потока SSH-канала. † |
| `buflen` | `size_t` | Длина или размер данных, на которые ссылается `buf`. † |

**Тип результата LMX:** `native_ssize_t`.

```c
LIBSSH2_API ssize_t libssh2_channel_read_ex ( LIBSSH2_CHANNEL * channel , int stream_id , char * buf , size_t buflen )
```

libssh2_channel_read_ex

Чтение данных из канала (блокировка или неблокировка в зависимости от установленного состояния)

Когда это делается без блокировки, важно не возвращать 0 до тех пор, пока текущий канал чтения не будет завершен. Если мы читаем данные из сети, но в buffer нет payload, мы должны обязательно вернуть LIBSSH2_ERROR_EAGAIN.

Эта function сначала проверяет наличие достаточного окна приема для приема всего содержимого buffer. Приложение может выбрать
отрегулируйте окно приема, чтобы повысить производительность передачи.

**Нативный результат:** `ssize_t`.

**Форма вызова [`libssh2_channel_read_ex`](../net.lm2#L30357):**

```lm2
net\ssh\libssh2\channel_read_ex(input_channel input_stream_id input_buf input_buflen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [channel.c:2242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-2242)

Источник: [channel.c:2227](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L2227) · [libssh2.h:938](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L938) · [channel.c:2227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/channel.c#L2227)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_read_ex](https://libssh2.org/libssh2_channel_read_ex.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_6aca0076577e2710"></a>
## `libssh2_channel_receive_window_adjust`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Логический канал внутри SSH-сессии. † |
| `adjustment` | `ulong` | Число байтов увеличения разрешённого объёма передачи собеседника в окне приёма этого канала. † |
| `force` | `uchar` | Признак немедленной отправки изменения окна вместо накопления. † |

```c
LIBSSH2_DEPRECATED ( 1.1 . 0 , "Use libssh2_channel_receive_window_adjust2()" ) LIBSSH2_API unsigned long libssh2_channel_receive_window_adjust ( LIBSSH2_CHANNEL * channel , unsigned long adjustment , unsigned char force )
```

libssh2_channel_receive_window_adjust (устарело, не используйте!)

Настройте окно приема для канала с помощью регулировочных byte. Если сумма, подлежащая корректировке, меньше LIBSSH2_CHANNEL_MINADJUST, а принудительное значение равно 0, сумма корректировки будет поставлена ​​в очередь для следующего packet.

Возвращает новый размер окна приема (в понимании удаленной стороны).
Обратите внимание, что он также может вернуть EAGAIN, что очень глупо.

**Нативный результат:** `( 1.1 . 0 , "Use libssh2_channel_receive_window_adjust2()" ) unsigned long`.

**Форма вызова `libssh2_channel_receive_window_adjust`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [channel.c:1946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-1946)

Источник: [channel.c:1934](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L1934) · [libssh2.h:961](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L961) · [channel.c:1934](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/channel.c#L1934)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_receive_window_adjust](https://libssh2.org/libssh2_channel_receive_window_adjust.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_557b5bc57d5cd720"></a>
## `libssh2_channel_receive_window_adjust2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Логический канал внутри SSH-сессии. † |
| `adjustment` | `ulong` | Число байтов увеличения разрешённого объёма передачи собеседника в окне приёма этого канала. † |
| `force` | `uchar` | Признак немедленной отправки изменения окна вместо накопления. † |
| `storewindow` | `@uint` | Принимает результирующий размер окна приёма канала. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_channel_receive_window_adjust2 ( LIBSSH2_CHANNEL * channel , unsigned long adjustment , unsigned char force , unsigned int * storewindow )
```

libssh2_channel_receive_window_adjust2

Настройте окно приема для канала с помощью регулировочных byte. Если сумма, подлежащая корректировке, меньше LIBSSH2_CHANNEL_MINADJUST, а принудительное значение равно 0, сумма корректировки будет поставлена ​​в очередь для следующего packet.

Сохраняет новый размер окна приема в данных, на которые указывает 'window'.

Возвращает error code "normal": 0 — в случае успеха, отрицательный — в случае неудачи.

**Нативный результат:** `int`.

**Форма вызова [`libssh2_channel_receive_window_adjust2`](../net.lm2#L30424):**

```lm2
net\ssh\libssh2\channel_receive_window_adjust2(input_channel input_adjustment input_force input_storewindow)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [channel.c:1979](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-1979)

Источник: [channel.c:1967](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L1967) · [libssh2.h:966](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L966) · [channel.c:1967](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/channel.c#L1967)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_receive_window_adjust2](https://libssh2.org/libssh2_channel_receive_window_adjust2.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_1a92a97867dee381"></a>
## `libssh2_channel_request_auth_agent`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Логический канал внутри SSH-сессии. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_channel_request_auth_agent ( LIBSSH2_CHANNEL * channel )
```

libssh2_channel_request_auth_agent

Запрашивает, чтобы для сеанса была включена переадресация агента. Запрос должен быть отправлен по определенному каналу, который запускает прослушиватель агента на удаленной стороне. После закрытия канала прослушиватель агента продолжает существовать.

**Нативный результат:** `int`.

**Форма вызова [`libssh2_channel_request_auth_agent`](../net.lm2#L31612):**

```lm2
net\ssh\libssh2\channel_request_auth_agent(input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [channel.c:1222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-1222)

Источник: [channel.c:1213](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L1213) · [libssh2.h:883](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L883)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_request_auth_agent](https://libssh2.org/libssh2_channel_request_auth_agent.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_d46838c0bd6285d1"></a>
## `libssh2_channel_request_pty_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Логический канал внутри SSH-сессии. † |
| `term` | `const_char_ptr` | Имя типа терминала, запрашиваемого для удалённого псевдотерминала. † |
| `term_len` | `uint` | Длина или размер данных, на которые ссылается `term`. † |
| `modes` | `const_char_ptr` | Закодированные настройки режимов SSH-терминала для удалённого псевдотерминала. † |
| `modes_len` | `uint` | Длина или размер данных, на которые ссылается `modes`. † |
| `width` | `int` | Запрошенная ширина псевдотерминала в столбцах или высота в строках. † |
| `height` | `int` | Запрошенная ширина псевдотерминала в столбцах или высота в строках. † |
| `width_px` | `int` | Запрошенная ширина или высота псевдотерминала в пикселях. † |
| `height_px` | `int` | Запрошенная ширина или высота псевдотерминала в пикселях. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_channel_request_pty_ex ( LIBSSH2_CHANNEL * channel , const char * term , unsigned int term_len , const char * modes , unsigned int modes_len , int width , int height , int width_px , int height_px )
```

libssh2_channel_request_pty_ex Да... Запросить PTY

**Нативный результат:** `int`.

**Форма вызова [`libssh2_channel_request_pty_ex`](../net.lm2#L30238):**

```lm2
net\ssh\libssh2\channel_request_pty_ex(input_channel input_term input_term_len input_modes input_modes_len input_width input_height input_width_px input_height_px)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [channel.c:1272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-1272)

Источник: [channel.c:1267](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L1267) · [libssh2.h:885](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L885) · [channel.c:1267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/channel.c#L1267)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_request_pty_ex](https://libssh2.org/libssh2_channel_request_pty_ex.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_b28aafd557264b20"></a>
## `libssh2_channel_request_pty_size_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Логический канал внутри SSH-сессии. † |
| `width` | `int` | Запрошенная ширина псевдотерминала в столбцах или высота в строках. † |
| `height` | `int` | Запрошенная ширина псевдотерминала в столбцах или высота в строках. † |
| `width_px` | `int` | Запрошенная ширина или высота псевдотерминала в пикселях. † |
| `height_px` | `int` | Запрошенная ширина или высота псевдотерминала в пикселях. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_channel_request_pty_size_ex ( LIBSSH2_CHANNEL * channel , int width , int height , int width_px , int height_px )
```

**Нативный результат:** `int`.

**Форма вызова [`libssh2_channel_request_pty_size_ex`](../net.lm2#L30340):**

```lm2
net\ssh\libssh2\channel_request_pty_size_ex(input_channel input_width input_height input_width_px input_height_px)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [channel.c:1348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-1348)

Источник: [libssh2.h:901](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L901)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_request_pty_size_ex](https://libssh2.org/libssh2_channel_request_pty_size_ex.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_c7dea1e9c895aacf"></a>
## `libssh2_channel_send_eof`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Логический канал внутри SSH-сессии. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_channel_send_eof ( LIBSSH2_CHANNEL * channel )
```

libssh2_channel_send_eof

Отправить EOF на канал

**Нативный результат:** `int`.

**Форма вызова [`libssh2_channel_send_eof`](../net.lm2#L31618):**

```lm2
net\ssh\libssh2\channel_send_eof(input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [channel.c:2527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-2527)

Источник: [channel.c:2521](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L2521) · [libssh2.h:1042](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1042)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_send_eof](https://libssh2.org/libssh2_channel_send_eof.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_076f159eff9774af"></a>
## `libssh2_channel_set_blocking`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Логический канал внутри SSH-сессии. † |
| `blocking` | `int` | Признак блокирующего ввода-вывода SSH-сеанса или канала. † |

```c
LIBSSH2_API void libssh2_channel_set_blocking ( LIBSSH2_CHANNEL * channel , int blocking )
```

libssh2_channel_set_blocking

Включите или выключите блокировку канала BEHAVIOR. socket останется неблокирующим.

**Нативный результат:** `void`.

**Форма вызова [`libssh2_channel_set_blocking`](../net.lm2#L30250):**

```lm2
net\ssh\libssh2\channel_set_blocking(input_channel input_blocking)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [channel.c:1657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-1657)

Источник: [channel.c:1650](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L1650) · [libssh2.h:992](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L992) · [channel.c:1650](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/channel.c#L1650)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_set_blocking](https://libssh2.org/libssh2_channel_set_blocking.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_a893b43d8abf410e"></a>
## `libssh2_channel_setenv_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Логический канал внутри SSH-сессии. † |
| `varname` | `const_char_ptr` | Имя переменной окружения для установки в удалённом сеансе канала. † |
| `varname_len` | `uint` | Длина или размер данных, на которые ссылается `varname`. † |
| `value` | `const_char_ptr` | Значение переменной окружения для отправки удалённому сеансу. † |
| `value_len` | `uint` | Длина или размер данных, на которые ссылается `value`. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_channel_setenv_ex ( LIBSSH2_CHANNEL * channel , const char * varname , unsigned int varname_len , const char * value , unsigned int value_len )
```

libssh2_channel_setenv_ex

Установите переменную среды перед запросом оболочки/программы/подсистемы

**Нативный результат:** `int`.

**Форма вызова [`libssh2_channel_setenv_ex`](../net.lm2#L30211):**

```lm2
net\ssh\libssh2\channel_setenv_ex(input_channel input_varname input_varname_len input_value input_value_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [channel.c:992](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-992)

Источник: [channel.c:986](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L986) · [libssh2.h:872](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L872) · [channel.c:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/channel.c#L986)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_setenv_ex](https://libssh2.org/libssh2_channel_setenv_ex.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_617e229cdc8a9574"></a>
## `libssh2_channel_signal_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Логический канал внутри SSH-сессии. † |
| `signame` | `const_char_ptr` | Имя сигнала для отправки удалённому процессу канала. † |
| `signame_len` | `size_t` | Длина или размер данных, на которые ссылается `signame`. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_channel_signal_ex ( LIBSSH2_CHANNEL * channel , const char * signame , size_t signame_len )
```

**Нативный результат:** `int`.

**Форма вызова [`libssh2_channel_signal_ex`](../net.lm2#L30174):**

```lm2
net\ssh\libssh2\channel_signal_ex(input_channel input_signame input_signame_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [channel.c:3063](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-3063)

Источник: [libssh2.h:916](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L916)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_signal_ex](https://libssh2.org/libssh2_channel_signal_ex.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_bc98da778b57d7d3"></a>
## `libssh2_channel_wait_closed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Логический канал внутри SSH-сессии. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_channel_wait_closed ( LIBSSH2_CHANNEL * channel )
```

libssh2_channel_wait_closed

Ожидание закрытия канала после EOF

**Нативный результат:** `int`.

**Форма вызова [`libssh2_channel_wait_closed`](../net.lm2#L31624):**

```lm2
net\ssh\libssh2\channel_wait_closed(input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [channel.c:2796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-2796)

Источник: [channel.c:2790](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L2790) · [libssh2.h:1046](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1046)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_wait_closed](https://libssh2.org/libssh2_channel_wait_closed.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_f4f7fb14a0a26456"></a>
## `libssh2_channel_wait_eof`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Логический канал внутри SSH-сессии. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_channel_wait_eof ( LIBSSH2_CHANNEL * channel )
```

libssh2_channel_wait_eof

Ожидаю канал EOF

**Нативный результат:** `int`.

**Форма вызова [`libssh2_channel_wait_eof`](../net.lm2#L31630):**

```lm2
net\ssh\libssh2\channel_wait_eof(input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [channel.c:2635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-2635)

Источник: [channel.c:2629](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L2629) · [libssh2.h:1044](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1044)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_wait_eof](https://libssh2.org/libssh2_channel_wait_eof.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_00a091b3db677d48"></a>
## `libssh2_channel_window_read_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Логический канал внутри SSH-сессии. † |
| `read_avail` | `@ulong` | Принимает число байтов канала, доступных сейчас для чтения. † |
| `window_size_initial` | `@ulong` | Принимает исходно согласованный размер окна управления потоком канала в байтах. † |

**Тип результата LMX:** `ulong`.

```c
LIBSSH2_API unsigned long libssh2_channel_window_read_ex ( LIBSSH2_CHANNEL * channel , unsigned long * read_avail , unsigned long * window_size_initial )
```

**Нативный результат:** `unsigned long`.

**Форма вызова [`libssh2_channel_window_read_ex`](../net.lm2#L30407):**

```lm2
net\ssh\libssh2\channel_window_read_ex(input_channel input_read_avail input_window_size_initial)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [channel.c:2922](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-2922)

Источник: [libssh2.h:952](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L952)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_window_read_ex](https://libssh2.org/libssh2_channel_window_read_ex.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_98c75183f8d2440e"></a>
## `libssh2_channel_window_write_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Логический канал внутри SSH-сессии. † |
| `window_size_initial` | `@ulong` | Принимает исходно согласованный размер окна управления потоком канала в байтах. † |

**Тип результата LMX:** `ulong`.

```c
LIBSSH2_API unsigned long libssh2_channel_window_write_ex ( LIBSSH2_CHANNEL * channel , unsigned long * window_size_initial )
```

libssh2_channel_window_write_ex

Проверить состояние окна записи. Возвращает количество byte, которые можно безопасно записать в канал без блокировки. window_size_initial (если передан) будет заполнен размером начального окна, как определено запросом channel_open.

**Нативный результат:** `unsigned long`.

**Форма вызова [`libssh2_channel_window_write_ex`](../net.lm2#L30393):**

```lm2
net\ssh\libssh2\channel_window_write_ex(input_channel input_window_size_initial)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [channel.c:2978](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-2978)

Источник: [channel.c:2969](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L2969) · [libssh2.h:983](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L983) · [channel.c:2969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/channel.c#L2969)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_window_write_ex](https://libssh2.org/libssh2_channel_window_write_ex.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_33ed26c8697e55d6"></a>
## `libssh2_channel_write_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Логический канал внутри SSH-сессии. † |
| `stream_id` | `int` | Идентификатор потока данных SSH-канала, выбирающий обычные или расширенные данные, например stderr. † |
| `buf` | `const_char_ptr` | Исходные байты для передачи через выбранный поток SSH-канала. † |
| `buflen` | `size_t` | Длина или размер данных, на которые ссылается `buf`. † |

**Тип результата LMX:** `native_ssize_t`.

```c
LIBSSH2_API ssize_t libssh2_channel_write_ex ( LIBSSH2_CHANNEL * channel , int stream_id , const char * buf , size_t buflen )
```

libssh2_channel_write_ex

Отправка данных в канал

**Нативный результат:** `ssize_t`.

**Форма вызова [`libssh2_channel_write_ex`](../net.lm2#L30322):**

```lm2
net\ssh\libssh2\channel_write_ex(input_channel input_stream_id input_buf input_buflen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [channel.c:2476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-2476)

Источник: [channel.c:2470](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L2470) · [libssh2.h:971](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L971) · [channel.c:2470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/channel.c#L2470)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_write_ex](https://libssh2.org/libssh2_channel_write_ex.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_313bc317232d20b7"></a>
## `libssh2_channel_x11_req_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Логический канал внутри SSH-сессии. † |
| `single_connection` | `int` | Признак разрешения только одного соединения запросом перенаправления X11. † |
| `auth_proto` | `const_char_ptr` | Имя протокола аутентификации X11. † |
| `auth_cookie` | `const_char_ptr` | Cookie аутентификации X11, предоставляемое перенаправляемым клиентам. † |
| `screen_number` | `int` | Номер экрана дисплея X11 для перенаправления. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_channel_x11_req_ex ( LIBSSH2_CHANNEL * channel , int single_connection , const char * auth_proto , const char * auth_cookie , int screen_number )
```

libssh2_channel_x11_req_ex Переадресация запроса X11

**Нативный результат:** `int`.

**Форма вызова [`libssh2_channel_x11_req_ex`](../net.lm2#L30305):**

```lm2
net\ssh\libssh2\channel_x11_req_ex(input_channel input_single_connection input_auth_proto input_auth_cookie input_screen_number)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [channel.c:1504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=ru#line-1504)

Источник: [channel.c:1499](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L1499) · [libssh2.h:908](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L908) · [channel.c:1499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/channel.c#L1499)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_channel_x11_req_ex](https://libssh2.org/libssh2_channel_x11_req_ex.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_d2ae6c00b02086bd"></a>
## `libssh2_crypto_engine`

### Аргументы

Без аргументов.

**Тип результата LMX:** `libssh2_crypto_engine_t`.

```c
LIBSSH2_API libssh2_crypto_engine_t libssh2_crypto_engine ( void )
```

**Нативный результат:** `libssh2_crypto_engine_t`.

**Форма вызова [`libssh2_crypto_engine`](../net.lm2#L31527):**

```lm2
net\ssh\libssh2\crypto_engine()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [version.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fversion.c&lang=ru#line-51)

Источник: [libssh2.h:1088](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1088)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_crypto_engine](https://libssh2.org/libssh2_crypto_engine.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_1b35217636878d6a"></a>
## `libssh2_exit`

### Аргументы

Без аргументов.

```c
LIBSSH2_API void libssh2_exit ( void )
```

libssh2_exit()

Выйдите из function libssh2 и освободите всю внутреннюю memory.

**Нативный результат:** `void`.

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

**Форма вызова [`libssh2_exit`](../net.lm2#L31535):**

```lm2
net\ssh\libssh2\exit()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [global.c:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fglobal.c&lang=ru#line-60)

Источник: [libssh2.h:616](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L616) · [libssh2.h:621](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L621) · [sftp.c:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/sftp.c#L302)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_exit](https://libssh2.org/libssh2_exit.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_09cc2e799c91c792"></a>
## `libssh2_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |
| `ptr` | `@` | Память, возвращённая libssh2, для освобождения аллокатором этого сеанса. † |

```c
LIBSSH2_API void libssh2_free ( LIBSSH2_SESSION * session , void * ptr )
```

libssh2_free()

Освободить memory, выделенную предыдущим вызовом function libssh2.

---- Конец кодировки Base64 ----

**Нативный результат:** `void`.

**Форма вызова [`libssh2_free`](../net.lm2#L31136):**

```lm2
net\ssh\libssh2\free(input_session input_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [misc.c:512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fmisc.c&lang=ru#line-512)

Источник: [misc.c:509](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/misc.c#L509) · [libssh2.h:623](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L623) · [libssh2.h:628](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L628) · [misc.c:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/misc.c#L509) · [libssh2.h:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L623)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_free](https://libssh2.org/libssh2_free.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_b29d195275c1b6a0"></a>
## `libssh2_hostkey_hash`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |
| `hash_type` | `int` | Алгоритм хеширования, выбирающий представление отпечатка ключа узла. † |

**Тип результата LMX:** `const_char_ptr`.

```c
LIBSSH2_API const char * libssh2_hostkey_hash ( LIBSSH2_SESSION * session , int hash_type )
```

libssh2_hostkey_hash

Возвращает хэш-подпись. Возвращенный buffer не должен освобождаться. Длина buffer определяется type хеша, т. е. MD5 == 16, SHA1 == 20, SHA256 == 32.

**Нативный результат:** `const char *`.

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

**Форма вызова [`libssh2_hostkey_hash`](../net.lm2#L30974):**

```lm2
net\ssh\libssh2\hostkey_hash(input_session input_hash_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [hostkey.c:1392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fhostkey.c&lang=ru#line-1392)

Источник: [hostkey.c:1383](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/hostkey.c#L1383) · [libssh2.h:684](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L684) · [sftp.c:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/sftp.c#L178) · [hostkey.c:1383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/hostkey.c#L1383)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_hostkey_hash](https://libssh2.org/libssh2_hostkey_hash.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_d2e2a72555aba9ee"></a>
## `libssh2_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `flags` | `int` | Флаги глобальной инициализации libssh2. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_init ( int flags )
```

libssh2_init()

Инициализируйте function libssh2.  Обычно это инициализирует криптобиблиотеку.  Он использует глобальное состояние и не является thread-safe — вы должны убедиться, что эта function не вызывается одновременно.

flag могут быть:
0: Обычная инициализация LIBSSH2_INIT_NO_CRYPTO: Не инициализировать криптобиблиотеку (т.
OPENSSL_add_cipher_algoritms() для OpenSSL

Возвращает 0 в случае успеха или отрицательное значение в случае ошибки.

**Нативный результат:** `int`.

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

**Форма вызова [`libssh2_init`](../net.lm2#L30003):**

```lm2
net\ssh\libssh2\init(input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [global.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fglobal.c&lang=ru#line-47)

Источник: [libssh2.h:600](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L600) · [libssh2.h:614](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L614) · [sftp.c:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/sftp.c#L130) · [libssh2.h:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L600)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_init](https://libssh2.org/libssh2_init.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_922b44198dec93cf"></a>
## `libssh2_keepalive_config`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |
| `want_reply` | `int` | Признак запроса ответа собеседника SSH на сообщения keepalive. † |
| `interval` | `uint` | Интервал SSH keepalive в секундах. † |

```c
LIBSSH2_API void libssh2_keepalive_config ( LIBSSH2_SESSION * session , int want_reply , unsigned int interval )
```

libssh2_keepalive_config()

Установите, как часто следует отправлять сообщения поддержки активности.  WANT_REPLY указывает, должны ли сообщения поддержки активности запрашивать ответ от сервера.  INTERVAL — это количество секунд, которое может пройти без каких-либо операций ввода-вывода. Используйте 0 (по умолчанию), чтобы отключить проверки активности.  Чтобы избежать некоторых угловых случаев цикла занятости, если вы укажете интервал 1, он будет обрабатываться как 2.

Обратите внимание, что неблокирующие приложения отвечают за отправку сообщений поддержки активности с помощью libssh2_keepalive_send().

Поддерживающая жизнь штука.

**Нативный результат:** `void`.

**Форма вызова [`libssh2_keepalive_config`](../net.lm2#L31091):**

```lm2
net\ssh\libssh2\keepalive_config(input_session input_want_reply input_interval)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [keepalive.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fkeepalive.c&lang=ru#line-46)

Источник: [keepalive.c:43](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/keepalive.c#L43) · [libssh2.h:1459](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1459) · [libssh2.h:1472](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1472) · [keepalive.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/keepalive.c#L43) · [libssh2.h:1459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1459)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_keepalive_config](https://libssh2.org/libssh2_keepalive_config.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_b3e06160e6e38e7b"></a>
## `libssh2_keepalive_send`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |
| `seconds_to_next` | `@int` | Принимает число секунд до следующей отправки keepalive. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_keepalive_send ( LIBSSH2_SESSION * session , int * seconds_to_next )
```

libssh2_keepalive_send()

При необходимости отправьте сообщение поддержки активности.  SECONDS_TO_NEXT указывает, сколько секунд вы можете спать после этого звонка, прежде чем вам нужно будет позвонить еще раз.  Возвращает 0 в случае успеха или LIBSSH2_ERROR_SOCKET_SEND в случае ошибок ввода-вывода.

**Нативный результат:** `int`.

**Форма вызова [`libssh2_keepalive_send`](../net.lm2#L31163):**

```lm2
net\ssh\libssh2\keepalive_send(input_session input_seconds_to_next)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [keepalive.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fkeepalive.c&lang=ru#line-58)

Источник: [libssh2.h:1476](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1476) · [libssh2.h:1484](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1484) · [libssh2.h:1476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1476)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_keepalive_send](https://libssh2.org/libssh2_keepalive_send.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_25c6910a61a3edcb"></a>
## `libssh2_knownhost_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hosts` | `@LIBSSH2_KNOWNHOSTS` | Коллекция известных ключей SSH-серверов. † |
| `host` | `const_char_ptr` | Имя узла или сетевой адрес другой стороны соединения. † |
| `salt` | `const_char_ptr` | Соль для хешированного имени известного узла. † |
| `key` | `const_char_ptr` | Данные открытого ключа узла сервера для сохранения или сравнения. † |
| `keylen` | `size_t` | Длина или размер данных, на которые ссылается `key`. † |
| `typemask` | `int` | Маска, описывающая хеширование имени узла, кодирование ключа и алгоритм открытого ключа. † |
| `store` | `@@struct_libssh2_knownhost` | Принимает запись известного узла, добавленную или выбранную операцией. † |

**Тип результата LMX:** `int`.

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

**Нативный результат:** `int`.

**Форма вызова [`libssh2_knownhost_add`](../net.lm2#L30474):**

```lm2
net\ssh\libssh2\knownhost_add(input_hosts input_host input_salt input_key input_keylen input_typemask input_store)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [knownhost.c:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=ru#line-284)

Источник: [knownhost.c:261](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/knownhost.c#L261) · [libssh2.h:1158](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1158) · [knownhost.c:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/knownhost.c#L261)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_knownhost_add](https://libssh2.org/libssh2_knownhost_add.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_b36be01363a6c0ad"></a>
## `libssh2_knownhost_addc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hosts` | `@LIBSSH2_KNOWNHOSTS` | Коллекция известных ключей SSH-серверов. † |
| `host` | `const_char_ptr` | Имя узла или сетевой адрес другой стороны соединения. † |
| `salt` | `const_char_ptr` | Соль для хешированного имени известного узла. † |
| `key` | `const_char_ptr` | Данные открытого ключа узла сервера для сохранения или сравнения. † |
| `keylen` | `size_t` | Длина или размер данных, на которые ссылается `key`. † |
| `comment` | `const_char_ptr` | Текст комментария, присоединяемого к сохранённой записи известного узла. † |
| `commentlen` | `size_t` | Длина или размер данных, на которые ссылается `comment`. † |
| `typemask` | `int` | Маска, описывающая хеширование имени узла, кодирование ключа и алгоритм открытого ключа. † |
| `store` | `@@struct_libssh2_knownhost` | Принимает запись известного узла, добавленную или выбранную операцией. † |

**Тип результата LMX:** `int`.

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

**Нативный результат:** `int`.

**Форма вызова [`libssh2_knownhost_addc`](../net.lm2#L30451):**

```lm2
net\ssh\libssh2\knownhost_addc(input_hosts input_host input_salt input_key input_keylen input_comment input_commentlen input_typemask input_store)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [knownhost.c:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=ru#line-322)

Источник: [knownhost.c:294](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/knownhost.c#L294) · [libssh2.h:1164](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1164) · [libssh2.h:1192](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1192) · [knownhost.c:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/knownhost.c#L294) · [libssh2.h:1164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1164)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_knownhost_addc](https://libssh2.org/libssh2_knownhost_addc.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_7dabfdfc1ca7606c"></a>
## `libssh2_knownhost_check`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hosts` | `@LIBSSH2_KNOWNHOSTS` | Коллекция известных ключей SSH-серверов. † |
| `host` | `const_char_ptr` | Имя узла или сетевой адрес другой стороны соединения. † |
| `key` | `const_char_ptr` | Данные открытого ключа узла сервера для сохранения или сравнения. † |
| `keylen` | `size_t` | Длина или размер данных, на которые ссылается `key`. † |
| `typemask` | `int` | Маска, описывающая хеширование имени узла, кодирование ключа и алгоритм открытого ключа. † |
| `knownhost` | `@@struct_libssh2_knownhost` | Принимает совпадающую или конфликтующую запись известного узла, найденную при проверке. † |

**Тип результата LMX:** `int`.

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

**Форма вызова [`libssh2_knownhost_check`](../net.lm2#L30497):**

```lm2
net\ssh\libssh2\knownhost_check(input_hosts input_host input_key input_keylen input_typemask input_knownhost)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [knownhost.c:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=ru#line-518)

Источник: [knownhost.c:499](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/knownhost.c#L499) · [libssh2.h:1199](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1199) · [libssh2.h:1224](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1224) · [knownhost.c:499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/knownhost.c#L499) · [libssh2.h:1199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1199)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_knownhost_check](https://libssh2.org/libssh2_knownhost_check.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_4bf9e2b984771692"></a>
## `libssh2_knownhost_checkp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hosts` | `@LIBSSH2_KNOWNHOSTS` | Коллекция известных ключей SSH-серверов. † |
| `host` | `const_char_ptr` | Имя узла или сетевой адрес другой стороны соединения. † |
| `port` | `int` | Номер сетевого порта конечной точки. † |
| `key` | `const_char_ptr` | Данные открытого ключа узла сервера для сохранения или сравнения. † |
| `keylen` | `size_t` | Длина или размер данных, на которые ссылается `key`. † |
| `typemask` | `int` | Маска, описывающая хеширование имени узла, кодирование ключа и алгоритм открытого ключа. † |
| `knownhost` | `@@struct_libssh2_knownhost` | Принимает совпадающую или конфликтующую запись известного узла, найденную при проверке. † |

**Тип результата LMX:** `int`.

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

**Форма вызова [`libssh2_knownhost_checkp`](../net.lm2#L30546):**

```lm2
net\ssh\libssh2\knownhost_checkp(input_hosts input_host input_port input_key input_keylen input_typemask input_knownhost)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [knownhost.c:551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=ru#line-551)

Источник: [knownhost.c:527](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/knownhost.c#L527) · [libssh2.h:1229](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1229) · [libssh2.h:1232](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1232) · [ssh2_exec.c:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/ssh2_exec.c#L178) · [knownhost.c:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/knownhost.c#L527) · [libssh2.h:1229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1229)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_knownhost_checkp](https://libssh2.org/libssh2_knownhost_checkp.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_2bfbf83ba1fdf475"></a>
## `libssh2_knownhost_del`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hosts` | `@LIBSSH2_KNOWNHOSTS` | Коллекция известных ключей SSH-серверов. † |
| `entry` | `@struct_libssh2_knownhost` | Запись известного узла как предыдущая запись обхода либо выбранная запись для удаления или сериализации. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_knownhost_del ( LIBSSH2_KNOWNHOSTS * hosts , struct libssh2_knownhost * entry )
```

libssh2_knownhost_del()

Удалить хост из коллекции известных хостов. Структура 'entry' извлекается путем вызова libssh2_knownhost_check().

libssh2_knownhost_del

Remove хоста из коллекции известных хостов.

**Нативный результат:** `int`.

**Форма вызова [`libssh2_knownhost_del`](../net.lm2#L30592):**

```lm2
net\ssh\libssh2\knownhost_del(input_hosts input_entry)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [knownhost.c:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=ru#line-569)

Источник: [knownhost.c:562](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/knownhost.c#L562) · [libssh2.h:1238](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1238) · [libssh2.h:1246](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1246) · [knownhost.c:562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/knownhost.c#L562) · [libssh2.h:1238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1238)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_knownhost_del](https://libssh2.org/libssh2_knownhost_del.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_16a9392296e547b5"></a>
## `libssh2_knownhost_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hosts` | `@LIBSSH2_KNOWNHOSTS` | Коллекция известных ключей SSH-серверов. † |

```c
LIBSSH2_API void libssh2_knownhost_free ( LIBSSH2_KNOWNHOSTS * hosts )
```

libssh2_knownhost_free()

Бесплатная целая коллекция известных хостов.

libssh2_knownhost_free

Бесплатная целая коллекция известных хостов.

**Нативный результат:** `void`.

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

**Форма вызова [`libssh2_knownhost_free`](../net.lm2#L31640):**

```lm2
net\ssh\libssh2\knownhost_free(input_hosts)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [knownhost.c:602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=ru#line-602)

Источник: [knownhost.c:595](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/knownhost.c#L595) · [libssh2.h:1249](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1249) · [libssh2.h:1256](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1256) · [ssh2_exec.c:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/ssh2_exec.c#L197)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_knownhost_free](https://libssh2.org/libssh2_knownhost_free.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_df235e6d19d02f1c"></a>
## `libssh2_knownhost_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hosts` | `@LIBSSH2_KNOWNHOSTS` | Коллекция известных ключей SSH-серверов. † |
| `store` | `@@struct_libssh2_knownhost` | Принимает запись известного узла, добавленную или выбранную операцией. † |
| `prev` | `@struct_libssh2_knownhost` | Запись известного узла как предыдущая запись обхода либо выбранная запись для удаления или сериализации. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_knownhost_get ( LIBSSH2_KNOWNHOSTS * hosts , struct libssh2_knownhost * * store , struct libssh2_knownhost * prev )
```

libssh2_knownhost_get()

Просмотрите внутренний список известных хостов. Передайте NULL 'prev', чтобы получить первый. Или передайте pointer на ранее возвращенный, чтобы получить следующий.

libssh2_knownhost_get

Просмотрите внутренний список известных хостов. Передайте NULL 'prev', чтобы получить первый.

**Результат:** 0, если в 'store'
1  был сохранен точный хост, если конец хостов [отрицательный] при ошибках

**Форма вызова [`libssh2_knownhost_get`](../net.lm2#L30579):**

```lm2
net\ssh\libssh2\knownhost_get(input_hosts input_store input_prev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [knownhost.c:1257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=ru#line-1257)

Источник: [knownhost.c:1245](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/knownhost.c#L1245) · [libssh2.h:1319](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1319) · [libssh2.h:1332](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1332) · [knownhost.c:1245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/knownhost.c#L1245) · [libssh2.h:1319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1319)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_knownhost_get](https://libssh2.org/libssh2_knownhost_get.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_6c838e22d303555a"></a>
## `libssh2_knownhost_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |

**Тип результата LMX:** `@LIBSSH2_KNOWNHOSTS`.

```c
LIBSSH2_API LIBSSH2_KNOWNHOSTS * libssh2_knownhost_init ( LIBSSH2_SESSION * session )
```

libssh2_knownhost_init()

Инициализировать коллекцию известных хостов. Возвращает pointer на коллекцию.

libssh2_knownhost_init

Инициализировать коллекцию известных хостов. Возвращает pointer на коллекцию.

**Нативный результат:** `LIBSSH2_KNOWNHOSTS *`.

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

**Форма вызова [`libssh2_knownhost_init`](../net.lm2#L31754):**

```lm2
net\ssh\libssh2\knownhost_init(input_session)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [knownhost.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=ru#line-94)

Источник: [knownhost.c:87](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/knownhost.c#L87) · [libssh2.h:1103](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1103) · [libssh2.h:1110](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1110) · [ssh2_exec.c:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/ssh2_exec.c#L161)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_knownhost_init](https://libssh2.org/libssh2_knownhost_init.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_fb03d0be8dc139a2"></a>
## `libssh2_knownhost_readfile`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hosts` | `@LIBSSH2_KNOWNHOSTS` | Коллекция известных ключей SSH-серверов. † |
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `type` | `int` | Выбор формата файла известных узлов, например OpenSSH. † |

**Тип результата LMX:** `int`.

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

**Нативный результат:** `int`.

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

**Форма вызова [`libssh2_knownhost_readfile`](../net.lm2#L30512):**

```lm2
net\ssh\libssh2\knownhost_readfile(input_hosts input_filename input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [knownhost.c:960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=ru#line-960)

Источник: [knownhost.c:950](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/knownhost.c#L950) · [libssh2.h:1270](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1270) · [libssh2.h:1284](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1284) · [ssh2_exec.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/ssh2_exec.c#L168) · [knownhost.c:950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/knownhost.c#L950) · [libssh2.h:1270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1270)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_knownhost_readfile](https://libssh2.org/libssh2_knownhost_readfile.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_3d2af56b34609659"></a>
## `libssh2_knownhost_readline`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hosts` | `@LIBSSH2_KNOWNHOSTS` | Коллекция известных ключей SSH-серверов. † |
| `line` | `const_char_ptr` | Одна сериализованная запись известного узла для разбора. † |
| `len` | `size_t` | Длина входной строки известного узла в байтах. † |
| `type` | `int` | Выбор формата файла известных узлов, например OpenSSH. † |

**Тип результата LMX:** `int`.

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

**Нативный результат:** `int`.

**Форма вызова [`libssh2_knownhost_readline`](../net.lm2#L30563):**

```lm2
net\ssh\libssh2\knownhost_readline(input_hosts input_line input_len input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [knownhost.c:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=ru#line-879)

Источник: [knownhost.c:850](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/knownhost.c#L850) · [libssh2.h:1258](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1258) · [libssh2.h:1267](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1267) · [knownhost.c:850](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/knownhost.c#L850) · [libssh2.h:1258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1258)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_knownhost_readline](https://libssh2.org/libssh2_knownhost_readline.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_2c138bfd0cd9a675"></a>
## `libssh2_knownhost_writefile`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hosts` | `@LIBSSH2_KNOWNHOSTS` | Коллекция известных ключей SSH-серверов. † |
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `type` | `int` | Выбор формата файла известных узлов, например OpenSSH. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_knownhost_writefile ( LIBSSH2_KNOWNHOSTS * hosts , const char * filename , int type )
```

libssh2_knownhost_writefile()

Запишите пары хост+ключ в данный файл.

В настоящее время эта реализация знает только один 'type' (openssh), все остальные зарезервированы для использования в будущем.

libssh2_knownhost_writefile

Запишите пары хост+ключ в данный файл.

**Нативный результат:** `int`.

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

**Форма вызова [`libssh2_knownhost_writefile`](../net.lm2#L30520):**

```lm2
net\ssh\libssh2\knownhost_writefile(input_hosts input_filename input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [knownhost.c:1200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=ru#line-1200)

Источник: [knownhost.c:1194](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/knownhost.c#L1194) · [libssh2.h:1306](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1306) · [libssh2.h:1316](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1316) · [ssh2_exec.c:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/ssh2_exec.c#L172) · [knownhost.c:1194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/knownhost.c#L1194) · [libssh2.h:1306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1306)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_knownhost_writefile](https://libssh2.org/libssh2_knownhost_writefile.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_959f615e4685c70b"></a>
## `libssh2_knownhost_writeline`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hosts` | `@LIBSSH2_KNOWNHOSTS` | Коллекция известных ключей SSH-серверов. † |
| `known` | `@struct_libssh2_knownhost` | Запись известного узла как предыдущая запись обхода либо выбранная запись для удаления или сериализации. † |
| `buffer` | `@char` | Место записи сериализованной строки известного узла. † |
| `buflen` | `size_t` | Вместимость буфера выходной строки в байтах. † |
| `outlen` | `@size_t` | Объём записанных данных. |
| `type` | `int` | Выбор формата файла известных узлов, например OpenSSH. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_knownhost_writeline ( LIBSSH2_KNOWNHOSTS * hosts , struct libssh2_knownhost * known , char * buffer , size_t buflen , size_t * outlen , int type )
```

libssh2_knownhost_writeline()

Попросите libssh2 преобразовать известный хост в выходную строку для хранения.

Обратите внимание, что эта function возвращает LIBSSH2_ERROR_BUFFER_TOO_SMALL, если данный output buffer слишком мал для хранения желаемого вывода.

В настоящее время эта реализация знает только один 'type' (openssh), все остальные зарезервированы для использования в будущем.

**Нативный результат:** `int`.

**Форма вызова [`libssh2_knownhost_writeline`](../net.lm2#L30613):**

```lm2
net\ssh\libssh2\knownhost_writeline(input_hosts input_known input_buffer input_buflen input_outlen input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [knownhost.c:1177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=ru#line-1177)

Источник: [libssh2.h:1287](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1287) · [libssh2.h:1300](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1300) · [libssh2.h:1287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1287) · [libssh2.h:1303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1303)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_knownhost_writeline](https://libssh2.org/libssh2_knownhost_writeline.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_11a50de4e7a9fece"></a>
## `libssh2_poll`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fds` | `@LIBSSH2_POLLFD` | Записи дескрипторов SSH-каналов, слушателей или сокетов с запрошенными событиями и возвращаемыми битами готовности. † |
| `nfds` | `uint` | Количество элементов `fds`. † |
| `timeout` | `long` | Предельное ожидание poll в миллисекундах. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_poll ( LIBSSH2_POLLFD * fds , unsigned int nfds , long timeout )
```

libssh2_poll

Опрос socket, каналов и прослушивателей на предмет активности

**Нативный результат:** `int`.

**Форма вызова [`libssh2_poll`](../net.lm2#L30628):**

```lm2
net\ssh\libssh2\poll(input_fds input_nfds input_timeout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [session.c:1596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1596)

Источник: [session.c:1590](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1590) · [libssh2.h:820](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L820) · [session.c:1590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/session.c#L1590)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_poll](https://libssh2.org/libssh2_poll.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_ced40319b1b973c0"></a>
## `libssh2_poll_channel_read`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Логический канал внутри SSH-сессии. † |
| `extended` | `int` | Выбирает проверку расширенных данных канала вместо обычного потока данных. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_poll_channel_read ( LIBSSH2_CHANNEL * channel , int extended )
```

libssh2_poll_channel_read

Возвращает 0, если на канале не ожидаются данные, и не 0, если данные доступны.

**Нативный результат:** `int`.

**Форма вызова [`libssh2_poll_channel_read`](../net.lm2#L30262):**

```lm2
net\ssh\libssh2\poll_channel_read(input_channel input_extended)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [session.c:1532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1532)

Источник: [session.c:1525](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1525) · [libssh2.h:948](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L948) · [session.c:1525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/session.c#L1525)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_poll_channel_read](https://libssh2.org/libssh2_poll_channel_read.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_c8fc0a4d736106dd"></a>
## `libssh2_publickey_add_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pkey` | `@LIBSSH2_PUBLICKEY` | Состояние подсистемы открытых ключей SSH для регистрации, удаления и перечисления открытых ключей на сервере. † |
| `name` | `const_uchar_ptr` | Имя алгоритма открытого ключа SSH, связанное с двоичными данными ключа. † |
| `name_len` | `ulong` | Длина или размер данных, на которые ссылается `name`. † |
| `blob` | `const_uchar_ptr` | Закодированные данные открытого ключа для регистрации или удаления на сервере. † |
| `blob_len` | `ulong` | Длина или размер данных, на которые ссылается `blob`. † |
| `overwrite` | `char` | Признак разрешения замены существующего совпадающего ключа на сервере. † |
| `num_attrs` | `ulong` | Количество элементов `attrs`. † |
| `attrs` | `const_libssh2_publickey_attribute_array` | Записи атрибутов с именами, значениями и признаками обязательности для регистрации открытого ключа. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_publickey_add_ex ( LIBSSH2_PUBLICKEY * pkey , const unsigned char * name , unsigned long name_len , const unsigned char * blob , unsigned long blob_len , char overwrite , unsigned long num_attrs , const libssh2_publickey_attribute attrs [ ] )
```

libssh2_publickey_add_ex

Добавить новую запись public key

**Нативный результат:** `int`.

**Форма вызова [`libssh2_publickey_add_ex`](../net.lm2#L30653):**

```lm2
net\ssh\libssh2\publickey_add_ex(input_pkey input_name input_name_len input_blob input_blob_len input_overwrite input_num_attrs input_attrs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [publickey.c:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fpublickey.c&lang=ru#line-589)

Источник: [publickey.c:583](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/publickey.c#L583) · [libssh2_publickey.h:90](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_publickey.h#L90) · [publickey.c:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/publickey.c#L583)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_publickey_add_ex](https://libssh2.org/libssh2_publickey_add_ex.html) · [Репозиторий: libssh2: libssh2_publickey_add_ex](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_publickey.h#L90)


<a id="method-capi_46bcbc15085bfab4"></a>
## `libssh2_publickey_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |

**Тип результата LMX:** `@LIBSSH2_PUBLICKEY`.

```c
LIBSSH2_API LIBSSH2_PUBLICKEY * libssh2_publickey_init ( LIBSSH2_SESSION * session )
```

Подсистема открытых ключей

libssh2_publickey_init

Запуск подсистемы открытых ключей

**Нативный результат:** `LIBSSH2_PUBLICKEY *`.

**Форма вызова [`libssh2_publickey_init`](../net.lm2#L31764):**

```lm2
net\ssh\libssh2\publickey_init(input_session)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [publickey.c:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fpublickey.c&lang=ru#line-572)

Источник: [publickey.c:566](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/publickey.c#L566) · [libssh2_publickey.h:85](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_publickey.h#L85) · [libssh2_publickey.h:87](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_publickey.h#L87)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_publickey_init](https://libssh2.org/libssh2_publickey_init.html) · [Репозиторий: libssh2: libssh2_publickey_init](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_publickey.h#L87)


<a id="method-capi_b5dba35622047202"></a>
## `libssh2_publickey_list_fetch`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pkey` | `@LIBSSH2_PUBLICKEY` | Состояние подсистемы открытых ключей SSH для регистрации, удаления и перечисления открытых ключей на сервере. † |
| `num_keys` | `@ulong` | Принимает число записей открытых ключей, возвращённых сервером. † |
| `pkey_list` | `@@libssh2_publickey_list` | Принимает массив открытых ключей сервера и их атрибутов. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_publickey_list_fetch ( LIBSSH2_PUBLICKEY * pkey , unsigned long * num_keys , libssh2_publickey_list * * pkey_list )
```

libssh2_publickey_list_fetch Получить список поддерживаемых public key с сервера.

**Нативный результат:** `int`.

**Форма вызова [`libssh2_publickey_list_fetch`](../net.lm2#L30700):**

```lm2
net\ssh\libssh2\publickey_list_fetch(input_pkey input_num_keys input_pkey_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [publickey.c:822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fpublickey.c&lang=ru#line-822)

Источник: [publickey.c:818](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/publickey.c#L818) · [libssh2_publickey.h:115](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_publickey.h#L115) · [publickey.c:818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/publickey.c#L818)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_publickey_list_fetch](https://libssh2.org/libssh2_publickey_list_fetch.html) · [Репозиторий: libssh2: libssh2_publickey_list_fetch](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_publickey.h#L115)


<a id="method-capi_12c83ff6bd789d63"></a>
## `libssh2_publickey_list_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pkey` | `@LIBSSH2_PUBLICKEY` | Состояние подсистемы открытых ключей SSH для регистрации, удаления и перечисления открытых ключей на сервере. † |
| `pkey_list` | `@libssh2_publickey_list` | Ранее полученный список открытых ключей, память которого освобождается. † |

```c
LIBSSH2_API void libssh2_publickey_list_free ( LIBSSH2_PUBLICKEY * pkey , libssh2_publickey_list * pkey_list )
```

libssh2_publickey_list_free Освободить ранее полученный список public key.

**Нативный результат:** `void`.

**Форма вызова [`libssh2_publickey_list_free`](../net.lm2#L30685):**

```lm2
net\ssh\libssh2\publickey_list_free(input_pkey input_pkey_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [publickey.c:1222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fpublickey.c&lang=ru#line-1222)

Источник: [publickey.c:1218](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/publickey.c#L1218) · [libssh2_publickey.h:119](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_publickey.h#L119) · [publickey.c:1218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/publickey.c#L1218)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_publickey_list_free](https://libssh2.org/libssh2_publickey_list_free.html) · [Репозиторий: libssh2: libssh2_publickey_list_free](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_publickey.h#L119)


<a id="method-capi_787cf16e0a8d3973"></a>
## `libssh2_publickey_remove_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pkey` | `@LIBSSH2_PUBLICKEY` | Состояние подсистемы открытых ключей SSH для регистрации, удаления и перечисления открытых ключей на сервере. † |
| `name` | `const_uchar_ptr` | Имя алгоритма открытого ключа SSH, связанное с двоичными данными ключа. † |
| `name_len` | `ulong` | Длина или размер данных, на которые ссылается `name`. † |
| `blob` | `const_uchar_ptr` | Закодированные данные открытого ключа для регистрации или удаления на сервере. † |
| `blob_len` | `ulong` | Длина или размер данных, на которые ссылается `blob`. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_publickey_remove_ex ( LIBSSH2_PUBLICKEY * pkey , const unsigned char * name , unsigned long name_len , const unsigned char * blob , unsigned long blob_len )
```

libssh2_publickey_remove_ex Удалите существующий открытый ключ, чтобы с его помощью больше нельзя было выполнять аутентификацию.

**Нативный результат:** `int`.

**Форма вызова [`libssh2_publickey_remove_ex`](../net.lm2#L30673):**

```lm2
net\ssh\libssh2\publickey_remove_ex(input_pkey input_name input_name_len input_blob input_blob_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [publickey.c:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fpublickey.c&lang=ru#line-737)

Источник: [publickey.c:732](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/publickey.c#L732) · [libssh2_publickey.h:104](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_publickey.h#L104) · [publickey.c:732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/publickey.c#L732)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_publickey_remove_ex](https://libssh2.org/libssh2_publickey_remove_ex.html) · [Репозиторий: libssh2: libssh2_publickey_remove_ex](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_publickey.h#L104)


<a id="method-capi_4a312f4dbe0b3300"></a>
## `libssh2_publickey_shutdown`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pkey` | `@LIBSSH2_PUBLICKEY` | Состояние подсистемы открытых ключей SSH для регистрации, удаления и перечисления открытых ключей на сервере. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_publickey_shutdown ( LIBSSH2_PUBLICKEY * pkey )
```

libssh2_publickey_shutdown Завершите работу подсистемы открытых ключей.

**Нативный результат:** `int`.

**Форма вызова [`libssh2_publickey_shutdown`](../net.lm2#L31672):**

```lm2
net\ssh\libssh2\publickey_shutdown(input_pkey)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [publickey.c:1248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fpublickey.c&lang=ru#line-1248)

Источник: [publickey.c:1244](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/publickey.c#L1244) · [libssh2_publickey.h:122](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_publickey.h#L122) · [publickey.c:1244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/publickey.c#L1244)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_publickey_shutdown](https://libssh2.org/libssh2_publickey_shutdown.html) · [Репозиторий: libssh2: libssh2_publickey_shutdown](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_publickey.h#L122)


<a id="method-capi_f28f18025ebd8d5b"></a>
## `libssh2_scp_recv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `sb` | `@struct_stat` | Принимает метаданные удалённого файла, объявленные отправителем SCP. † |

```c
LIBSSH2_DEPRECATED ( 1.7 . 0 , "Use libssh2_scp_recv2()" ) LIBSSH2_API LIBSSH2_CHANNEL * libssh2_scp_recv ( LIBSSH2_SESSION * session , const char * path , struct stat * sb )
```

libssh2_scp_recv

устарел

Откройте канал и запросите удаленный файл через SCP.  При этом принимаются файлы размером более 2 GB, , но невозможно сообщить правильный размер на платформах, где member st_size структуры stat ограничен 2 GB (e.g. окна).

**Нативный результат:** `( 1.7 . 0 , "Use libssh2_scp_recv2()" ) LIBSSH2_CHANNEL *`.

**Форма вызова `libssh2_scp_recv`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [scp.c:807](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fscp.c&lang=ru#line-807)

Источник: [scp.c:796](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/scp.c#L796) · [libssh2.h:1051](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1051) · [scp.c:796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/scp.c#L796)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SCP (утилита)](https://ru.wikipedia.org/wiki/SCP_%28%D1%83%D1%82%D0%B8%D0%BB%D0%B8%D1%82%D0%B0%29) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_scp_recv](https://libssh2.org/libssh2_scp_recv.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_10b582d6f0c5d488"></a>
## `libssh2_scp_recv2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `sb` | `@libssh2_struct_stat` | Принимает метаданные удалённого файла, объявленные отправителем SCP. † |

**Тип результата LMX:** `@LIBSSH2_CHANNEL`.

```c
LIBSSH2_API LIBSSH2_CHANNEL * libssh2_scp_recv2 ( LIBSSH2_SESSION * session , const char * path , libssh2_struct_stat * sb )
```

Используйте libssh2_scp_recv2() для поддержки больших (> 2 ГБ) файлов в Windows.

libssh2_scp_recv2

Откройте канал и запросите удаленный файл через SCP.  Это поддерживает файлы размером > 2 ГБ на платформах, которые это поддерживают.

**Нативный результат:** `LIBSSH2_CHANNEL *`.

**Форма вызова [`libssh2_scp_recv2`](../net.lm2#L30825):**

```lm2
net\ssh\libssh2\scp_recv2(input_session input_path input_sb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [scp.c:842](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fscp.c&lang=ru#line-842)

Источник: [scp.c:834](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/scp.c#L834) · [libssh2.h:1055](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1055) · [libssh2.h:1056](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1056) · [scp.c:834](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/scp.c#L834) · [libssh2.h:1055](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1055)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SCP (утилита)](https://ru.wikipedia.org/wiki/SCP_%28%D1%83%D1%82%D0%B8%D0%BB%D0%B8%D1%82%D0%B0%29) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_scp_recv2](https://libssh2.org/libssh2_scp_recv2.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_f7c5ff43bfaa6a6e"></a>
## `libssh2_scp_send64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `mode` | `int` | Биты прав POSIX для передаваемого удалённого файла. † |
| `size` | `libssh2_int64_t` | Полный размер содержимого файла, объявляемый получателю SCP, в байтах. † |
| `mtime` | `time_t` | Время изменения файла для записи времён SCP, в секундах Unix. † |
| `atime` | `time_t` | Время доступа к файлу для записи времён SCP, в секундах Unix. † |

**Тип результата LMX:** `@LIBSSH2_CHANNEL`.

```c
LIBSSH2_API LIBSSH2_CHANNEL * libssh2_scp_send64 ( LIBSSH2_SESSION * session , const char * path , int mode , libssh2_int64_t size , time_t mtime , time_t atime )
```

libssh2_scp_send64

Отправьте файл с помощью SCP.

**Нативный результат:** `LIBSSH2_CHANNEL *`.

**Форма вызова [`libssh2_scp_send64`](../net.lm2#L30770):**

```lm2
net\ssh\libssh2\scp_send64(input_session input_path input_mode input_size input_mtime input_atime)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [scp.c:1178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fscp.c&lang=ru#line-1178)

Источник: [scp.c:1172](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/scp.c#L1172) · [libssh2.h:1064](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1064) · [scp.c:1172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/scp.c#L1172)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SCP (утилита)](https://ru.wikipedia.org/wiki/SCP_%28%D1%83%D1%82%D0%B8%D0%BB%D0%B8%D1%82%D0%B0%29) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_scp_send64](https://libssh2.org/libssh2_scp_send64.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_bdd56adb547cf008"></a>
## `libssh2_scp_send_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `mode` | `int` | Биты прав POSIX для передаваемого удалённого файла. † |
| `size` | `size_t` | Полный размер содержимого файла, объявляемый получателю SCP, в байтах. † |
| `mtime` | `long` | Время изменения файла для записи времён SCP, в секундах Unix. † |
| `atime` | `long` | Время доступа к файлу для записи времён SCP, в секундах Unix. † |

**Тип результата LMX:** `@LIBSSH2_CHANNEL`.

```c
LIBSSH2_API LIBSSH2_CHANNEL * libssh2_scp_send_ex ( LIBSSH2_SESSION * session , const char * path , int mode , size_t size , long mtime , long atime )
```

libssh2_scp_send_ex

Отправьте файл, используя SCP. Старый API.

**Нативный результат:** `LIBSSH2_CHANNEL *`.

**Форма вызова [`libssh2_scp_send_ex`](../net.lm2#L30810):**

```lm2
net\ssh\libssh2\scp_send_ex(input_session input_path input_mode input_size input_mtime input_atime)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [scp.c:1162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fscp.c&lang=ru#line-1162)

Источник: [scp.c:1156](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/scp.c#L1156) · [libssh2.h:1059](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1059) · [scp.c:1156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/scp.c#L1156)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SCP (утилита)](https://ru.wikipedia.org/wiki/SCP_%28%D1%83%D1%82%D0%B8%D0%BB%D0%B8%D1%82%D0%B0%29) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_scp_send_ex](https://libssh2.org/libssh2_scp_send_ex.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_47aa38ff0fa10c0f"></a>
## `libssh2_session_abstract`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |

**Тип результата LMX:** `@@`.

```c
LIBSSH2_API void * * libssh2_session_abstract ( LIBSSH2_SESSION * session )
```

libssh2_session_abstract Получить pointer на абстрактное свойство.

**Нативный результат:** `void * *`.

**Форма вызова [`libssh2_session_abstract`](../net.lm2#L31784):**

```lm2
net\ssh\libssh2\session_abstract(input_session)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [session.c:1327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1327)

Источник: [session.c:1323](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1323) · [libssh2.h:651](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L651)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_abstract](https://libssh2.org/libssh2_session_abstract.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_6e6338cbe1ee54d4"></a>
## `libssh2_session_banner_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |

**Тип результата LMX:** `const_char_ptr`.

```c
LIBSSH2_API const char * libssh2_session_banner_get ( LIBSSH2_SESSION * session )
```

libssh2_session_banner_get Получить удаленный баннер (string сервера ID)

**Нативный результат:** `const char *`.

**Форма вызова [`libssh2_session_banner_get`](../net.lm2#L31683):**

```lm2
net\ssh\libssh2\session_banner_get(input_session)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [session.c:1948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1948)

Источник: [session.c:1943](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1943) · [libssh2.h:706](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L706)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_banner_get](https://libssh2.org/libssh2_session_banner_get.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_d49326b6895bfa61"></a>
## `libssh2_session_banner_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |
| `banner` | `const_char_ptr` | Текст идентификационного или аутентификационного баннера SSH, задаваемый или возвращаемый этой операцией. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_session_banner_set ( LIBSSH2_SESSION * session , const char * banner )
```

libssh2_session_banner_set Установите локальный баннер, который будет использоваться при подтверждении связи с сервером.

**Нативный результат:** `int`.

**Форма вызова [`libssh2_session_banner_set`](../net.lm2#L30713):**

```lm2
net\ssh\libssh2\session_banner_set(input_session input_banner)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [session.c:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-390)

Источник: [session.c:386](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L386) · [libssh2.h:662](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L662) · [session.c:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/session.c#L386)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_banner_set](https://libssh2.org/libssh2_session_banner_set.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_155648a6f97585a5"></a>
## `libssh2_session_block_directions`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_session_block_directions ( LIBSSH2_SESSION * session )
```

libssh2_session_block_directions

Получить заблокированное направление, когда function возвращает LIBSSH2_ERROR_EAGAIN. Возвращает LIBSSH2_SOCKET_BLOCK_INBOUND, если Recv() заблокирован, или LIBSSH2_SOCKET_BLOCK_OUTBOUND, если send() заблокирован.

**Нативный результат:** `int`.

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

**Форма вызова [`libssh2_session_block_directions`](../net.lm2#L31693):**

```lm2
net\ssh\libssh2\session_block_directions(input_session)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [session.c:1938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1938)

Источник: [session.c:1930](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1930) · [libssh2.h:702](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L702) · [sftp_nonblock.c:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/sftp_nonblock.c#L78)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_block_directions](https://libssh2.org/libssh2_session_block_directions.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_d434939f4decbffd"></a>
## `libssh2_session_callback_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |
| `cbtype` | `int` | Категория обработчика сеанса для установки или замены. † |
| `callback` | `@` | Функция, реализующая выбранную категорию обработчика сеанса. † |

```c
LIBSSH2_DEPRECATED ( 1.11 . 1 , "Use libssh2_session_callback_set2()" ) LIBSSH2_API void * libssh2_session_callback_set ( LIBSSH2_SESSION * session , int cbtype , void * callback )
```

'приведение type': от pointer function к pointer данных

**Нативный результат:** `( 1.11 . 1 , "Use libssh2_session_callback_set2()" ) void *`.

**Форма вызова `libssh2_session_callback_set`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [session.c:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-576)

Источник: [session.c:569](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L569) · [libssh2.h:660](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L660) · [session.c:569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/session.c#L569)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_callback_set](https://libssh2.org/libssh2_session_callback_set.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_41d2708655d39350"></a>
## `libssh2_session_callback_set2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |
| `cbtype` | `int` | Категория обработчика сеанса для установки или замены. † |
| `callback` | `@libssh2_cb_generic` | Функция, реализующая выбранную категорию обработчика сеанса. † |

**Тип результата LMX:** `@libssh2_cb_generic`.

```c
LIBSSH2_API libssh2_cb_generic * libssh2_session_callback_set2 ( LIBSSH2_SESSION * session , int cbtype , libssh2_cb_generic * callback )
```

libssh2_session_callback_set2

Установить (или сбросить) callback. Возвращает предыдущий адрес.

**Нативный результат:** `libssh2_cb_generic *`.

**Форма вызова [`libssh2_session_callback_set2`](../net.lm2#L31077):**

```lm2
net\ssh\libssh2\session_callback_set2(input_session input_cbtype input_callback)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [session.c:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-492)

Источник: [session.c:485](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L485) · [libssh2.h:656](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L656) · [session.c:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/session.c#L485)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_callback_set2](https://libssh2.org/libssh2_session_callback_set2.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_b2a6c5a7294a0702"></a>
## `libssh2_session_disconnect_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |
| `reason` | `int` | Код причины отключения SSH, отправляемый собеседнику. † |
| `description` | `const_char_ptr` | Читаемое объяснение отключения SSH, отправляемое собеседнику. † |
| `lang` | `const_char_ptr` | Языковая метка объяснения отключения. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_session_disconnect_ex ( LIBSSH2_SESSION * session , int reason , const char * description , const char * lang )
```

libssh2_session_disconnect_ex

**Нативный результат:** `int`.

**Форма вызова [`libssh2_session_disconnect_ex`](../net.lm2#L31032):**

```lm2
net\ssh\libssh2\session_disconnect_ex(input_session input_reason input_description input_lang)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [session.c:1244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1244)

Источник: [session.c:1240](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1240) · [libssh2.h:674](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L674) · [session.c:1240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/session.c#L1240)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_disconnect_ex](https://libssh2.org/libssh2_session_disconnect_ex.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_b1ea56fab3b87cda"></a>
## `libssh2_session_flag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |
| `flag` | `int` | Флаг поведения сеанса, значение которого изменяется. † |
| `value` | `int` | Новое логическое значение выбранного флага поведения сеанса. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_session_flag ( LIBSSH2_SESSION * session , int flag , int value )
```

libssh2_session_flag

Установить/получить flag сеанса

Вернуть error code.

**Нативный результат:** `int`.

**Форма вызова [`libssh2_session_flag`](../net.lm2#L31062):**

```lm2
net\ssh\libssh2\session_flag(input_session input_flag input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [session.c:1421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1421)

Источник: [session.c:1414](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1414) · [libssh2.h:704](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L704) · [session.c:1414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/session.c#L1414)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_flag](https://libssh2.org/libssh2_session_flag.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_b648ae195fcbd073"></a>
## `libssh2_session_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_session_free ( LIBSSH2_SESSION * session )
```

libssh2_session_free

Освобождает memory, выделенную для сеанса. Также закрывает и освобождает все каналы, подключенные к этому сеансу.

**Нативный результат:** `int`.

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

**Форма вызова [`libssh2_session_free`](../net.lm2#L31699):**

```lm2
net\ssh\libssh2\session_free(input_session)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [session.c:1176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1176)

Источник: [session.c:1169](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1169) · [libssh2.h:682](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L682) · [sftp.c:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/sftp.c#L292)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_free](https://libssh2.org/libssh2_session_free.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_a6a231b558cfc21e"></a>
## `libssh2_session_get_blocking`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_session_get_blocking ( LIBSSH2_SESSION * session )
```

libssh2_session_get_blocking

Возвращает режим блокировки сеанса вкл. или выкл.

**Нативный результат:** `int`.

**Форма вызова [`libssh2_session_get_blocking`](../net.lm2#L31705):**

```lm2
net\ssh\libssh2\session_get_blocking(input_session)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [session.c:1474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1474)

Источник: [session.c:1469](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1469) · [libssh2.h:990](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L990)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_get_blocking](https://libssh2.org/libssh2_session_get_blocking.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_4b844768fb82112d"></a>
## `libssh2_session_get_read_timeout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |

**Тип результата LMX:** `long`.

```c
LIBSSH2_API long libssh2_session_get_read_timeout ( LIBSSH2_SESSION * session )
```

libssh2_session_get_read_timeout

Возвращает timeout сеанса. По умолчанию — 60 секунд.

**Нативный результат:** `long`.

**Форма вызова [`libssh2_session_get_read_timeout`](../net.lm2#L31728):**

```lm2
net\ssh\libssh2\session_get_read_timeout(input_session)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [session.c:1520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1520)

Источник: [session.c:1515](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1515) · [libssh2.h:1001](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1001)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_get_read_timeout](https://libssh2.org/libssh2_session_get_read_timeout.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_9804452fd85ac2ba"></a>
## `libssh2_session_get_timeout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |

**Тип результата LMX:** `long`.

```c
LIBSSH2_API long libssh2_session_get_timeout ( LIBSSH2_SESSION * session )
```

libssh2_session_get_timeout

Возвращает timeout сеанса или 0, если отключено.

**Нативный результат:** `long`.

**Форма вызова [`libssh2_session_get_timeout`](../net.lm2#L31734):**

```lm2
net\ssh\libssh2\session_get_timeout(input_session)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [session.c:1496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1496)

Источник: [session.c:1491](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1491) · [libssh2.h:997](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L997)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_get_timeout](https://libssh2.org/libssh2_session_get_timeout.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_0f77e79cdd32c328"></a>
## `libssh2_session_handshake`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | Struct LIBSSH2_SESSION, выделенная вызывающей программой и принадлежащая ей. |
| `sock` | `libssh2_socket_t` | *Обязательно* должен содержать открытый и подключённый socket. |

**Тип результата LMX:** `int`.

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

**Форма вызова [`libssh2_session_handshake`](../net.lm2#L31105):**

```lm2
net\ssh\libssh2\session_handshake(input_session input_sock)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [session.c:874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-874)

Источник: [session.c:865](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L865) · [libssh2.h:672](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L672) · [sftp.c:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/sftp.c#L167) · [session.c:868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/session.c#L868) · [session.c:869](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/session.c#L869)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_handshake](https://libssh2.org/libssh2_session_handshake.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_1ca62bf4663872fe"></a>
## `libssh2_session_hostkey`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |
| `len` | `@size_t` | Принимает длину двоичного открытого ключа удалённого узла в байтах. † |
| `type` | `@int` | Принимает идентификатор алгоритма или типа ключа удалённого узла. † |

**Тип результата LMX:** `const_char_ptr`.

```c
LIBSSH2_API const char * libssh2_session_hostkey ( LIBSSH2_SESSION * session , size_t * len , int * type )
```

libssh2_session_hostkey

Возвращает ключ и длину сервера.

**Нативный результат:** `const char *`.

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

**Форма вызова [`libssh2_session_hostkey`](../net.lm2#L31247):**

```lm2
net\ssh\libssh2\session_hostkey(input_session input_len input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [hostkey.c:1479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fhostkey.c&lang=ru#line-1479)

Источник: [hostkey.c:1472](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/hostkey.c#L1472) · [libssh2.h:687](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L687) · [ssh2_exec.c:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/ssh2_exec.c#L175) · [hostkey.c:1472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/hostkey.c#L1472)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_hostkey](https://libssh2.org/libssh2_session_hostkey.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_1db83bfcf9a7d16e"></a>
## `libssh2_session_init_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `my_alloc` | `LIBSSH2_ALLOC_FUNC` | Прикладной обработчик выделения, освобождения или перевыделения памяти SSH-сеанса. † |
| `my_free` | `LIBSSH2_FREE_FUNC` | Прикладной обработчик выделения, освобождения или перевыделения памяти SSH-сеанса. † |
| `my_realloc` | `LIBSSH2_REALLOC_FUNC` | Прикладной обработчик выделения, освобождения или перевыделения памяти SSH-сеанса. † |
| `abstract` | `@` | Контекст приложения, сохраняемый SSH-сеансом и передаваемый обработчикам памяти и сеанса. † |

**Тип результата LMX:** `@LIBSSH2_SESSION`.

```c
LIBSSH2_API LIBSSH2_SESSION * libssh2_session_init_ex ( LIBSSH2_ALLOC_FUNC ( ( * my_alloc ) ) , LIBSSH2_FREE_FUNC ( ( * my_free ) ) , LIBSSH2_REALLOC_FUNC ( ( * my_realloc ) ) , void * abstract )
```

Сеанс API

libssh2_session_init_ex

Выделите и инициализируйте structure сеанса libssh2. Разрешает callback malloc в случае, если у вызывающей программы есть собственный менеджер memory. Допустимо (но не рекомендуется) определять некоторые, но не все callback malloc. Дополнительное значение pointer может быть дополнительно передано для отправки в callback (чтобы они знали, кто запрашивает).

**Нативный результат:** `LIBSSH2_SESSION *`.

**Форма вызова `libssh2_session_init_ex`:** Типы исходного объявления определены; тело нативного адаптера и допуск к вызову для этого сохранённого контракта ещё не сформированы.

**Реализация C:** [session.c:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-442)

Источник: [session.c:432](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L432) · [libssh2.h:644](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L644) · [libssh2.h:646](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L646) · [session.c:432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/session.c#L432) · [libssh2.h:644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L644)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_init_ex](https://libssh2.org/libssh2_session_init_ex.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_3ec512da8f82916d"></a>
## `libssh2_session_last_errno`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_session_last_errno ( LIBSSH2_SESSION * session )
```

libssh2_session_last_errno

Возвращает error code

**Нативный результат:** `int`.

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

**Форма вызова [`libssh2_session_last_errno`](../net.lm2#L31711):**

```lm2
net\ssh\libssh2\session_last_errno(input_session)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [session.c:1392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1392)

Источник: [session.c:1387](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1387) · [libssh2.h:698](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L698) · [sftp_nonblock.c:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/sftp_nonblock.c#L225)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_last_errno](https://libssh2.org/libssh2_session_last_errno.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_0ce0e800cd9a0091"></a>
## `libssh2_session_last_error`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |
| `errmsg` | `@@char` | Принимает текст последней ошибки сеанса согласно выбранному правилу буфера. † |
| `errmsg_len` | `@int` | Длина или размер данных, на которые ссылается `errmsg`. † |
| `want_buf` | `int` | Признак выдачи выделенной копии текста ошибки вместо внутреннего буфера сеанса. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_session_last_error ( LIBSSH2_SESSION * session , char * * errmsg , int * errmsg_len , int want_buf )
```

libssh2_session_last_error

Возвращает error code и заполняет string ошибки в errmsg. Если want_buf не равно нулю, то string, помещенная в errmsg, должна быть освобождена вызывающей программой. В противном случае предполагается, что он принадлежит libssh2.

**Нативный результат:** `int`.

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

**Форма вызова [`libssh2_session_last_error`](../net.lm2#L31193):**

```lm2
net\ssh\libssh2\session_last_error(input_session input_errmsg input_errmsg_len input_want_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [session.c:1339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1339)

Источник: [session.c:1332](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1332) · [libssh2.h:695](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L695) · [ssh2_exec.c:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/ssh2_exec.c#L228) · [session.c:1332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/session.c#L1332)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_last_error](https://libssh2.org/libssh2_session_last_error.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_719b0229e833d928"></a>
## `libssh2_session_method_pref`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |
| `method_type` | `int` | Категория алгоритмов SSH: обмен ключами, ключи узла, шифры, MAC или сжатие. † |
| `prefs` | `const_char_ptr` | Список предпочтительных алгоритмов SSH выбранной категории с разделителями-запятыми. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_session_method_pref ( LIBSSH2_SESSION * session , int method_type , const char * prefs )
```

libssh2_session_method_pref Установить предпочтительный method

**Нативный результат:** `int`.

**Форма вызова [`libssh2_session_method_pref`](../net.lm2#L31015):**

```lm2
net\ssh\libssh2\session_method_pref(input_session input_method_type input_prefs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kex.c:4192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fkex.c&lang=ru#line-4192)

Источник: [kex.c:4188](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/kex.c#L4188) · [libssh2.h:690](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L690) · [kex.c:4188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/kex.c#L4188)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_method_pref](https://libssh2.org/libssh2_session_method_pref.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_acda8a99e838a70d"></a>
## `libssh2_session_methods`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |
| `method_type` | `int` | Категория алгоритмов SSH: обмен ключами, ключи узла, шифры, MAC или сжатие. † |

**Тип результата LMX:** `const_char_ptr`.

```c
LIBSSH2_API const char * libssh2_session_methods ( LIBSSH2_SESSION * session , int method_type )
```

libssh2_session_methods

Вернуть текущие активные method для method_type.

примечание: в настоящее время lang_cs и lang_sc всегда имеют пустую string независимо от фактического согласования. string не должны освобождаться.

**Нативный результат:** `const char *`.

**Форма вызова [`libssh2_session_methods`](../net.lm2#L30986):**

```lm2
net\ssh\libssh2\session_methods(input_session input_method_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [session.c:1264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1264)

Источник: [session.c:1256](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1256) · [libssh2.h:693](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L693) · [session.c:1256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/session.c#L1256)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_methods](https://libssh2.org/libssh2_session_methods.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_dec40dc1cf20fe86"></a>
## `libssh2_session_set_blocking`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |
| `blocking` | `int` | Признак блокирующего ввода-вывода SSH-сеанса или канала. † |

```c
LIBSSH2_API void libssh2_session_set_blocking ( LIBSSH2_SESSION * session , int blocking )
```

libssh2_session_set_blocking

Включите или выключите режим блокировки канала, аналогично команде socket fcntl(fd, F_SETFL, O_NONBLOCK); type).

**Нативный результат:** `void`.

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

**Форма вызова [`libssh2_session_set_blocking`](../net.lm2#L30962):**

```lm2
net\ssh\libssh2\session_set_blocking(input_session input_blocking)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [session.c:1464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1464)

Источник: [session.c:1458](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1458) · [libssh2.h:988](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L988) · [sftp.c:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/sftp.c#L162) · [session.c:1458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/session.c#L1458)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_set_blocking](https://libssh2.org/libssh2_session_set_blocking.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_08db38349e9ff476"></a>
## `libssh2_session_set_last_error`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |
| `errcode` | `int` | Код ошибки libssh2 для сохранения в сеансе. † |
| `errmsg` | `const_char_ptr` | Диагностический текст для сохранения с ошибкой сеанса. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_session_set_last_error ( LIBSSH2_SESSION * session , int errcode , const char * errmsg )
```

libssh2_session_set_last_error

Устанавливает внутренний error code для сеанса.

Эта function доступна специально для использования оболочками языка высокого уровня (например, Python или Perl), которые могут расширять возможности библиотеки, по-прежнему полагаясь на ее механизм сообщения об ошибках.

**Нативный результат:** `int`.

**Форма вызова [`libssh2_session_set_last_error`](../net.lm2#L31001):**

```lm2
net\ssh\libssh2\session_set_last_error(input_session input_errcode input_errmsg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [session.c:1406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1406)

Источник: [session.c:1397](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1397) · [libssh2.h:699](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L699) · [session.c:1397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/session.c#L1397)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_set_last_error](https://libssh2.org/libssh2_session_set_last_error.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_206ddc39c1b4d003"></a>
## `libssh2_session_set_read_timeout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |
| `timeout` | `long` | Тайм-аут чтения пакетов в секундах; неположительное значение выбирает стандартные 60 секунд библиотеки. † |

```c
LIBSSH2_API void libssh2_session_set_read_timeout ( LIBSSH2_SESSION * session , long timeout )
```

libssh2_session_set_read_timeout

Установите timeout сеанса (в секундах) при чтении packet или 0, чтобы использовать значение по умолчанию 60 секунд.

**Нативный результат:** `void`.

**Форма вызова [`libssh2_session_set_read_timeout`](../net.lm2#L31117):**

```lm2
net\ssh\libssh2\session_set_read_timeout(input_session input_timeout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [session.c:1507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1507)

Источник: [session.c:1501](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1501) · [libssh2.h:999](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L999) · [session.c:1501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/session.c#L1501) · [session.c:1503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/session.c#L1503)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_set_read_timeout](https://libssh2.org/libssh2_session_set_read_timeout.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_3c73ef10426fa31a"></a>
## `libssh2_session_set_timeout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |
| `timeout` | `long` | Тайм-аут блокирующих вызовов API в миллисекундах; ноль отключает этот тайм-аут. † |

```c
LIBSSH2_API void libssh2_session_set_timeout ( LIBSSH2_SESSION * session , long timeout )
```

libssh2_session_set_timeout

Установите timeout сеанса (в мсек) для режима блокировки или 0 для отключения timeout.

**Нативный результат:** `void`.

**Форма вызова [`libssh2_session_set_timeout`](../net.lm2#L31124):**

```lm2
net\ssh\libssh2\session_set_timeout(input_session input_timeout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [session.c:1486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-1486)

Источник: [session.c:1480](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1480) · [libssh2.h:995](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L995) · [session.c:1480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/session.c#L1480)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_set_timeout](https://libssh2.org/libssh2_session_set_timeout.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_2e7e2cc2bee2615a"></a>
## `libssh2_session_startup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | Struct LIBSSH2_SESSION, выделенная вызывающей программой и принадлежащая ей. |
| `sock` | `int` | *Обязательно* должен содержать открытый и подключённый socket. |

```c
LIBSSH2_DEPRECATED ( 1.2 . 8 , "Use libssh2_session_handshake()" ) LIBSSH2_API int libssh2_session_startup ( LIBSSH2_SESSION * session , int sock )
```

libssh2_session_startup

устарел. Вместо этого используйте libssh2_session_handshake()! Эта function недостаточно портативна.

**Результат:** 0 в случае успеха или ненулевое значение в случае неудачи.

**Форма вызова `libssh2_session_startup`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [session.c:896](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=ru#line-896)

Источник: [session.c:884](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L884) · [libssh2.h:670](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L670) · [session.c:890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/session.c#L890) · [session.c:891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/session.c#L891)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_startup](https://libssh2.org/libssh2_session_startup.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_cfa87105ea531c6e"></a>
## `libssh2_session_supported_algs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |
| `method_type` | `int` | Категория алгоритмов SSH: обмен ключами, ключи узла, шифры, MAC или сжатие. † |
| `algs` | `const_char_ptr_ptr_ptr` | Принимает список имён поддерживаемых алгоритмов SSH выбранной категории. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_session_supported_algs ( LIBSSH2_SESSION * session , int method_type , const char * * * algs )
```

libssh2_session_supported_algs()

Заполняет алгоритмы списком поддерживаемых акриптографических алгоритмов. Возвращает неотрицательное число (количество поддерживаемых алгоритмов) в случае успеха или отрицательное число (error code) в случае неудачи.

примечание: в случае успеха алгоритмы должны быть освобождены (путем вызова libssh2_free), когда они больше не нужны.

libssh2_session_supported_algs возвращает количество возвращенных алгоритмов (положительное число) в случае успеха и отрицательное число в случае неудачи.

**Нативный результат:** `int`.

**Форма вызова [`libssh2_session_supported_algs`](../net.lm2#L31047):**

```lm2
net\ssh\libssh2\session_supported_algs(input_session input_method_type input_algs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kex.c:4331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fkex.c&lang=ru#line-4331)

Источник: [kex.c:4325](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/kex.c#L4325) · [libssh2.h:630](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L630) · [libssh2.h:640](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L640) · [kex.c:4325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/kex.c#L4325) · [libssh2.h:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L630)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_session_supported_algs](https://libssh2.org/libssh2_session_supported_algs.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_e16496f5ee64722b"></a>
## `libssh2_sftp_close_handle`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `@LIBSSH2_SFTP_HANDLE` | Дескриптор удалённого файла или каталога, открытого через SFTP. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_sftp_close_handle ( LIBSSH2_SFTP_HANDLE * handle )
```

libssh2_sftp_close_handle

Закрыть handle файла или каталога. Также освобождает ресурс handle и отключает его от structure SFTP.

**Нативный результат:** `int`.

**Форма вызова [`libssh2_sftp_close_handle`](../net.lm2#L31826):**

```lm2
net\ssh\libssh2\sftp_close_handle(input_handle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sftp.c:2766](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-2766)

Источник: [sftp.c:2760](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L2760) · [libssh2_sftp.h:271](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L271)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_close_handle](https://libssh2.org/libssh2_sftp_close_handle.html) · [Репозиторий: libssh2: libssh2_sftp_close_handle](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L271)


<a id="method-capi_bcd4fd3e5b3d0d83"></a>
## `libssh2_sftp_fstat_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `@LIBSSH2_SFTP_HANDLE` | Дескриптор удалённого файла или каталога, открытого через SFTP. † |
| `attrs` | `@LIBSSH2_SFTP_ATTRIBUTES` | Атрибуты файла для установки либо место записи запрошенных атрибутов согласно переключателю операции. † |
| `setstat` | `int` | Выбирает запись атрибутов удалённого файла либо их получение по дескриптору. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_sftp_fstat_ex ( LIBSSH2_SFTP_HANDLE * handle , LIBSSH2_SFTP_ATTRIBUTES * attrs , int setstat )
```

libssh2_sftp_fstat_ex Получить или установить статистику файла

**Нативный результат:** `int`.

**Форма вызова [`libssh2_sftp_fstat_ex`](../net.lm2#L31289):**

```lm2
net\ssh\libssh2\sftp_fstat_ex(input_handle input_attrs input_setstat)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sftp.c:2527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-2527)

Источник: [sftp.c:2523](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L2523) · [libssh2_sftp.h:283](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L283) · [sftp.c:2523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/sftp.c#L2523)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_fstat_ex](https://libssh2.org/libssh2_sftp_fstat_ex.html) · [Репозиторий: libssh2: libssh2_sftp_fstat_ex](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L283)


<a id="method-capi_4271df1d8bf7937a"></a>
## `libssh2_sftp_fstatvfs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `@LIBSSH2_SFTP_HANDLE` | Дескриптор удалённого файла или каталога, открытого через SFTP. † |
| `st` | `@LIBSSH2_SFTP_STATVFS` | Место записи статистики вместимости, размера блоков и доступного пространства удалённой файловой системы. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_sftp_fstatvfs ( LIBSSH2_SFTP_HANDLE * handle , LIBSSH2_SFTP_STATVFS * st )
```

libssh2_sftp_fstatvfs Получить пространство файловой системы и использование индексного дескриптора (требуется поддержка fstatvfs@openssh.com на сервере)

**Нативный результат:** `int`.

**Форма вызова [`libssh2_sftp_fstatvfs`](../net.lm2#L31303):**

```lm2
net\ssh\libssh2\sftp_fstatvfs(input_handle input_st)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sftp.c:3277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-3277)

Источник: [sftp.c:3272](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L3272) · [libssh2_sftp.h:321](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L321) · [sftp.c:3272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/sftp.c#L3272)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_fstatvfs](https://libssh2.org/libssh2_sftp_fstatvfs.html) · [Репозиторий: libssh2: libssh2_sftp_fstatvfs](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L321)


<a id="method-capi_e5b955b2b6204c5a"></a>
## `libssh2_sftp_fsync`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `@LIBSSH2_SFTP_HANDLE` | Дескриптор удалённого файла или каталога, открытого через SFTP. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_sftp_fsync ( LIBSSH2_SFTP_HANDLE * handle )
```

libssh2_sftp_fsync Зафиксировать данные handle на диске.

**Нативный результат:** `int`.

**Форма вызова [`libssh2_sftp_fsync`](../net.lm2#L31832):**

```lm2
net\ssh\libssh2\sftp_fsync(input_handle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sftp.c:2403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-2403)

Источник: [sftp.c:2399](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L2399) · [libssh2_sftp.h:269](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L269)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_fsync](https://libssh2.org/libssh2_sftp_fsync.html) · [Репозиторий: libssh2: libssh2_sftp_fsync](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L269)


<a id="method-capi_1f9eb3e647267e4f"></a>
## `libssh2_sftp_get_channel`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sftp` | `@LIBSSH2_SFTP` | Сессия подсистемы SFTP для операций с удалёнными файлами. † |

**Тип результата LMX:** `@LIBSSH2_CHANNEL`.

```c
LIBSSH2_API LIBSSH2_CHANNEL * libssh2_sftp_get_channel ( LIBSSH2_SFTP * sftp )
```

libssh2_sftp_get_channel Верните канал sftp, тогда вызывающий абонент сможет управлять поведением канала.

**Нативный результат:** `LIBSSH2_CHANNEL *`.

**Форма вызова [`libssh2_sftp_get_channel`](../net.lm2#L31805):**

```lm2
net\ssh\libssh2\sftp_get_channel(input_sftp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sftp.c:3968](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-3968)

Источник: [sftp.c:3964](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L3964) · [libssh2_sftp.h:226](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L226)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_get_channel](https://libssh2.org/libssh2_sftp_get_channel.html) · [Репозиторий: libssh2: libssh2_sftp_get_channel](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L226)


<a id="method-capi_dcb0478dd26d6763"></a>
## `libssh2_sftp_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |

**Тип результата LMX:** `@LIBSSH2_SFTP`.

```c
LIBSSH2_API LIBSSH2_SFTP * libssh2_sftp_init ( LIBSSH2_SESSION * session )
```

SFTP API

libssh2_sftp_init Запуск сеанса SFTP

**Нативный результат:** `LIBSSH2_SFTP *`.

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

**Форма вызова [`libssh2_sftp_init`](../net.lm2#L31774):**

```lm2
net\ssh\libssh2\sftp_init(input_session)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sftp.c:1034](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-1034)

Источник: [sftp.c:1031](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L1031) · [libssh2_sftp.h:222](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L222) · [libssh2_sftp.h:223](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L223) · [sftp.c:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/sftp.c#L252)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_init](https://libssh2.org/libssh2_sftp_init.html) · [Репозиторий: libssh2: libssh2_sftp_init](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L223)


<a id="method-capi_2179e8f3ca5e952b"></a>
## `libssh2_sftp_last_error`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sftp` | `@LIBSSH2_SFTP` | Сессия подсистемы SFTP для операций с удалёнными файлами. † |

**Тип результата LMX:** `ulong`.

```c
LIBSSH2_API unsigned long libssh2_sftp_last_error ( LIBSSH2_SFTP * sftp )
```

libssh2_sftp_last_error Возвращает последний error code, о котором сообщил SFTP.

**Нативный результат:** `unsigned long`.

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

**Форма вызова [`libssh2_sftp_last_error`](../net.lm2#L31815):**

```lm2
net\ssh\libssh2\sftp_last_error(input_sftp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sftp.c:3956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-3956)

Источник: [sftp.c:3952](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L3952) · [libssh2_sftp.h:225](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L225) · [sftp.c:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/sftp.c#L265)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_last_error](https://libssh2.org/libssh2_sftp_last_error.html) · [Репозиторий: libssh2: libssh2_sftp_last_error](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L225)


<a id="method-capi_4b193c5b48d3f857"></a>
## `libssh2_sftp_mkdir_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sftp` | `@LIBSSH2_SFTP` | Сессия подсистемы SFTP для операций с удалёнными файлами. † |
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `path_len` | `uint` | Длина или размер данных, на которые ссылается `path`. † |
| `mode` | `long` | Биты прав POSIX удалённого создаваемого файла или каталога. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_sftp_mkdir_ex ( LIBSSH2_SFTP * sftp , const char * path , unsigned int path_len , long mode )
```

libssh2_sftp_mkdir_ex Создайте каталог SFTP.

**Нативный результат:** `int`.

**Форма вызова [`libssh2_sftp_mkdir_ex`](../net.lm2#L31476):**

```lm2
net\ssh\libssh2\sftp_mkdir_ex(input_sftp input_path input_path_len input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sftp.c:3532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-3532)

Источник: [sftp.c:3528](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L3528) · [libssh2_sftp.h:329](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L329) · [sftp.c:3528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/sftp.c#L3528)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_mkdir_ex](https://libssh2.org/libssh2_sftp_mkdir_ex.html) · [Репозиторий: libssh2: libssh2_sftp_mkdir_ex](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L329)


<a id="method-capi_447cc4fe1e29752f"></a>
## `libssh2_sftp_open_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sftp` | `@LIBSSH2_SFTP` | Сессия подсистемы SFTP для операций с удалёнными файлами. † |
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `filename_len` | `uint` | Длина или размер данных, на которые ссылается `filename`. † |
| `flags` | `ulong` | Флаги доступа и создания файла SFTP, включая чтение, запись, дополнение, создание и усечение. † |
| `mode` | `long` | Биты прав POSIX удалённого создаваемого файла или каталога. † |
| `open_type` | `int` | Выбор открытия удалённого пути как обычного файла либо каталога. † |

**Тип результата LMX:** `@LIBSSH2_SFTP_HANDLE`.

```c
LIBSSH2_API LIBSSH2_SFTP_HANDLE * libssh2_sftp_open_ex ( LIBSSH2_SFTP * sftp , const char * filename , unsigned int filename_len , unsigned long flags , long mode , int open_type )
```

Операции с файлами/каталогами

libssh2_sftp_open_ex

**Нативный результат:** `LIBSSH2_SFTP_HANDLE *`.

**Форма вызова [`libssh2_sftp_open_ex`](../net.lm2#L31518):**

```lm2
net\ssh\libssh2\sftp_open_ex(input_sftp input_filename input_filename_len input_flags input_mode input_open_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sftp.c:1364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-1364)

Источник: [sftp.c:1361](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L1361) · [libssh2_sftp.h:228](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L228) · [libssh2_sftp.h:230](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L230) · [sftp.c:1361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/sftp.c#L1361) · [libssh2_sftp.h:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/include/libssh2_sftp.h#L228)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_open_ex](https://libssh2.org/libssh2_sftp_open_ex.html) · [Репозиторий: libssh2: libssh2_sftp_open_ex](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L230)


<a id="method-capi_85130bc48d4a9b2e"></a>
## `libssh2_sftp_open_ex_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sftp` | `@LIBSSH2_SFTP` | Сессия подсистемы SFTP для операций с удалёнными файлами. † |
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `filename_len` | `size_t` | Длина или размер данных, на которые ссылается `filename`. † |
| `flags` | `ulong` | Флаги доступа и создания файла SFTP, включая чтение, запись, дополнение, создание и усечение. † |
| `mode` | `long` | Биты прав POSIX удалённого создаваемого файла или каталога. † |
| `open_type` | `int` | Выбор открытия удалённого пути как обычного файла либо каталога. † |
| `attrs` | `@LIBSSH2_SFTP_ATTRIBUTES` | Дополнительные входные атрибуты запроса открытия удалённого файла; права берутся из mode. † |

**Тип результата LMX:** `@LIBSSH2_SFTP_HANDLE`.

```c
LIBSSH2_API LIBSSH2_SFTP_HANDLE * libssh2_sftp_open_ex_r ( LIBSSH2_SFTP * sftp , const char * filename , size_t filename_len , unsigned long flags , long mode , int open_type , LIBSSH2_SFTP_ATTRIBUTES * attrs )
```

libssh2_sftp_open_ex_r

**Нативный результат:** `LIBSSH2_SFTP_HANDLE *`.

**Форма вызова [`libssh2_sftp_open_ex_r`](../net.lm2#L31390):**

```lm2
net\ssh\libssh2\sftp_open_ex_r(input_sftp input_filename input_filename_len input_flags input_mode input_open_type input_attrs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sftp.c:1382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-1382)

Источник: [sftp.c:1379](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L1379) · [libssh2_sftp.h:244](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L244) · [sftp.c:1379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/sftp.c#L1379) · [sftp.c:1163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/sftp.c#L1163)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_open_ex_r](https://libssh2.org/libssh2_sftp_open_ex_r.html) · [Репозиторий: libssh2: libssh2_sftp_open_ex_r](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L244)


<a id="method-capi_825dc0350b0b3808"></a>
## `libssh2_sftp_posix_rename_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sftp` | `@LIBSSH2_SFTP` | Сессия подсистемы SFTP для операций с удалёнными файлами. † |
| `source_filename` | `const_char_ptr` | Существующий удалённый путь для переименования или перемещения. † |
| `srouce_filename_len` | `size_t` | Длина исходного удалённого пути в байтах; опечатка входит в C-объявление. † |
| `dest_filename` | `const_char_ptr` | Новый удалённый путь переименованной или перемещённой записи. † |
| `dest_filename_len` | `size_t` | Длина или размер данных, на которые ссылается `dest_filename`. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_sftp_posix_rename_ex ( LIBSSH2_SFTP * sftp , const char * source_filename , size_t srouce_filename_len , const char * dest_filename , size_t dest_filename_len )
```

libssh2_sftp_posix_rename_ex Переименуйте файл на удаленном сервере, используя расширение posix-rename@openssh.com.

**Нативный результат:** `int`.

**Форма вызова [`libssh2_sftp_posix_rename_ex`](../net.lm2#L31349):**

```lm2
net\ssh\libssh2\sftp_posix_rename_ex(input_sftp input_source_filename input_srouce_filename_len input_dest_filename input_dest_filename_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sftp.c:3137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-3137)

Источник: [sftp.c:3132](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L3132) · [libssh2_sftp.h:306](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L306) · [sftp.c:3132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/sftp.c#L3132)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_posix_rename_ex](https://libssh2.org/libssh2_sftp_posix_rename_ex.html) · [Репозиторий: libssh2: libssh2_sftp_posix_rename_ex](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L306)


<a id="method-capi_93a9ba4deae5aca9"></a>
## `libssh2_sftp_read`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `@LIBSSH2_SFTP_HANDLE` | Дескриптор удалённого файла или каталога, открытого через SFTP. † |
| `buffer` | `@char` | Место записи байтов удалённого файла либо имени следующей записи каталога. † |
| `buffer_maxlen` | `size_t` | Вместимость целевого байтового буфера данных файла либо имени записи каталога. † |

**Тип результата LMX:** `native_ssize_t`.

```c
LIBSSH2_API ssize_t libssh2_sftp_read ( LIBSSH2_SFTP_HANDLE * handle , char * buffer , size_t buffer_maxlen )
```

libssh2_sftp_read Чтение из file handle SFTP.

**Нативный результат:** `ssize_t`.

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

**Форма вызова [`libssh2_sftp_read`](../net.lm2#L31318):**

```lm2
net\ssh\libssh2\sftp_read(input_handle input_buffer input_buffer_maxlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sftp.c:1797](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-1797)

Источник: [sftp.c:1793](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L1793) · [libssh2_sftp.h:255](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L255) · [sftp.c:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/sftp.c#L276) · [sftp.c:1793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/sftp.c#L1793)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_read](https://libssh2.org/libssh2_sftp_read.html) · [Репозиторий: libssh2: libssh2_sftp_read](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L255)


<a id="method-capi_57278a8942ada1d9"></a>
## `libssh2_sftp_readdir_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `@LIBSSH2_SFTP_HANDLE` | Дескриптор удалённого файла или каталога, открытого через SFTP. † |
| `buffer` | `@char` | Место записи байтов удалённого файла либо имени следующей записи каталога. † |
| `buffer_maxlen` | `size_t` | Вместимость целевого байтового буфера данных файла либо имени записи каталога. † |
| `longentry` | `@char` | Место записи развёрнутого описания записи каталога, предоставленного сервером. † |
| `longentry_maxlen` | `size_t` | Вместимость буфера развёрнутого описания записи каталога в байтах. † |
| `attrs` | `@LIBSSH2_SFTP_ATTRIBUTES` | Принимает атрибуты возвращённой записи каталога. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_sftp_readdir_ex ( LIBSSH2_SFTP_HANDLE * handle , \ char * buffer , size_t buffer_maxlen , char * longentry , size_t longentry_maxlen , LIBSSH2_SFTP_ATTRIBUTES * attrs )
```

**Нативный результат:** `int`.

**Форма вызова `libssh2_sftp_readdir_ex`:** Типы исходного объявления определены; тело нативного адаптера и допуск к вызову для этого сохранённого контракта ещё не сформированы.

**Реализация C:** [sftp.c:2030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-2030)

Источник: [libssh2_sftp.h:258](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L258)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_readdir_ex](https://libssh2.org/libssh2_sftp_readdir_ex.html) · [Репозиторий: libssh2: libssh2_sftp_readdir_ex](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L258)


<a id="method-capi_0a968e5e684d38e2"></a>
## `libssh2_sftp_rename_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sftp` | `@LIBSSH2_SFTP` | Сессия подсистемы SFTP для операций с удалёнными файлами. † |
| `source_filename` | `const_char_ptr` | Существующий удалённый путь для переименования или перемещения. † |
| `srouce_filename_len` | `uint` | Длина исходного удалённого пути в байтах; опечатка входит в C-объявление. † |
| `dest_filename` | `const_char_ptr` | Новый удалённый путь переименованной или перемещённой записи. † |
| `dest_filename_len` | `uint` | Длина или размер данных, на которые ссылается `dest_filename`. † |
| `flags` | `long` | Флаги правил переименования SFTP, включая перезапись, атомарность и запрос нативного переименования. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_sftp_rename_ex ( LIBSSH2_SFTP * sftp , const char * source_filename , unsigned int srouce_filename_len , const char * dest_filename , unsigned int dest_filename_len , long flags )
```

Разные операции

libssh2_sftp_rename_ex Переименование файла на удаленном сервере.

**Нативный результат:** `int`.

**Форма вызова [`libssh2_sftp_rename_ex`](../net.lm2#L31440):**

```lm2
net\ssh\libssh2\sftp_rename_ex(input_sftp input_source_filename input_srouce_filename_len input_dest_filename input_dest_filename_len input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sftp.c:3007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-3007)

Источник: [sftp.c:3003](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L3003) · [libssh2_sftp.h:291](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L291) · [libssh2_sftp.h:292](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L292) · [sftp.c:3003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/sftp.c#L3003) · [libssh2_sftp.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/include/libssh2_sftp.h#L291)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_rename_ex](https://libssh2.org/libssh2_sftp_rename_ex.html) · [Репозиторий: libssh2: libssh2_sftp_rename_ex](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L292)


<a id="method-capi_4ad12504d74337fe"></a>
## `libssh2_sftp_rmdir_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sftp` | `@LIBSSH2_SFTP` | Сессия подсистемы SFTP для операций с удалёнными файлами. † |
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `path_len` | `uint` | Длина или размер данных, на которые ссылается `path`. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_sftp_rmdir_ex ( LIBSSH2_SFTP * sftp , const char * path , unsigned int path_len )
```

libssh2_sftp_rmdir_ex Удалить каталог

**Нативный результат:** `int`.

**Форма вызова [`libssh2_sftp_rmdir_ex`](../net.lm2#L31419):**

```lm2
net\ssh\libssh2\sftp_rmdir_ex(input_sftp input_path input_path_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sftp.c:3636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-3636)

Источник: [sftp.c:3632](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L3632) · [libssh2_sftp.h:335](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L335)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_rmdir_ex](https://libssh2.org/libssh2_sftp_rmdir_ex.html) · [Репозиторий: libssh2: libssh2_sftp_rmdir_ex](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L335)


<a id="method-capi_b6a32bd3b0c4746a"></a>
## `libssh2_sftp_seek`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `@LIBSSH2_SFTP_HANDLE` | Дескриптор удалённого файла или каталога, открытого через SFTP. † |
| `offset` | `size_t` | Абсолютное смещение в байтах для начала последующих операций с удалённым файлом. † |

```c
LIBSSH2_API void libssh2_sftp_seek ( LIBSSH2_SFTP_HANDLE * handle , size_t offset )
```

libssh2_sftp_seek Установить pointer чтения/записи в произвольную позицию в файле.

**Нативный результат:** `void`.

**Форма вызова [`libssh2_sftp_seek`](../net.lm2#L31330):**

```lm2
net\ssh\libssh2\sftp_seek(input_handle input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sftp.c:2569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-2569)

Источник: [sftp.c:2565](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L2565) · [libssh2_sftp.h:275](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L275) · [sftp.c:2565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/sftp.c#L2565)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_seek](https://libssh2.org/libssh2_sftp_seek.html) · [Репозиторий: libssh2: libssh2_sftp_seek](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L275)


<a id="method-capi_5d90aa1cc207e87c"></a>
## `libssh2_sftp_seek64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `@LIBSSH2_SFTP_HANDLE` | Дескриптор удалённого файла или каталога, открытого через SFTP. † |
| `offset` | `libssh2_uint64_t` | Абсолютное смещение в байтах для начала последующих операций с удалённым файлом. † |

```c
LIBSSH2_API void libssh2_sftp_seek64 ( LIBSSH2_SFTP_HANDLE * handle , libssh2_uint64_t offset )
```

libssh2_sftp_seek64 Установить pointer чтения/записи в произвольную позицию в файле.

**Нативный результат:** `void`.

**Форма вызова [`libssh2_sftp_seek64`](../net.lm2#L31274):**

```lm2
net\ssh\libssh2\sftp_seek64(input_handle input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sftp.c:2543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-2543)

Источник: [sftp.c:2539](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L2539) · [libssh2_sftp.h:276](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L276) · [sftp.c:2539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/sftp.c#L2539)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_seek64](https://libssh2.org/libssh2_sftp_seek64.html) · [Репозиторий: libssh2: libssh2_sftp_seek64](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L276)


<a id="method-capi_366f8f706ec4ad61"></a>
## `libssh2_sftp_shutdown`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sftp` | `@LIBSSH2_SFTP` | Сессия подсистемы SFTP для операций с удалёнными файлами. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_sftp_shutdown ( LIBSSH2_SFTP * sftp )
```

libssh2_sftp_shutdown Отключает подсистему SFTP.

**Нативный результат:** `int`.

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

**Форма вызова [`libssh2_sftp_shutdown`](../net.lm2#L31795):**

```lm2
net\ssh\libssh2\sftp_shutdown(input_sftp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sftp.c:1129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-1129)

Источник: [sftp.c:1125](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L1125) · [libssh2_sftp.h:224](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L224) · [sftp.c:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/sftp.c#L286)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_shutdown](https://libssh2.org/libssh2_sftp_shutdown.html) · [Репозиторий: libssh2: libssh2_sftp_shutdown](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L224)


<a id="method-capi_5ba3b6e6b339c446"></a>
## `libssh2_sftp_stat_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sftp` | `@LIBSSH2_SFTP` | Сессия подсистемы SFTP для операций с удалёнными файлами. † |
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `path_len` | `uint` | Длина или размер данных, на которые ссылается `path`. † |
| `stat_type` | `int` | Операция SFTP с метаданными: stat, lstat либо setstat. † |
| `attrs` | `@LIBSSH2_SFTP_ATTRIBUTES` | Атрибуты файла для установки либо место записи запрошенных атрибутов согласно переключателю операции. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_sftp_stat_ex ( LIBSSH2_SFTP * sftp , const char * path , unsigned int path_len , int stat_type , LIBSSH2_SFTP_ATTRIBUTES * attrs )
```

libssh2_sftp_stat_ex Статус файла или символической ссылки

**Нативный результат:** `int`.

**Форма вызова [`libssh2_sftp_stat_ex`](../net.lm2#L31459):**

```lm2
net\ssh\libssh2\sftp_stat_ex(input_sftp input_path input_path_len input_stat_type input_attrs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sftp.c:3777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-3777)

Источник: [sftp.c:3773](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L3773) · [libssh2_sftp.h:341](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L341) · [sftp.c:3773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/sftp.c#L3773)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_stat_ex](https://libssh2.org/libssh2_sftp_stat_ex.html) · [Репозиторий: libssh2: libssh2_sftp_stat_ex](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L341)


<a id="method-capi_84afa6da9808c7ce"></a>
## `libssh2_sftp_statvfs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sftp` | `@LIBSSH2_SFTP` | Сессия подсистемы SFTP для операций с удалёнными файлами. † |
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `path_len` | `size_t` | Длина или размер данных, на которые ссылается `path`. † |
| `st` | `@LIBSSH2_SFTP_STATVFS` | Место записи статистики вместимости, размера блоков и доступного пространства удалённой файловой системы. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_sftp_statvfs ( LIBSSH2_SFTP * sftp , const char * path , size_t path_len , LIBSSH2_SFTP_STATVFS * st )
```

libssh2_sftp_statvfs_ex Получить пространство файловой системы и использование индексного дескриптора (требуется поддержка statvfs@openssh.com на сервере)

**Нативный результат:** `int`.

**Форма вызова [`libssh2_sftp_statvfs`](../net.lm2#L31367):**

```lm2
net\ssh\libssh2\sftp_statvfs(input_sftp input_path input_path_len input_st)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sftp.c:3412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-3412)

Источник: [sftp.c:3407](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L3407) · [libssh2_sftp.h:324](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L324) · [sftp.c:3407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/sftp.c#L3407)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_statvfs](https://libssh2.org/libssh2_sftp_statvfs.html) · [Репозиторий: libssh2: libssh2_sftp_statvfs](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L324)


<a id="method-capi_a3007cba8463940d"></a>
## `libssh2_sftp_symlink_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sftp` | `@LIBSSH2_SFTP` | Сессия подсистемы SFTP для операций с удалёнными файлами. † |
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `path_len` | `uint` | Длина или размер данных, на которые ссылается `path`. † |
| `target` | `@char` | Цель ссылки для создания symlink либо место результата readlink или realpath согласно link_type. † |
| `target_len` | `uint` | Длина или размер данных, на которые ссылается `target`. † |
| `link_type` | `int` | Выбирает создание или чтение символьной ссылки либо разрешение удалённого realpath. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_sftp_symlink_ex ( LIBSSH2_SFTP * sftp , const char * path , unsigned int path_len , char * target , unsigned int target_len , int link_type )
```

libssh2_sftp_symlink_ex Чтение или установка символической ссылки

**Нативный результат:** `int`.

**Форма вызова [`libssh2_sftp_symlink_ex`](../net.lm2#L31497):**

```lm2
net\ssh\libssh2\sftp_symlink_ex(input_sftp input_path input_path_len input_target input_target_len input_link_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sftp.c:3939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-3939)

Источник: [sftp.c:3935](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L3935) · [libssh2_sftp.h:356](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L356) · [sftp.c:3935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/sftp.c#L3935)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_symlink_ex](https://libssh2.org/libssh2_sftp_symlink_ex.html) · [Репозиторий: libssh2: libssh2_sftp_symlink_ex](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L356)


<a id="method-capi_94d3e65703ee3026"></a>
## `libssh2_sftp_tell`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `@LIBSSH2_SFTP_HANDLE` | Дескриптор удалённого файла или каталога, открытого через SFTP. † |

**Тип результата LMX:** `size_t`.

```c
LIBSSH2_API size_t libssh2_sftp_tell ( LIBSSH2_SFTP_HANDLE * handle )
```

libssh2_sftp_tell Возвращает текущее offset pointer чтения/записи.

**Нативный результат:** `size_t`.

**Форма вызова [`libssh2_sftp_tell`](../net.lm2#L31852):**

```lm2
net\ssh\libssh2\sftp_tell(input_handle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sftp.c:2578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-2578)

Источник: [sftp.c:2574](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L2574) · [libssh2_sftp.h:280](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L280)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_tell](https://libssh2.org/libssh2_sftp_tell.html) · [Репозиторий: libssh2: libssh2_sftp_tell](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L280)


<a id="method-capi_b507f35658462b24"></a>
## `libssh2_sftp_tell64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `@LIBSSH2_SFTP_HANDLE` | Дескриптор удалённого файла или каталога, открытого через SFTP. † |

**Тип результата LMX:** `libssh2_uint64_t`.

```c
LIBSSH2_API libssh2_uint64_t libssh2_sftp_tell64 ( LIBSSH2_SFTP_HANDLE * handle )
```

libssh2_sftp_tell64 Возвращает текущее offset pointer чтения/записи.

**Нативный результат:** `libssh2_uint64_t`.

**Форма вызова [`libssh2_sftp_tell64`](../net.lm2#L31842):**

```lm2
net\ssh\libssh2\sftp_tell64(input_handle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sftp.c:2593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-2593)

Источник: [sftp.c:2589](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L2589) · [libssh2_sftp.h:281](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L281)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_tell64](https://libssh2.org/libssh2_sftp_tell64.html) · [Репозиторий: libssh2: libssh2_sftp_tell64](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L281)


<a id="method-capi_c5b364146b72541b"></a>
## `libssh2_sftp_unlink_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sftp` | `@LIBSSH2_SFTP` | Сессия подсистемы SFTP для операций с удалёнными файлами. † |
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `filename_len` | `uint` | Длина или размер данных, на которые ссылается `filename`. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_sftp_unlink_ex ( LIBSSH2_SFTP * sftp , const char * filename , unsigned int filename_len )
```

libssh2_sftp_unlink_ex Удалить файл с удаленного сервера

**Нативный результат:** `int`.

**Форма вызова [`libssh2_sftp_unlink_ex`](../net.lm2#L31405):**

```lm2
net\ssh\libssh2\sftp_unlink_ex(input_sftp input_filename input_filename_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sftp.c:2868](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-2868)

Источник: [sftp.c:2864](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L2864) · [libssh2_sftp.h:315](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L315)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_unlink_ex](https://libssh2.org/libssh2_sftp_unlink_ex.html) · [Репозиторий: libssh2: libssh2_sftp_unlink_ex](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L315)


<a id="method-capi_f73e2d46aa018fb8"></a>
## `libssh2_sftp_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `@LIBSSH2_SFTP_HANDLE` | Дескриптор удалённого файла или каталога, открытого через SFTP. † |
| `buffer` | `const_char_ptr` | Байты содержимого файла для передачи в удалённый файл. † |
| `count` | `size_t` | Число исходных байтов содержимого файла, предлагаемых для записи. † |

**Тип результата LMX:** `native_ssize_t`.

```c
LIBSSH2_API ssize_t libssh2_sftp_write ( LIBSSH2_SFTP_HANDLE * handle , const char * buffer , size_t count )
```

libssh2_sftp_write Запись данных в file handle.

**Нативный результат:** `ssize_t`.

**Форма вызова [`libssh2_sftp_write`](../net.lm2#L31262):**

```lm2
net\ssh\libssh2\sftp_write(input_handle input_buffer input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sftp.c:2298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=ru#line-2298)

Источник: [sftp.c:2294](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L2294) · [libssh2_sftp.h:267](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L267) · [sftp.c:2294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/sftp.c#L2294)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SFTP](https://ru.wikipedia.org/wiki/SFTP) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sftp_write](https://libssh2.org/libssh2_sftp_write.html) · [Репозиторий: libssh2: libssh2_sftp_write](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L267)


<a id="method-capi_bab9f4e3f5f3c953"></a>
## `libssh2_sign_sk`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |
| `sig` | `@@uchar` | Принимает сформированные байты подписи. † |
| `sig_len` | `@size_t` | Длина или размер данных, на которые ссылается `sig`. † |
| `data` | `const_uchar_ptr` | Байты сообщения для подписи выбранным ключом аутентификации. † |
| `data_len` | `size_t` | Длина или размер данных, на которые ссылается `data`. † |
| `abstract` | `@@` | Адрес прикладного контекста подписи, передаваемый по договору обработчика подписи. † |

**Тип результата LMX:** `int`.

```c
int libssh2_sign_sk ( LIBSSH2_SESSION * session , unsigned char * * sig , size_t * sig_len , const unsigned char * data , size_t data_len , void * * abstract )
```

**Нативный результат:** `int`.

**Форма вызова [`libssh2_sign_sk`](../net.lm2#L31232):**

```lm2
net\ssh\libssh2\sign_sk(input_session input_sig input_sig_len input_data input_data_len input_abstract)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [userauth.c:903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=ru#line-903)

Источник: [libssh2.h:442](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L442)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_sign_sk](https://libssh2.org/libssh2_sign_sk.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_b2920da4f2ecf27d"></a>
## `libssh2_trace`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |
| `bitmask` | `int` | Маска включаемых категорий трассировки и отладки libssh2. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_trace ( LIBSSH2_SESSION * session , int bitmask )
```

примечание примечание примечание libssh2_trace() не имеет function в сборках, которые не построены с включенной отладкой

**Нативный результат:** `int`.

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

**Форма вызова [`libssh2_trace`](../net.lm2#L30951):**

```lm2
net\ssh\libssh2\trace(input_session input_bitmask)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [misc.c:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fmisc.c&lang=ru#line-521) · [misc.c:603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fmisc.c&lang=ru#line-603)

Источник: [libssh2.h:1487](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1487) · [libssh2.h:1491](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1491) · [sftp_nonblock.c:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/sftp_nonblock.c#L218) · [libssh2.h:1487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1487)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_trace](https://libssh2.org/libssh2_trace.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_d3d7d932e64b5a15"></a>
## `libssh2_trace_sethandler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |
| `context` | `@` | Контекст приложения для обработчика трассировки SSH. † |
| `callback` | `libssh2_trace_handler_func` | Обработчик вывода трассировки libssh2. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_trace_sethandler ( LIBSSH2_SESSION * session , void * context , libssh2_trace_handler_func callback )
```

**Нативный результат:** `int`.

**Форма вызова [`libssh2_trace_sethandler`](../net.lm2#L31150):**

```lm2
net\ssh\libssh2\trace_sethandler(input_session input_context input_callback)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [misc.c:528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fmisc.c&lang=ru#line-528) · [misc.c:611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fmisc.c&lang=ru#line-611)

Источник: [libssh2.h:1506](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1506)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_trace_sethandler](https://libssh2.org/libssh2_trace_sethandler.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_dcbe8b7dab6343f5"></a>
## `libssh2_userauth_authenticated`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_userauth_authenticated ( LIBSSH2_SESSION * session )
```

libssh2_userauth_authenticated

**Результат:** 0, если еще не аутентифицирован 1, если аутентифицирован уже

**Форма вызова [`libssh2_userauth_authenticated`](../net.lm2#L31718):**

```lm2
net\ssh\libssh2\userauth_authenticated(input_session)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [userauth.c:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=ru#line-278)

Источник: [userauth.c:271](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/userauth.c#L271) · [libssh2.h:714](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L714)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_userauth_authenticated](https://libssh2.org/libssh2_userauth_authenticated.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_2f63f6fe3c1e96a0"></a>
## `libssh2_userauth_banner`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |
| `banner` | `@@char` | Текст идентификационного или аутентификационного баннера SSH, задаваемый или возвращаемый этой операцией. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_userauth_banner ( LIBSSH2_SESSION * session , char * * banner )
```

libssh2_userauth_banner

Получить баннерное сообщение с сервера, если оно доступно.
Если такое сообщение не отправлено сервером или попытка аутентификации не была предпринята, эта function возвращает LIBSSH2_ERROR_MISSING_AUTH_BANNER.

**Нативный результат:** `int`.

**Форма вызова [`libssh2_userauth_banner`](../net.lm2#L31176):**

```lm2
net\ssh\libssh2\userauth_banner(input_session input_banner)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [userauth.c:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=ru#line-254)

Источник: [userauth.c:247](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/userauth.c#L247) · [libssh2.h:712](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L712) · [userauth.c:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/userauth.c#L247)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_userauth_banner](https://libssh2.org/libssh2_userauth_banner.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_7f2103dcb411aac4"></a>
## `libssh2_userauth_hostbased_fromfile_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |
| `username` | `const_char_ptr` | Имя пользователя для аутентификации или настройки соединения. † |
| `username_len` | `uint` | Длина или размер данных, на которые ссылается `username`. † |
| `publickey` | `const_char_ptr` | Локальный файл открытого ключа для аутентификации SSH. † |
| `privatekey` | `const_char_ptr` | Локальный файл закрытого ключа для формирования подписи аутентификации SSH. † |
| `passphrase` | `const_char_ptr` | Пароль для расшифрования переданного закрытого ключа, если он зашифрован. † |
| `hostname` | `const_char_ptr` | Имя узла или сетевой адрес другой стороны соединения. † |
| `hostname_len` | `uint` | Длина или размер данных, на которые ссылается `hostname`. † |
| `local_username` | `const_char_ptr` | Имя локальной учётной записи, заявляемое при аутентификации SSH по узлу. † |
| `local_username_len` | `uint` | Длина или размер данных, на которые ссылается `local_username`. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_userauth_hostbased_fromfile_ex ( LIBSSH2_SESSION * session , const char * username , unsigned int username_len , const char * publickey , const char * privatekey , const char * passphrase , const char * hostname , unsigned int hostname_len , const char * local_username , unsigned int local_username_len )
```

libssh2_userauth_hostbased_fromfile_ex Аутентификация с использованием пары ключей, найденной в названных файлах.

**Нативный результат:** `int`.

**Форма вызова [`libssh2_userauth_hostbased_fromfile_ex`](../net.lm2#L30915):**

```lm2
net\ssh\libssh2\userauth_hostbased_fromfile_ex(input_session input_username input_username_len input_publickey input_privatekey input_passphrase input_hostname input_hostname_len input_local_username input_local_username_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [userauth.c:1239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=ru#line-1239)

Источник: [userauth.c:1235](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/userauth.c#L1235) · [libssh2.h:756](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L756) · [userauth.c:1235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/userauth.c#L1235)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_userauth_hostbased_fromfile_ex](https://libssh2.org/libssh2_userauth_hostbased_fromfile_ex.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_5c25bd71c5fa0b69"></a>
## `libssh2_userauth_keyboard_interactive_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |
| `username` | `const_char_ptr` | Имя пользователя для аутентификации или настройки соединения. † |
| `username_len` | `uint` | Длина или размер данных, на которые ссылается `username`. † |
| `response_callback` | `LIBSSH2_USERAUTH_KBDINT_RESPONSE_FUNC` | Обработчик, предоставляющий ответы на запросы сервера при интерактивной аутентификации. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_userauth_keyboard_interactive_ex ( LIBSSH2_SESSION * session , const char * username , unsigned int username_len , LIBSSH2_USERAUTH_KBDINT_RESPONSE_FUNC ( ( * response_callback ) ) )
```

response_callback снабжен заполненным array подсказок библиотеки, но клиент должен выделить и заполнить отдельные ответы. array ответов уже выделен. Данные ответов будут освобождены libssh2 после возврата callback, но до последующего вызова callback.

libssh2_userauth_keyboard_interactive_ex

Аутентификация с использованием аутентификации «запрос-ответ».

**Нативный результат:** `int`.

**Форма вызова `libssh2_userauth_keyboard_interactive_ex`:** Типы исходного объявления определены; тело нативного адаптера и допуск к вызову для этого сохранённого контракта ещё не сформированы.

**Реализация C:** [userauth.c:2374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=ru#line-2374)

Источник: [userauth.c:2368](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/userauth.c#L2368) · [libssh2.h:788](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L788) · [libssh2.h:795](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L795) · [userauth.c:2368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/userauth.c#L2368) · [libssh2.h:788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L788)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_userauth_keyboard_interactive_ex](https://libssh2.org/libssh2_userauth_keyboard_interactive_ex.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_39c7acb5656ff490"></a>
## `libssh2_userauth_list`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |
| `username` | `const_char_ptr` | Имя пользователя для аутентификации или настройки соединения. † |
| `username_len` | `uint` | Длина или размер данных, на которые ссылается `username`. † |

**Тип результата LMX:** `@char`.

```c
LIBSSH2_API char * libssh2_userauth_list ( LIBSSH2_SESSION * session , const char * username , unsigned int username_len )
```

Пользовательская аутентификация API

libssh2_userauth_list

Список method аутентификации приведет к успешному входу в систему, если "none" разрешен для этого пользователя. Не является общей конфигурацией для любого сервера SSH, хотя имя пользователя должно быть NULL или string с нулевым завершением.

**Нативный результат:** `char *`.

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

**Форма вызова [`libssh2_userauth_list`](../net.lm2#L30865):**

```lm2
net\ssh\libssh2\userauth_list(input_session input_username input_username_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [userauth.c:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=ru#line-238)

Источник: [userauth.c:230](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/userauth.c#L230) · [libssh2.h:708](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L708) · [libssh2.h:709](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L709) · [sftp.c:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/sftp.c#L186)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_userauth_list](https://libssh2.org/libssh2_userauth_list.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_6d47999b1b28d253"></a>
## `libssh2_userauth_password_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |
| `username` | `const_char_ptr` | Имя пользователя для аутентификации или настройки соединения. † |
| `username_len` | `uint` | Длина или размер данных, на которые ссылается `username`. † |
| `password` | `const_char_ptr` | Пароль для аутентификации или выработки ключа. † |
| `password_len` | `uint` | Длина или размер данных, на которые ссылается `password`. † |
| `passwd_change_cb` | `LIBSSH2_PASSWD_CHANGEREQ_FUNC` | Обработчик предоставления нового пароля по запросу сервера на смену пароля. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_userauth_password_ex ( LIBSSH2_SESSION * session , const char * username , unsigned int username_len , const char * password , unsigned int password_len , LIBSSH2_PASSWD_CHANGEREQ_FUNC ( ( * passwd_change_cb ) ) )
```

libssh2_userauth_password_ex

Старый простой вход

**Нативный результат:** `int`.

**Форма вызова `libssh2_userauth_password_ex`:** Типы исходного объявления определены; тело нативного адаптера и допуск к вызову для этого сохранённого контракта ещё не сформированы.

**Реализация C:** [userauth.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=ru#line-548)

Источник: [userauth.c:541](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/userauth.c#L541) · [libssh2.h:717](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L717) · [userauth.c:541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/userauth.c#L541)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_userauth_password_ex](https://libssh2.org/libssh2_userauth_password_ex.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_80c74a563918c3b1"></a>
## `libssh2_userauth_publickey`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |
| `username` | `const_char_ptr` | Имя пользователя для аутентификации или настройки соединения. † |
| `pubkeydata` | `const_uchar_ptr` | Закодированный открытый ключ, предлагаемый серверу для аутентификации. † |
| `pubkeydata_len` | `size_t` | Длина или размер данных, на которые ссылается `pubkeydata`. † |
| `sign_callback` | `LIBSSH2_USERAUTH_PUBLICKEY_SIGN_FUNC` | Прикладной обработчик формирования подписи аутентификации. † |
| `abstract` | `@@` | Адрес прикладного контекста подписи, передаваемый по договору обработчика подписи. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_userauth_publickey ( LIBSSH2_SESSION * session , const char * username , const unsigned char * pubkeydata , size_t pubkeydata_len , LIBSSH2_USERAUTH_PUBLICKEY_SIGN_FUNC ( ( * sign_callback ) ) , void * * abstract )
```

libssh2_userauth_publickey_ex Аутентификация с использованием внешней callback.

**Нативный результат:** `int`.

**Форма вызова `libssh2_userauth_publickey`:** Типы исходного объявления определены; тело нативного адаптера и допуск к вызову для этого сохранённого контракта ещё не сформированы.

**Реализация C:** [userauth.c:2072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=ru#line-2072)

Источник: [userauth.c:2068](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/userauth.c#L2068) · [libssh2.h:747](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L747) · [userauth.c:2068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/userauth.c#L2068)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_userauth_publickey](https://libssh2.org/libssh2_userauth_publickey.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_4c6e8a25c016e258"></a>
## `libssh2_userauth_publickey_fromfile_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |
| `username` | `const_char_ptr` | Имя пользователя для аутентификации или настройки соединения. † |
| `username_len` | `uint` | Длина или размер данных, на которые ссылается `username`. † |
| `publickey` | `const_char_ptr` | Локальный файл открытого ключа для аутентификации SSH. † |
| `privatekey` | `const_char_ptr` | Локальный файл закрытого ключа для формирования подписи аутентификации SSH. † |
| `passphrase` | `const_char_ptr` | Пароль для расшифрования переданного закрытого ключа, если он зашифрован. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_userauth_publickey_fromfile_ex ( LIBSSH2_SESSION * session , const char * username , unsigned int username_len , const char * publickey , const char * privatekey , const char * passphrase )
```

libssh2_userauth_publickey_fromfile_ex Аутентификация с использованием пары ключей, найденной в названных файлах.

**Нативный результат:** `int`.

**Форма вызова [`libssh2_userauth_publickey_fromfile_ex`](../net.lm2#L30886):**

```lm2
net\ssh\libssh2\userauth_publickey_fromfile_ex(input_session input_username input_username_len input_publickey input_privatekey input_passphrase)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [userauth.c:2047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=ru#line-2047)

Источник: [userauth.c:2043](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/userauth.c#L2043) · [libssh2.h:732](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L732) · [userauth.c:2043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/userauth.c#L2043)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_userauth_publickey_fromfile_ex](https://libssh2.org/libssh2_userauth_publickey_fromfile_ex.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_53d7382f4479ca49"></a>
## `libssh2_userauth_publickey_frommemory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |
| `username` | `const_char_ptr` | Имя пользователя для аутентификации или настройки соединения. † |
| `username_len` | `size_t` | Длина или размер данных, на которые ссылается `username`. † |
| `publickeyfiledata` | `const_char_ptr` | Содержимое файла открытого ключа в памяти для аутентификации. † |
| `publickeyfiledata_len` | `size_t` | Длина или размер данных, на которые ссылается `publickeyfiledata`. † |
| `privatekeyfiledata` | `const_char_ptr` | Содержимое файла закрытого ключа в памяти для подписи. † |
| `privatekeyfiledata_len` | `size_t` | Длина или размер данных, на которые ссылается `privatekeyfiledata`. † |
| `passphrase` | `const_char_ptr` | Пароль для расшифрования переданного закрытого ключа, если он зашифрован. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_userauth_publickey_frommemory ( LIBSSH2_SESSION * session , const char * username , size_t username_len , const char * publickeyfiledata , size_t publickeyfiledata_len , const char * privatekeyfiledata , size_t privatekeyfiledata_len , const char * passphrase )
```

libssh2_userauth_publickey_frommemory Аутентификация с использованием пары ключей из memory.

**Нативный результат:** `int`.

**Форма вызова [`libssh2_userauth_publickey_frommemory`](../net.lm2#L30850):**

```lm2
net\ssh\libssh2\userauth_publickey_frommemory(input_session input_username input_username_len input_publickeyfiledata input_publickeyfiledata_len input_privatekeyfiledata input_privatekeyfiledata_len input_passphrase)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [userauth.c:2017](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=ru#line-2017)

Источник: [userauth.c:2013](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/userauth.c#L2013) · [libssh2.h:779](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L779) · [userauth.c:2013](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/userauth.c#L2013)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_userauth_publickey_frommemory](https://libssh2.org/libssh2_userauth_publickey_frommemory.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_440751f915e4f005"></a>
## `libssh2_userauth_publickey_sk`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH-сессия и состояние согласованного протокола. † |
| `username` | `const_char_ptr` | Имя пользователя для аутентификации или настройки соединения. † |
| `username_len` | `size_t` | Длина или размер данных, на которые ссылается `username`. † |
| `pubkeydata` | `const_uchar_ptr` | Закодированный открытый ключ, предлагаемый серверу для аутентификации. † |
| `pubkeydata_len` | `size_t` | Длина или размер данных, на которые ссылается `pubkeydata`. † |
| `privatekeydata` | `const_char_ptr` | Метаданные закрытого ключа аппаратного ключа безопасности в памяти для аутентификации. † |
| `privatekeydata_len` | `size_t` | Длина или размер данных, на которые ссылается `privatekeydata`. † |
| `passphrase` | `const_char_ptr` | Пароль для расшифрования переданного закрытого ключа, если он зашифрован. † |
| `sign_callback` | `LIBSSH2_USERAUTH_SK_SIGN_FUNC` | Прикладной обработчик формирования подписи аутентификации. † |
| `abstract` | `@@` | Адрес прикладного контекста подписи, передаваемый по договору обработчика подписи. † |

**Тип результата LMX:** `int`.

```c
LIBSSH2_API int libssh2_userauth_publickey_sk ( LIBSSH2_SESSION * session , const char * username , size_t username_len , const unsigned char * pubkeydata , size_t pubkeydata_len , const char * privatekeydata , size_t privatekeydata_len , const char * passphrase , LIBSSH2_USERAUTH_SK_SIGN_FUNC ( ( * sign_callback ) ) , void * * abstract )
```

libssh2_userauth_publickey_sk

Аутентификация с использованием внешней callback

**Нативный результат:** `int`.

**Форма вызова `libssh2_userauth_publickey_sk`:** Типы исходного объявления определены; тело нативного адаптера и допуск к вызову для этого сохранённого контракта ещё не сформированы.

**Реализация C:** [userauth.c:2393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=ru#line-2393)

Источник: [userauth.c:2387](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/userauth.c#L2387) · [libssh2.h:808](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L808) · [userauth.c:2387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libssh2/src/userauth.c#L2387)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_userauth_publickey_sk](https://libssh2.org/libssh2_userauth_publickey_sk.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_9de08b4af9d25c94"></a>
## `libssh2_version`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `req_version_num` | `int` | Минимальная требуемая версия libssh2 в виде числовой константы версии. † |

**Тип результата LMX:** `const_char_ptr`.

```c
LIBSSH2_API const char * libssh2_version ( int req_version_num )
```

**Нативный результат:** `const char *`.

**Форма вызова [`libssh2_version`](../net.lm2#L30012):**

```lm2
net\ssh\libssh2\version(input_req_version_num)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [version.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fversion.c&lang=ru#line-43)

Источник: [libssh2.h:1076](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1076)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH) · [Документация: libssh2_version](https://libssh2.org/libssh2_version.html) · [Репозиторий: libssh2](https://github.com/libssh2/libssh2)
