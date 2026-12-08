# postgresql:postgresql-libpq — справка по методам

Закреплённая версия исходников: `18.7`. Лицензия: PostgreSQL AND BSD-3-Clause (поддержка SHA1/SHA2/MD5/snprintf) AND ISC (inet_net_ntop/timingsafe_bcmp).

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_5107febc49b524a0"></a>
## `PQbackendPID`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@const_PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQbackendPID ( const PGconn * conn )
```

**Нативный результат:** `int`.

**Форма вызова [`PQbackendPID`](../db.lm2#L24189):**

```lm2
db\sql\postgresql_libpq\PQbackendPID(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-connect.c:7680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7680)

Источник: [libpq-fe.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L416)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQbackendPID](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_f8a2286951973cb0"></a>
## `PQbinaryTuples`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `@const_PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |

**Тип результата LMX:** `int`.

```c
extern int PQbinaryTuples ( const PGresult * res )
```

**Нативный результат:** `int`.

**Форма вызова [`PQbinaryTuples`](../db.lm2#L24319):**

```lm2
db\sql\postgresql_libpq\PQbinaryTuples(input_res)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:3528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3528)

Источник: [libpq-fe.h:591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L591)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQbinaryTuples](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_fa9c4e69f0a819e8"></a>
## `PQcancel`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cancel` | `@PGcancel` | Дескриптор отмены запроса PostgreSQL. † |
| `errbuf` | `@char` | Место записи сообщения об ошибке при неудачной отправке отмены запроса. † |
| `errbufsize` | `int` | Длина или размер данных, на которые ссылается `errbuf`. † |

**Тип результата LMX:** `int`.

```c
extern int PQcancel ( PGcancel * cancel , char * errbuf , int errbufsize )
```

устаревшая версия PQcancelBlocking, но безопасная для сигналов

PQcancel: старый, незашифрованный, но безопасный способ запроса отмены запроса.

return value — true, если запрос на отмену был успешно отправлен, и false — в противном случае (в этом случае доступно сообщение об ошибке).
Примечание: успешная отправка не является гарантией того, что на бэкэнде будет какой-либо эффект.  Приложение должно считать результат операции как обычно.

В случае сбоя сообщение об ошибке сохраняется в файле *errbuf, который должен иметь размер errbufsize (рекомендуемый размер — 256 byte).  *errbuf не изменяется при успешном завершении.

Внимание: мы хотим, чтобы эту процедуру можно было безопасно вызывать из обработчика сигнала (например, приложение может захотеть вызвать ее в обработчике SIGINT).
Это означает, что мы не можем использовать какую-либо подпрограмму библиотеки C, которая может быть нереентерабельной.
malloc/free часто не являются реентерабельными, и все, что может их вызвать, столь же опасно.  По этой причине мы избегаем здесь sprintf.  Создание сообщений об ошибках с помощью strcpy/strcat утомительно, но должно быть вполне безопасно.
Мы также сохраняем/восстанавливаем errno, если поддержка обработчика сигнала не поддерживается.

**Нативный результат:** `int`.

**Форма вызова [`PQcancel`](../db.lm2#L22533):**

```lm2
db\sql\postgresql_libpq\PQcancel(input_cancel input_errbuf input_errbufsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-cancel.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-548)

Источник: [fe-cancel.c:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L527) · [libpq-fe.h:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L392) · [libpq-fe.h:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L393)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcancel](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-DEPRECATED) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_70eae5f8c63379e6"></a>
## `PQcancelBlocking`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cancelConn` | `@PGcancelConn` | Дескриптор отмены запроса PostgreSQL. † |

**Тип результата LMX:** `int`.

```c
extern int PQcancelBlocking ( PGcancelConn * cancelConn )
```

отправить запрос на отмену блокировки

PQcancelBlocking

Отправьте запрос на отмену в режиме блокировки.
Возвращает 1 в случае успеха, 0 в противном случае.

**Нативный результат:** `int`.

**Форма вызова [`PQcancelBlocking`](../db.lm2#L23858):**

```lm2
db\sql\postgresql_libpq\PQcancelBlocking(input_cancelConn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-cancel.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-190)

Источник: [fe-cancel.c:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L183) · [libpq-fe.h:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L374) · [libpq-fe.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L375)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcancelBlocking](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_9f97df9e67db915e"></a>
## `PQcancelCreate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `@PGcancelConn`.

```c
extern PGcancelConn * PQcancelCreate ( PGconn * conn )
```

Создайте PGcancelConn, который будет использоваться для отмены запроса к данному PGconn.

PQcancelCreate

Создайте и верните PGcancelConn, который можно использовать для безопасной отмены запроса по данному соединению.

Для этого необходимо либо следовать неблокирующему потоку через PQcancelStart() и PQcancelPoll(), либо блокировать PQcancelBlocking().

**Нативный результат:** `PGcancelConn *`.

**Форма вызова [`PQcancelCreate`](../db.lm2#L24033):**

```lm2
db\sql\postgresql_libpq\PQcancelCreate(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-cancel.c:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-68)

Источник: [fe-cancel.c:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L58) · [libpq-fe.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L368) · [libpq-fe.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L369)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcancelCreate](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_c6fb27c4eff24317"></a>
## `PQcancelErrorMessage`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cancelConn` | `@const_PGcancelConn` | Дескриптор отмены запроса PostgreSQL. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQcancelErrorMessage ( const PGcancelConn * cancelConn )
```

PQcancelErrorMessage

Возвращает сообщение об ошибке, сгенерированное последней операцией отмены соединения.

**Нативный результат:** `char *`.

**Форма вызова [`PQcancelErrorMessage`](../db.lm2#L24152):**

```lm2
db\sql\postgresql_libpq\PQcancelErrorMessage(input_cancelConn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-cancel.c:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-325)

Источник: [fe-cancel.c:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L318) · [libpq-fe.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L381)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcancelErrorMessage](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_3e0829bd7543e63f"></a>
## `PQcancelFinish`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cancelConn` | `@PGcancelConn` | Дескриптор отмены запроса PostgreSQL. † |

```c
extern void PQcancelFinish ( PGcancelConn * cancelConn )
```

PQcancelFinish

Закрывает и освобождает отмену соединения.

**Нативный результат:** `void`.

**Форма вызова [`PQcancelFinish`](../db.lm2#L23873):**

```lm2
db\sql\postgresql_libpq\PQcancelFinish(input_cancelConn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-cancel.c:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-353)

Источник: [fe-cancel.c:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L347) · [libpq-fe.h:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L383)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcancelFinish](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_8994332913ba2743"></a>
## `PQcancelPoll`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cancelConn` | `@PGcancelConn` | Дескриптор отмены запроса PostgreSQL. † |

**Тип результата LMX:** `PostgresPollingStatusType`.

```c
extern PostgresPollingStatusType PQcancelPoll ( PGcancelConn * cancelConn )
```

опросить неблокирующий запрос на отмену

PQcancelPoll

Опрос отмены соединения. Подробности использования см. в PQconnectPoll.

**Нативный результат:** `PostgresPollingStatusType`.

**Форма вызова [`PQcancelPoll`](../db.lm2#L23848):**

```lm2
db\sql\postgresql_libpq\PQcancelPoll(input_cancelConn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-cancel.c:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-226)

Источник: [fe-cancel.c:220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L220) · [libpq-fe.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L377) · [libpq-fe.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L378)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcancelPoll](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_607ebb38b6676160"></a>
## `PQcancelReset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cancelConn` | `@PGcancelConn` | Дескриптор отмены запроса PostgreSQL. † |

```c
extern void PQcancelReset ( PGcancelConn * cancelConn )
```

PQcancelReset

Сбрасывает соединение отмены, чтобы его можно было повторно использовать для отправки нового запроса на отмену.

**Нативный результат:** `void`.

**Форма вызова [`PQcancelReset`](../db.lm2#L23879):**

```lm2
db\sql\postgresql_libpq\PQcancelReset(input_cancelConn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-cancel.c:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-337)

Источник: [fe-cancel.c:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L330) · [libpq-fe.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L382)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcancelReset](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_4968037a8dbc9cbd"></a>
## `PQcancelSocket`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cancelConn` | `@const_PGcancelConn` | Дескриптор отмены запроса PostgreSQL. † |

**Тип результата LMX:** `int`.

```c
extern int PQcancelSocket ( const PGcancelConn * cancelConn )
```

PQcancelSocket

Получите socket отмены соединения.

**Нативный результат:** `int`.

**Форма вызова [`PQcancelSocket`](../db.lm2#L24142):**

```lm2
db\sql\postgresql_libpq\PQcancelSocket(input_cancelConn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-cancel.c:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-313)

Источник: [fe-cancel.c:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L307) · [libpq-fe.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L380)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcancelSocket](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_fa5e0b3a6fa019d3"></a>
## `PQcancelStart`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cancelConn` | `@PGcancelConn` | Дескриптор отмены запроса PostgreSQL. † |

**Тип результата LMX:** `int`.

```c
extern int PQcancelStart ( PGcancelConn * cancelConn )
```

выдать запрос на отмену неблокирующим способом

PQcancelStart

Начинает отправку запроса на отмену в неблокирующем режиме. Возвращает 1 в случае успеха, 0 в противном случае.

**Нативный результат:** `int`.

**Форма вызова [`PQcancelStart`](../db.lm2#L23864):**

```lm2
db\sql\postgresql_libpq\PQcancelStart(input_cancelConn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-cancel.c:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-204)

Источник: [fe-cancel.c:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L197) · [libpq-fe.h:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L371) · [libpq-fe.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L372)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcancelStart](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_977960365a229020"></a>
## `PQcancelStatus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cancelConn` | `@const_PGcancelConn` | Дескриптор отмены запроса PostgreSQL. † |

**Тип результата LMX:** `ConnStatusType`.

```c
extern ConnStatusType PQcancelStatus ( const PGcancelConn * cancelConn )
```

PQcancelStatus

Получите статус отмены соединения.

**Нативный результат:** `ConnStatusType`.

**Форма вызова [`PQcancelStatus`](../db.lm2#L24132):**

```lm2
db\sql\postgresql_libpq\PQcancelStatus(input_cancelConn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-cancel.c:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-302)

Источник: [fe-cancel.c:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L296) · [libpq-fe.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L379)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcancelStatus](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_e10be9994d432cd9"></a>
## `PQchangePassword`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `user` | `const_char_ptr` | Имя роли или пользователя PostgreSQL для аутентификации либо обработки пароля. † |
| `passwd` | `const_char_ptr` | Пароль для аутентификации или выработки ключа. † |

**Тип результата LMX:** `@PGresult`.

```c
extern PGresult * PQchangePassword ( PGconn * conn , const char * user , const char * passwd )
```

PQchangePassword — экспортированная процедура смены пароля.

Это предназначено для использования клиентскими приложениями, которые хотят изменить пароль пользователя. Пароль не отправляется в открытом виде, поскольку он зашифрован на стороне клиента. Это хорошо, поскольку гарантирует, что сервер никогда не узнает пароль в открытом виде и, следовательно, не попадет в журналы, на экраны pg_stat и т. д. Шифрование пароля выполняется с помощью PQencryptPasswordConn(), которому в качестве argument алгоритма передается NULL. Следовательно, шифрование выполняется в соответствии с настройкой сервера password_encryption. Мы экспортируем function, чтобы клиенты не зависели от конкретных деталей реализации в отношении того, как сервер меняет пароли.

argument — это object подключения, имя SQL целевого пользователя и пароль в виде открытого текста.

return value — это PGresult выполненного оператора ALTER USER  или NULL, если мы никогда этого не добьемся. Вызывающая сторона отвечает за PQclear() за возвращенный PGresult.

PQresultStatus() следует вызывать для проверки return value на наличие ошибок, а PQerrorMessage() — для получения дополнительной информации о таких ошибках.

**Нативный результат:** `PGresult *`.

**Форма вызова [`PQchangePassword`](../db.lm2#L22894):**

```lm2
db\sql\postgresql_libpq\PQchangePassword(input_conn input_user input_passwd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-auth.c:1533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=ru#line-1533)

Источник: [fe-auth.c:1507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-auth.c#L1507) · [libpq-fe.h:812](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L812)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQchangePassword](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_90fbffab2fd99ea4"></a>
## `PQclear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `@PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |

```c
extern void PQclear ( PGresult * res )
```

Удалить PGresult

PQclear — освобождает memory, связанную с PGresult.

**Нативный результат:** `void`.

**Фрагмент исходного примера:**

```c
res = PQexec(conn,
			 "SELECT pg_catalog.set_config('search_path', '', false)");
if (PQresultStatus(res) != PGRES_TUPLES_OK)
{
	fprintf(stderr, "SET failed: %s", PQerrorMessage(conn));
	PQclear(res);
	exit_nicely(conn);
}

/*
 * Should PQclear PGresult whenever it is no longer needed to avoid memory
 * leaks
 */
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: PostgreSQL AND BSD-3-Clause (поддержка SHA1/SHA2/MD5/snprintf) AND ISC (inet_net_ntop/timingsafe_bcmp). Пример не запускался (NOT_RUN). Условия запуска: PostgreSQL и conninfo в argv либо переменных окружения PG*; по умолчанию dbname=postgres.

**Форма вызова [`PQclear`](../db.lm2#L24111):**

```lm2
db\sql\postgresql_libpq\PQclear(input_res)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-727)

Источник: [fe-exec.c:722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L722) · [libpq-fe.h:622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L622) · [libpq-fe.h:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L623) · [testlibpq.c:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq.c#L56)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQclear](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_8dde6bdd53981b7c"></a>
## `PQclientEncoding`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@const_PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQclientEncoding ( const PGconn * conn )
```

**Нативный результат:** `int`.

**Форма вызова [`PQclientEncoding`](../db.lm2#L24194):**

```lm2
db\sql\postgresql_libpq\PQclientEncoding(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-connect.c:7734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7734)

Источник: [libpq-fe.h:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L421)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQclientEncoding](https://www.postgresql.org/docs/18/libpq-control.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_a0999f2735e6cf5f"></a>
## `PQclosePortal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `portal` | `const_char_ptr` | Имя серверного портала, обозначающего выполнение запроса или курсор. † |

**Тип результата LMX:** `@PGresult`.

```c
extern PGresult * PQclosePortal ( PGconn * conn , const char * portal )
```

PQclosePortal Закрыть ранее созданный портал.

Это то же самое, что и PQclosePrepared, но для порталов.  Обратите внимание, что на данный момент libpq на самом деле не предоставляет клиенту порталы; но это можно использовать с порталом, созданным командой SQL DECLARE CURSOR .

**Нативный результат:** `PGresult *`.

**Форма вызова [`PQclosePortal`](../db.lm2#L22768):**

```lm2
db\sql\postgresql_libpq\PQclosePortal(input_conn input_portal)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:2556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2556)

Источник: [fe-exec.c:2547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2547) · [libpq-fe.h:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L618)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQclosePortal](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_7fb238ddd3fa4ec1"></a>
## `PQclosePrepared`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `stmt` | `const_char_ptr` | Имя подготовленного оператора на сервере; пустое имя выбирает безымянный оператор. † |

**Тип результата LMX:** `@PGresult`.

```c
extern PGresult * PQclosePrepared ( PGconn * conn , const char * stmt )
```

Закрыть подготовленные заявления и порталы

PQclosePrepared Закрыть ранее подготовленный оператор.

Если запрос даже не был отправлен, верните NULL; conn->errorMessage установлено на соответствующее сообщение.
Если запрос был отправлен, возвращается новый PGresult (который может указывать либо на успех, либо на неудачу).  В случае успеха PGresult содержит статус PGRES_COMMAND_OK. Пользователь несет ответственность за освобождение PGresult с помощью PQclear() после завершения работы с ним.

**Нативный результат:** `PGresult *`.

**Форма вызова [`PQclosePrepared`](../db.lm2#L22834):**

```lm2
db\sql\postgresql_libpq\PQclosePrepared(input_conn input_stmt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:2538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2538)

Источник: [fe-exec.c:2526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2526) · [libpq-fe.h:616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L616) · [libpq-fe.h:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L617)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQclosePrepared](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_e34dd28f18bfbe2f"></a>
## `PQcmdStatus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `@PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQcmdStatus ( PGresult * res )
```

**Нативный результат:** `char *`.

**Форма вызова [`PQcmdStatus`](../db.lm2#L24095):**

```lm2
db\sql\postgresql_libpq\PQcmdStatus(input_res)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:3783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3783)

Источник: [libpq-fe.h:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L600)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcmdStatus](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-NONSELECT) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_7847128c5218b21a"></a>
## `PQcmdTuples`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `@PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQcmdTuples ( PGresult * res )
```

PQcmdTuples — если последней командой была INSERT/UPDATE/DELETE/MERGE/MOVE/FETCH/COPY, , верните string, содержащую количество вставленных/затронутых кортежей. Если нет, верните "".

XXX: вероятно, это должно вернуть int.

**Нативный результат:** `char *`.

**Форма вызова [`PQcmdTuples`](../db.lm2#L24102):**

```lm2
db\sql\postgresql_libpq\PQcmdTuples(input_res)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:3853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3853)

Источник: [fe-exec.c:3844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3844) · [libpq-fe.h:603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L603)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcmdTuples](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-NONSELECT) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_9a1e18835fd02f0a"></a>
## `PQconndefaults`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@PQconninfoOption`.

```c
extern PQconninfoOption * PQconndefaults ( void )
```

получить информацию о вариантах подключения, известных PQconnectdb

PQconndefaults

Создайте array параметров подключения по умолчанию, который идентифицирует все доступные параметры и показывает все значения по умолчанию, доступные из среды и т. д. В случае ошибки (например, нехватки memory) возвращается NULL.

Используя эту function, приложение может определить все возможные параметры и их текущие значения по умолчанию.

примечание: начиная с PostgreSQL 7.0, возвращаемый array распределяется динамически и должен быть освобожден, когда он больше не нужен, с помощью PQconninfoFree().  (Ранее
версии возвращаемый array был статическим, но это не является thread-safe.) Приложения до 7.0, использующие эту function, будут видеть небольшую утечку memory, пока они не будут обновлены для вызова PQconninfoFree.

**Нативный результат:** `PQconninfoOption *`.

**Форма вызова [`PQconndefaults`](../db.lm2#L23787):**

```lm2
db\sql\postgresql_libpq\PQconndefaults()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [fe-connect.c:2193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-2193)

Источник: [fe-connect.c:2176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L2176) · [libpq-fe.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L345) · [libpq-fe.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L346)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconndefaults](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_40aedac9b316bbf2"></a>
## `PQconnectPoll`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `PostgresPollingStatusType`.

```c
extern PostgresPollingStatusType PQconnectPoll ( PGconn * conn )
```

---------------- PQconnectPoll

Опрос асинхронного соединения.

Возвращает PostgresPollingStatusType.
Прежде чем вызывать эту function, используйте select(2), чтобы определить, когда поступили данные.

Вы должны вызвать PQfinish независимо от того, завершится неудачно или нет.

Эта function и PQconnectStart предназначены для обеспечения возможности установления соединений без блокировки выполнения вашей программы при удаленном вводе-выводе. Однако есть ряд предостережений:

o Если вы вызываете PQtrace, убедитесь, что object stream, в который вы отслеживаете, не блокируется.
o Если вы не укажете адрес IP для удаленного хоста (т. е. вместо этого вы укажете имя хоста), то PQconnectStart заблокируется при getaddrinfo.  Все будет в порядке, если вы используете socket Unix (т. е. не указывая ни имени хоста, ни адреса хоста).
o Если ваш сервер хочет использовать аутентификацию Kerberos, вы должны указать как имя хоста, так и адрес хоста, иначе эта function может заблокироваться при gethostname.

----------------

**Нативный результат:** `PostgresPollingStatusType`.

**Форма вызова [`PQconnectPoll`](../db.lm2#L23890):**

```lm2
db\sql\postgresql_libpq\PQconnectPoll(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-connect.c:2908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-2908)

Источник: [fe-connect.c:2880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L2880) · [libpq-fe.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L328)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconnectPoll](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_eef84ccdc21c5c80"></a>
## `PQconnectStart`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conninfo` | `const_char_ptr` | Спецификация соединения с параметрами подключения PostgreSQL или URI соединения. † |

**Тип результата LMX:** `@PGconn`.

```c
extern PGconn * PQconnectStart ( const char * conninfo )
```

Асинхронный (неблокирующий)

PQconnectStart

Начинает установку соединения с серверной частью postgres через мастера почты, используя информацию о соединении в string.

См. комментарий к PQconnectdb для определения format string.

Возвращает PGconn*.  Если возвращается NULL, произошла ошибка malloc, и вам не следует пытаться продолжить это соединение.  Если field состояния возвращаемого соединения — CONNECTION_BAD, произошла ошибка. В этом случае вам следует вызвать PQfinish для получения результата (возможно, сначала проверив сообщение об ошибке).  В этом случае другие field structure могут оказаться недействительными.  Если field статуса отличается от CONNECTION_BAD, то этот этап пройден успешно — вызовите PQconnectPoll, используя select(2), чтобы узнать, когда это необходимо.

См. PQconnectPoll для получения дополнительной информации.

**Нативный результат:** `PGconn *`.

**Форма вызова [`PQconnectStart`](../db.lm2#L22278):**

```lm2
db\sql\postgresql_libpq\PQconnectStart(input_conninfo)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-connect.c:948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-948)

Источник: [fe-connect.c:928](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L928) · [libpq-fe.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L324) · [libpq-fe.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L325)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconnectStart](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_4b1e62b8ab47b6d0"></a>
## `PQconnectStartParams`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `keywords` | `const_char_ptr_const_ptr` | Массив имён параметров подключения PostgreSQL с завершающим NULL. † |
| `values` | `const_char_ptr_const_ptr` | Значения параметров подключения, соответствующие массиву keywords. † |
| `expand_dbname` | `int` | Признак разрешения развёртывания первого значения dbname как строки или URI подключения. † |

**Тип результата LMX:** `@PGconn`.

```c
extern PGconn * PQconnectStartParams ( const char * const * keywords , const char * const * values , int expand_dbname )
```

PQconnectStartParams

Начинает установление соединения с серверной частью postgres через postmaster, используя информацию о соединении в structure.

См. комментарий к PQconnectdbParams для определения format string.

Возвращает PGconn*.  Если возвращается NULL, произошла ошибка malloc, и вам не следует пытаться продолжить это соединение.  Если field состояния возвращаемого соединения — CONNECTION_BAD, произошла ошибка. В этом случае вам следует вызвать PQfinish для получения результата (возможно, сначала проверив сообщение об ошибке).  В этом случае другие field structure могут оказаться недействительными.  Если field статуса отличается от CONNECTION_BAD, то этот этап пройден успешно — вызовите PQconnectPoll, используя select(2), чтобы узнать, когда это необходимо.

См. PQconnectPoll для получения дополнительной информации.

**Нативный результат:** `PGconn *`.

**Форма вызова [`PQconnectStartParams`](../db.lm2#L22410):**

```lm2
db\sql\postgresql_libpq\PQconnectStartParams(input_keywords input_values input_expand_dbname)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-connect.c:867](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-867)

Источник: [fe-connect.c:847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L847) · [libpq-fe.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L326)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconnectStartParams](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_2ddfc3605fd1818d"></a>
## `PQconnectdb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conninfo` | `const_char_ptr` | Спецификация соединения с параметрами подключения PostgreSQL или URI соединения. † |

**Тип результата LMX:** `@PGconn`.

```c
extern PGconn * PQconnectdb ( const char * conninfo )
```

Синхронный (блокирующий)

PQconnectdb

устанавливает соединение с серверной частью postgres через мастера почты, используя информацию о соединении в string.

string conninfo представляет собой список разделенных пробелами

опция = значение

определения или URI (подробную информацию см. в документации). Значение может быть одним значением, не содержащим пробелов, или string в одинарных кавычках. Если в любом месте значения должна появиться одиночная кавычка, ее необходимо экранировать обратной косой чертой, например \'

Возвращает PGconn*, который необходим для всех последующих вызовов libpq, или NULL, если memory allocation не удалось.
Если field состояния возвращаемого соединения — CONNECTION_BAD, то некоторые field могут быть обнулены вместо допустимых значений.

Вам следует вызвать PQfinish (если conn не NULL) независимо от того, был ли этот вызов успешным.

**Нативный результат:** `PGconn *`.

**Фрагмент исходного примера:**

```c
	conninfo = argv[1];
else
	conninfo = "dbname = postgres";

/* Make a connection to the database */
conn = PQconnectdb(conninfo);

/* Check to see that the backend connection was successfully made */
if (PQstatus(conn) != CONNECTION_OK)
{
	fprintf(stderr, "%s", PQerrorMessage(conn));
	exit_nicely(conn);
}
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: PostgreSQL AND BSD-3-Clause (поддержка SHA1/SHA2/MD5/snprintf) AND ISC (inet_net_ntop/timingsafe_bcmp). Пример не запускался (NOT_RUN). Условия запуска: PostgreSQL и conninfo в argv либо переменных окружения PG*; по умолчанию dbname=postgres.

**Форма вызова [`PQconnectdb`](../db.lm2#L22284):**

```lm2
db\sql\postgresql_libpq\PQconnectdb(input_conninfo)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-connect.c:820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-820)

Источник: [fe-connect.c:796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L796) · [libpq-fe.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L330) · [libpq-fe.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L331) · [testlibpq.c:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq.c#L41)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconnectdb](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_c898e74dc9435a92"></a>
## `PQconnectdbParams`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `keywords` | `const_char_ptr_const_ptr` | Массив имён параметров подключения PostgreSQL с завершающим NULL. † |
| `values` | `const_char_ptr_const_ptr` | Значения параметров подключения, соответствующие массиву keywords. † |
| `expand_dbname` | `int` | Признак разрешения развёртывания первого значения dbname как строки или URI подключения. † |

**Тип результата LMX:** `@PGconn`.

```c
extern PGconn * PQconnectdbParams ( const char * const * keywords , const char * const * values , int expand_dbname )
```

PQconnectdbParams

устанавливает соединение с серверной частью postgres через постмастера, используя информацию о соединении в двух array.

array ключевых слов определяется как

const char *params[] = {"option1", "option2", NULL}

array значений определяется как

const char *values[] = {"value1", "value2", NULL}

Возвращает PGconn*, который необходим для всех последующих вызовов libpq, или NULL, если memory allocation не удалось.
Если field состояния возвращаемого соединения — CONNECTION_BAD, то некоторые field могут быть обнулены вместо допустимых значений.

Вам следует вызвать PQfinish (если conn не NULL) независимо от того, был ли этот вызов успешным.

**Нативный результат:** `PGconn *`.

**Форма вызова [`PQconnectdbParams`](../db.lm2#L22418):**

```lm2
db\sql\postgresql_libpq\PQconnectdbParams(input_keywords input_values input_expand_dbname)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-connect.c:765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-765)

Источник: [fe-connect.c:742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L742) · [libpq-fe.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L332)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconnectdbParams](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_c3a619e8250a7eeb"></a>
## `PQconnectionNeedsPassword`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@const_PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQconnectionNeedsPassword ( const PGconn * conn )
```

**Нативный результат:** `int`.

**Форма вызова [`PQconnectionNeedsPassword`](../db.lm2#L24199):**

```lm2
db\sql\postgresql_libpq\PQconnectionNeedsPassword(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-connect.c:7697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7697)

Источник: [libpq-fe.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L418)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconnectionNeedsPassword](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_3567d8859dfc4107"></a>
## `PQconnectionUsedGSSAPI`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@const_PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQconnectionUsedGSSAPI ( const PGconn * conn )
```

**Нативный результат:** `int`.

**Форма вызова [`PQconnectionUsedGSSAPI`](../db.lm2#L24204):**

```lm2
db\sql\postgresql_libpq\PQconnectionUsedGSSAPI(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-connect.c:7723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7723)

Источник: [libpq-fe.h:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L420)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconnectionUsedGSSAPI](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_fd90d2e5a36024f0"></a>
## `PQconnectionUsedPassword`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@const_PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQconnectionUsedPassword ( const PGconn * conn )
```

**Нативный результат:** `int`.

**Форма вызова [`PQconnectionUsedPassword`](../db.lm2#L24209):**

```lm2
db\sql\postgresql_libpq\PQconnectionUsedPassword(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-connect.c:7712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7712)

Источник: [libpq-fe.h:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L419)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconnectionUsedPassword](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_6cf3398d17f83664"></a>
## `PQconninfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `@PQconninfoOption`.

```c
extern PQconninfoOption * PQconninfo ( PGconn * conn )
```

вернуть параметры подключения, используемые при реальном соединении

Вернуть параметры подключения, используемые для подключения

**Нативный результат:** `PQconninfoOption *`.

**Форма вызова [`PQconninfo`](../db.lm2#L24064):**

```lm2
db\sql\postgresql_libpq\PQconninfo(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-connect.c:7421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7421)

Источник: [fe-connect.c:7417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L7417) · [libpq-fe.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L351) · [libpq-fe.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L352)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconninfo](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_52121c86e83cf04b"></a>
## `PQconninfoFree`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `connOptions` | `@PQconninfoOption` | Освобождаемый массив разобранных параметров подключения. † |

```c
extern void PQconninfoFree ( PQconninfoOption * connOptions )
```

освободить structure данных, возвращаемую PQconndefaults() или PQconninfoParse()

**Нативный результат:** `void`.

**Форма вызова [`PQconninfoFree`](../db.lm2#L24121):**

```lm2
db\sql\postgresql_libpq\PQconninfoFree(input_connOptions)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-connect.c:7465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7465)

Источник: [libpq-fe.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L354) · [libpq-fe.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L355)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconninfoFree](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_40dd27759e00f603"></a>
## `PQconninfoParse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conninfo` | `const_char_ptr` | Спецификация соединения с параметрами подключения PostgreSQL или URI соединения. † |
| `errmsg` | `@@char` | Принимает выделенный диагностический текст при ошибке разбора строки подключения. † |

**Тип результата LMX:** `@PQconninfoOption`.

```c
extern PQconninfoOption * PQconninfoParse ( const char * conninfo , char * * errmsg )
```

проанализировать параметры подключения так же, как PQconnectdb

PQconninfoParse

Разберите string, например, PQconnectdb(), и верните результирующий array параметров подключения.  NULL возвращается в случае сбоя.
Результат содержит только параметры, указанные непосредственно в string, а не возможные значения по умолчанию.

Если errmsg не NULL, *errmsg устанавливается в NULL в случае успеха или в string malloc в случае неудачи (используйте PQfreemem, чтобы освободить ее).  В условиях нехватки memory как *errmsg, так и результат может быть NULL.

примечание: возвращаемый array распределяется динамически и должен быть освобожден, когда он больше не нужен, с помощью PQconninfoFree().

**Нативный результат:** `PQconninfoOption *`.

**Форма вызова [`PQconninfoParse`](../db.lm2#L22458):**

```lm2
db\sql\postgresql_libpq\PQconninfoParse(input_conninfo input_errmsg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-connect.c:6181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-6181)

Источник: [fe-connect.c:6165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L6165) · [libpq-fe.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L348) · [libpq-fe.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L349)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconninfoParse](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_821206aeb06f01c3"></a>
## `PQconsumeInput`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQconsumeInput ( PGconn * conn )
```

Потребляйте все доступные входные данные из серверной части. 0 возврат: какая-то проблема. 1 возврат: нет проблем.

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
	fprintf(stderr, "select() failed: %s\n", strerror(errno));
	exit_nicely(conn);
}

/* Now check for input */
PQconsumeInput(conn);
while ((notify = PQnotifies(conn)) != NULL)
{
	fprintf(stderr,
			"ASYNC NOTIFY of '%s' received from backend PID %d\n",
			notify->relname, notify->be_pid);
	PQfreemem(notify);
	nnotifies++;
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: PostgreSQL AND BSD-3-Clause (поддержка SHA1/SHA2/MD5/snprintf) AND ISC (inet_net_ntop/timingsafe_bcmp). Пример не запускался (NOT_RUN). Условия запуска: PostgreSQL и четыре команды NOTIFY TBL2 из второго клиента; дополнительный SQL-файл показывает вариант с rule.

**Форма вызова [`PQconsumeInput`](../db.lm2#L23915):**

```lm2
db\sql\postgresql_libpq\PQconsumeInput(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:2001](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2001)

Источник: [fe-exec.c:1995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L1995) · [libpq-fe.h:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L534) · [testlibpq2.c:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq2.c#L132)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconsumeInput](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_22661bdf1b8e0445"></a>
## `PQcopyResult`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `@const_PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `flags` | `int` | Битовая маска выбора копируемого содержимого результата либо деталей трассировки протокола согласно этой операции. † |

**Тип результата LMX:** `@PGresult`.

```c
extern PGresult * PQcopyResult ( const PGresult * src , int flags )
```

PQcopyResult

Возвращает глубокую копию предоставленного 'src' PGresult, которая не может быть NULL.
argument 'flags' определяет, какие части результата будут скопированы, а какие нет.  Созданному результату всегда присваивается статус PGRES_TUPLES_OK.  Сообщение об ошибке исходного результата не копируется, хотя cmdStatus копируется.

Чтобы установить пользовательские атрибуты, используйте PQsetResultAttrs.  Эта function требует, чтобы в результате не было атрибутов, поэтому для ее использования
с этой function нельзя использовать опции PG_COPYRES_ATTRS или PG_COPYRES_TUPLES.

Опции:
PG_COPYRES_ATTRS — скопировать атрибуты исходного результата.

PG_COPYRES_TUPLES — скопировать кортежи исходного результата.  Это подразумевает копирование атрибутов и понимание того, насколько атрибуты нужны кортежам.

PG_COPYRES_EVENTS — скопировать события исходного результата.

PG_COPYRES_NOTICEHOOKS — скопируйте перехватчики уведомлений исходного результата.

**Нативный результат:** `PGresult *`.

**Форма вызова [`PQcopyResult`](../db.lm2#L23656):**

```lm2
db\sql\postgresql_libpq\PQcopyResult(input_src input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-319)

Источник: [fe-exec.c:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L294) · [libpq-fe.h:637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L637)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcopyResult](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_800110ccae66107f"></a>
## `PQdb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@const_PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQdb ( const PGconn * conn )
```

function доступа для object PGconn

=========== function доступа для PGconn =========

**Нативный результат:** `char *`.

**Форма вызова [`PQdb`](../db.lm2#L24248):**

```lm2
db\sql\postgresql_libpq\PQdb(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-connect.c:7478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7478)

Источник: [fe-connect.c:7476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L7476) · [libpq-fe.h:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L398) · [libpq-fe.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L399)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQdb](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_fa7bfa6a51611c31"></a>
## `PQdefaultAuthDataHook`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `type` | `PGauthData` | Вид запроса данных аутентификации, определяющий интерпретацию data. † |
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `data` | `@` | Структура данных конкретного запроса аутентификации, интерпретируемая согласно type. † |

**Тип результата LMX:** `int`.

```c
extern int PQdefaultAuthDataHook ( PGauthData type , PGconn * conn , void * data )
```

**Нативный результат:** `int`.

**Форма вызова [`PQdefaultAuthDataHook`](../db.lm2#L22381):**

```lm2
db\sql\postgresql_libpq\PQdefaultAuthDataHook(input_type input_conn input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-auth.c:1603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=ru#line-1603)

Источник: [libpq-fe.h:817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L817)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_1848d80ca12651af"></a>
## `PQdefaultSSLKeyPassHook_OpenSSL`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@char` | Место записи пароля расшифрования закрытого ключа клиента TLS. † |
| `size` | `int` | Вместимость выходного буфера пароля в байтах. † |
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQdefaultSSLKeyPassHook_OpenSSL ( char * buf , int size , PGconn * conn )
```

Это обработчик по умолчанию, возвращающий пароль сертификата клиента из conn->sslpassword. Приложения могут установить его явно, если они хотят запретить openssl когда-либо запрашивать стандартный ввод.

**Нативный результат:** `int`.

**Форма вызова [`PQdefaultSSLKeyPassHook_OpenSSL`](../db.lm2#L23497):**

```lm2
db\sql\postgresql_libpq\PQdefaultSSLKeyPassHook_OpenSSL(input_buf input_size input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [fe-secure-openssl.c:1936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=ru#line-1936) · [fe-secure.c:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-497)

Источник: [fe-secure-openssl.c:1930](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-secure-openssl.c#L1930) · [libpq-fe.h:831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L831)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_32b4f45076d1bcd4"></a>
## `PQdescribePortal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `portal` | `const_char_ptr` | Имя серверного портала, обозначающего выполнение запроса или курсор. † |

**Тип результата LMX:** `@PGresult`.

```c
extern PGresult * PQdescribePortal ( PGconn * conn , const char * portal )
```

PQdescribePortal Получить информацию о ранее созданном портале.

Это очень похоже на PQdescribePrepared, за исключением того, что информация о parameter не возвращается.  Обратите внимание, что на данный момент libpq на самом деле не предоставляет клиенту порталы; но это можно использовать с порталом, созданным командой SQL
DECLARE CURSOR .

**Нативный результат:** `PGresult *`.

**Форма вызова [`PQdescribePortal`](../db.lm2#L22775):**

```lm2
db\sql\postgresql_libpq\PQdescribePortal(input_conn input_portal)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:2491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2491)

Источник: [fe-exec.c:2481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2481) · [libpq-fe.h:612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L612)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQdescribePortal](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_3017c31eab3c2758"></a>
## `PQdescribePrepared`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `stmt` | `const_char_ptr` | Имя подготовленного оператора на сервере; пустое имя выбирает безымянный оператор. † |

**Тип результата LMX:** `@PGresult`.

```c
extern PGresult * PQdescribePrepared ( PGconn * conn , const char * stmt )
```

Описать подготовленные заявления и порталы

PQdescribePrepared Получить информацию о ранее подготовленном операторе.

Если запрос даже не был отправлен, верните NULL; conn->errorMessage установлено на соответствующее сообщение.
Если запрос был отправлен, возвращается новый PGresult (который может указывать либо на успех, либо на неудачу).  В случае успеха PGresult содержит статус PGRES_COMMAND_OK, а его field parameter и заголовка столбца описывают входные и выходные данные оператора соответственно.
Пользователь несет ответственность за освобождение PGresult с помощью PQclear() после завершения работы с ним.

**Нативный результат:** `PGresult *`.

**Форма вызова [`PQdescribePrepared`](../db.lm2#L22841):**

```lm2
db\sql\postgresql_libpq\PQdescribePrepared(input_conn input_stmt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:2472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2472)

Источник: [fe-exec.c:2458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2458) · [libpq-fe.h:610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L610) · [libpq-fe.h:611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L611)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQdescribePrepared](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_edd8067cef09edd5"></a>
## `PQdisplayTuples`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `@const_PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `fp` | `@FILE` | Куда направлять вывод. |
| `fillAlign` | `int` | Дополнять поля пробелами. |
| `fieldSep` | `const_char_ptr` | Разделитель полей. |
| `printHeader` | `int` | Выводить ли headers. |
| `quiet` | `int` | Признак подавления заключительного сообщения о числе строк запроса старым средством печати таблиц. † |

```c
extern void PQdisplayTuples ( const PGresult * res , FILE * fp , int fillAlign , const char * fieldSep , int printHeader , int quiet )
```

очень старые процедуры печати

**Нативный результат:** `void`.

**Форма вызова [`PQdisplayTuples`](../db.lm2#L23713):**

```lm2
db\sql\postgresql_libpq\PQdisplayTuples(input_res input_fp input_fillAlign input_fieldSep input_printHeader input_quiet)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-print.c:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-print.c&lang=ru#line-605)

Источник: [libpq-fe.h:668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L668) · [libpq-fe.h:671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L671) · [fe-print.c:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-print.c#L608) · [fe-print.c:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-print.c#L607) · [fe-print.c:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-print.c#L606) · [fe-print.c:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-print.c#L609)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_05556c4ba271a7d9"></a>
## `PQdsplen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const_char_ptr` | Начало закодированного символа, длина в байтах или ширина отображения которого запрашивается. † |
| `encoding` | `int` | Идентификатор кодировки PostgreSQL для трактовки текста. † |

**Тип результата LMX:** `int`.

```c
extern int PQdsplen ( const char * s , int encoding )
```

Определить длину отображения многобайтовой кодировки char в *s

Возвращает отображаемую длину символа, начинающегося с s, используя указанную кодировку.

**Нативный результат:** `int`.

**Форма вызова [`PQdsplen`](../db.lm2#L22431):**

```lm2
db\sql\postgresql_libpq\PQdsplen(input_s input_encoding)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-misc.c:1420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=ru#line-1420)

Источник: [fe-misc.c:1415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-misc.c#L1415) · [libpq-fe.h:724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L724) · [libpq-fe.h:725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L725)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_5023225378f32410"></a>
## `PQencryptPassword`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `passwd` | `const_char_ptr` | Пароль для аутентификации или выработки ключа. † |
| `user` | `const_char_ptr` | Имя роли или пользователя PostgreSQL для аутентификации либо обработки пароля. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQencryptPassword ( const char * passwd , const char * user )
```

PQencryptPassword — экспортированная процедура шифрования пароля с помощью MD5.

Эта function эквивалентна вызову PQencryptPasswordConn с "md5" в качестве method шифрования, за исключением того, что для этого не требуется object соединения.  Эта function устарела, вместо нее используйте PQencryptPasswordConn.

**Нативный результат:** `char *`.

**Форма вызова [`PQencryptPassword`](../db.lm2#L22306):**

```lm2
db\sql\postgresql_libpq\PQencryptPassword(input_passwd input_user)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-auth.c:1365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=ru#line-1365)

Источник: [fe-auth.c:1356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-auth.c#L1356) · [libpq-fe.h:810](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L810)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQencryptPassword](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_1d7460c4d5ff70c6"></a>
## `PQencryptPasswordConn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `passwd` | `const_char_ptr` | Пароль для аутентификации или выработки ключа. † |
| `user` | `const_char_ptr` | Имя роли или пользователя PostgreSQL для аутентификации либо обработки пароля. † |
| `algorithm` | `const_char_ptr` | Запрошенный алгоритм шифрования пароля роли PostgreSQL. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQencryptPasswordConn ( PGconn * conn , const char * passwd , const char * user , const char * algorithm )
```

PQencryptPasswordConn — экспортированная процедура шифрования пароля.

Он предназначен для использования клиентскими приложениями, которые хотят отправлять такие команды, как ALTER USER joe PASSWORD 'pwd'.  . Пароль не обязательно отправлять в открытом виде, если он зашифрован на стороне клиента.  Это хорошо, потому что это гарантирует, что пароль в открытом виде не попадет в журналы, на экраны pg_stat и т. д. Мы экспортируем function, чтобы клиенты не зависели от деталей низкого уровня, например, является ли шифрование MD5 или чем-то еще.

argument — это object подключения, пароль в открытом виде, имя SQL пользователя, для которого он предназначен, и string, указывающая алгоритм, используемый для шифрования пароля.  Если алгоритм NULL, он запрашивает у сервера текущее значение 'password_encryption'.  Если вы хотите избежать этого, например. чтобы избежать блокировки, вы можете выполнить «show password_encryption» самостоятельно перед вызовом этой function и передать ее в качестве алгоритма.

return value представляет собой string malloc.  Клиент может предположить, что string не содержит специальных символов, требующих экранирования.
В случае ошибки сообщение об ошибке сохраняется в object соединения и возвращает NULL.

**Нативный результат:** `char *`.

**Форма вызова [`PQencryptPasswordConn`](../db.lm2#L22911):**

```lm2
db\sql\postgresql_libpq\PQencryptPasswordConn(input_conn input_passwd input_user input_algorithm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-auth.c:1408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=ru#line-1408)

Источник: [fe-auth.c:1383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-auth.c#L1383) · [libpq-fe.h:811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L811)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQencryptPasswordConn](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_a9b3bd3df47a365c"></a>
## `PQendcopy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQendcopy ( PGconn * conn )
```

PQendcopy После завершения части передачи данных при копировании приложение должно вызвать эту процедуру, чтобы завершить командный протокол.

Это устарело; проще использовать PQgetResult для получения статуса передачи.

**Результат:** 0 в случае успеха 1 в случае неудачи

**Форма вызова [`PQendcopy`](../db.lm2#L23923):**

```lm2
db\sql\postgresql_libpq\PQendcopy(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:2966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2966)

Источник: [fe-exec.c:2953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2953) · [libpq-fe.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L556)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQendcopy](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-DEPRECATED) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_ffdc75db7ebfe1a4"></a>
## `PQenterPipelineMode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQenterPipelineMode ( PGconn * conn )
```

Подпрограммы для управления режимом конвейера

PQenterPipelineMode Переводит неактивное соединение в режим конвейера.

В случае успеха возвращает 1. В случае сбоя устанавливается errorMessage и возвращается 0.

Команды, отправленные после этого, могут быть конвейеризированы в соединении; нет необходимости ждать завершения одного перед отправкой следующего.

Постановка в очередь нового запроса или синхронизация во время COPY не разрешены.

Набор команд завершается PQpipelineSync.  В режиме конвейера можно установить несколько точек синхронизации.  Из конвейерного режима можно выйти, вызвав PQexitPipelineMode() после обработки всех результатов.

На самом деле это ничего не отправляет по сети, а просто переводит libpq в состояние, в котором она может работать по конвейеру.

**Нативный результат:** `int`.

**Форма вызова [`PQenterPipelineMode`](../db.lm2#L23929):**

```lm2
db\sql\postgresql_libpq\PQenterPipelineMode(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:3073](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3073)

Источник: [fe-exec.c:3053](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3053) · [libpq-fe.h:536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L536) · [libpq-fe.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L537)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQenterPipelineMode](https://www.postgresql.org/docs/18/libpq-pipeline-mode.html#LIBPQ-PIPELINE-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_420d04f9146dce18"></a>
## `PQenv2encoding`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
extern int PQenv2encoding ( void )
```

Получить идентификатор кодировки из переменной среды PGCLIENTENCODING.

Получите идентификатор кодировки из переменной среды PGCLIENTENCODING.

**Нативный результат:** `int`.

**Форма вызова [`PQenv2encoding`](../db.lm2#L23757):**

```lm2
db\sql\postgresql_libpq\PQenv2encoding()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [fe-misc.c:1429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=ru#line-1429)

Источник: [fe-misc.c:1425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-misc.c#L1425) · [libpq-fe.h:727](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L727) · [libpq-fe.h:728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L728)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_54127c46fd5b2190"></a>
## `PQerrorMessage`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@const_PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQerrorMessage ( const PGconn * conn )
```

**Нативный результат:** `char *`.

**Фрагмент исходного примера:**

```c
conn = PQconnectdb(conninfo);

/* Check to see that the backend connection was successfully made */
if (PQstatus(conn) != CONNECTION_OK)
{
	fprintf(stderr, "%s", PQerrorMessage(conn));
	exit_nicely(conn);
}

/* Set always-secure search path, so malicious users can't take control. */
res = PQexec(conn,
			 "SELECT pg_catalog.set_config('search_path', '', false)");
if (PQresultStatus(res) != PGRES_TUPLES_OK)
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: PostgreSQL AND BSD-3-Clause (поддержка SHA1/SHA2/MD5/snprintf) AND ISC (inet_net_ntop/timingsafe_bcmp). Пример не запускался (NOT_RUN). Условия запуска: PostgreSQL и conninfo в argv либо переменных окружения PG*; по умолчанию dbname=postgres.

**Форма вызова [`PQerrorMessage`](../db.lm2#L24253):**

```lm2
db\sql\postgresql_libpq\PQerrorMessage(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-connect.c:7644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7644)

Источник: [libpq-fe.h:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L414) · [testlibpq.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq.c#L46)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQerrorMessage](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_4801a5bb6dee5f76"></a>
## `PQescapeBytea`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `from` | `const_uchar_ptr` | Исходный текст или двоичное содержимое bytea для экранирования в SQL-представление. † |
| `from_length` | `size_t` | Длина или размер данных, на которые ссылается `from`. † |
| `to_length` | `@size_t` | Принимает длину экранированного представления bytea, включая завершающий ноль. † |

**Тип результата LMX:** `@uchar`.

```c
extern unsigned char * PQescapeBytea ( const unsigned char * from , size_t from_length , size_t * to_length )
```

**Нативный результат:** `unsigned char *`.

**Форма вызова [`PQescapeBytea`](../db.lm2#L22487):**

```lm2
db\sql\postgresql_libpq\PQescapeBytea(input_from input_from_length input_to_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:4606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4606)

Источник: [libpq-fe.h:657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L657)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQescapeBytea](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_2dcf6f0593c42d6d"></a>
## `PQescapeByteaConn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `from` | `const_uchar_ptr` | Исходный текст или двоичное содержимое bytea для экранирования в SQL-представление. † |
| `from_length` | `size_t` | Длина или размер данных, на которые ссылается `from`. † |
| `to_length` | `@size_t` | Принимает длину экранированного представления bytea, включая завершающий ноль. † |

**Тип результата LMX:** `@uchar`.

```c
extern unsigned char * PQescapeByteaConn ( PGconn * conn , const unsigned char * from , size_t from_length , size_t * to_length )
```

**Нативный результат:** `unsigned char *`.

**Форма вызова [`PQescapeByteaConn`](../db.lm2#L23105):**

```lm2
db\sql\postgresql_libpq\PQescapeByteaConn(input_conn input_from input_from_length input_to_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:4590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4590)

Источник: [libpq-fe.h:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L649)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQescapeByteaConn](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_fb072368b8ed0801"></a>
## `PQescapeIdentifier`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `len` | `size_t` | Длина исходного текста или двоичного значения для экранирования в байтах. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQescapeIdentifier ( PGconn * conn , const char * str , size_t len )
```

**Нативный результат:** `char *`.

**Форма вызова [`PQescapeIdentifier`](../db.lm2#L23082):**

```lm2
db\sql\postgresql_libpq\PQescapeIdentifier(input_conn input_str input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:4419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4419)

Источник: [libpq-fe.h:648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L648)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQescapeIdentifier](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_755f7e79098d9688"></a>
## `PQescapeLiteral`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `len` | `size_t` | Длина исходного текста или двоичного значения для экранирования в байтах. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQescapeLiteral ( PGconn * conn , const char * str , size_t len )
```

**Нативный результат:** `char *`.

**Форма вызова [`PQescapeLiteral`](../db.lm2#L23089):**

```lm2
db\sql\postgresql_libpq\PQescapeLiteral(input_conn input_str input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:4413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4413)

Источник: [libpq-fe.h:647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L647)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQescapeLiteral](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_cb809d9831100d05"></a>
## `PQescapeString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `to` | `@char` | Целевой буфер для SQL-экранированного текста. † |
| `from` | `const_char_ptr` | Исходный текст или двоичное содержимое bytea для экранирования в SQL-представление. † |
| `length` | `size_t` | Длина исходного текста или двоичного значения для экранирования в байтах. † |

**Тип результата LMX:** `size_t`.

```c
extern size_t PQescapeString ( char * to , const char * from , size_t length )
```

Эти формы устарели!

**Нативный результат:** `size_t`.

**Форма вызова [`PQescapeString`](../db.lm2#L23481):**

```lm2
db\sql\postgresql_libpq\PQescapeString(input_to input_from input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:4230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4230)

Источник: [libpq-fe.h:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L655) · [libpq-fe.h:656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L656)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQescapeString](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_7a104d6b4d9c65ba"></a>
## `PQescapeStringConn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `to` | `@char` | Целевой буфер для SQL-экранированного текста. † |
| `from` | `const_char_ptr` | Исходный текст или двоичное содержимое bytea для экранирования в SQL-представление. † |
| `length` | `size_t` | Длина исходного текста или двоичного значения для экранирования в байтах. † |
| `error` | `@int` | Принимает признак некорректного ввода для кодировки соединения при экранировании. † |

**Тип результата LMX:** `size_t`.

```c
extern size_t PQescapeStringConn ( PGconn * conn , char * to , const char * from , size_t length , int * error )
```

Заключение string в кавычки перед включением в запросы.

**Нативный результат:** `size_t`.

**Форма вызова [`PQescapeStringConn`](../db.lm2#L23350):**

```lm2
db\sql\postgresql_libpq\PQescapeStringConn(input_conn input_to input_from input_length input_error)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:4208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4208)

Источник: [libpq-fe.h:643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L643) · [libpq-fe.h:644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L644)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQescapeStringConn](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_d8646e2ff435cf8c"></a>
## `PQexec`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `query` | `const_char_ptr` | Текст SQL-команды, передаваемый PostgreSQL для подготовки или выполнения. † |

**Тип результата LMX:** `@PGresult`.

```c
extern PGresult * PQexec ( PGconn * conn , const char * query )
```

Простой синхронный запрос

PQexec отправляет запрос на серверную часть и упаковывает результат в PGresult.

Если запрос даже не был отправлен, верните NULL; conn->errorMessage установлено на соответствующее сообщение.
Если запрос был отправлен, возвращается новый PGresult (который может указывать либо на успех, либо на неудачу).
Пользователь несет ответственность за освобождение PGresult с помощью PQclear() после завершения работы с ним.

**Нативный результат:** `PGresult *`.

**Фрагмент исходного примера:**

```c
	fprintf(stderr, "%s", PQerrorMessage(conn));
	exit_nicely(conn);
}

/* Set always-secure search path, so malicious users can't take control. */
res = PQexec(conn,
			 "SELECT pg_catalog.set_config('search_path', '', false)");
if (PQresultStatus(res) != PGRES_TUPLES_OK)
{
	fprintf(stderr, "SET failed: %s", PQerrorMessage(conn));
	PQclear(res);
	exit_nicely(conn);
}
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: PostgreSQL AND BSD-3-Clause (поддержка SHA1/SHA2/MD5/snprintf) AND ISC (inet_net_ntop/timingsafe_bcmp). Пример не запускался (NOT_RUN). Условия запуска: PostgreSQL и conninfo в argv либо переменных окружения PG*; по умолчанию dbname=postgres.

**Форма вызова [`PQexec`](../db.lm2#L22801):**

```lm2
db\sql\postgresql_libpq\PQexec(input_conn input_query)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:2279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2279)

Источник: [fe-exec.c:2267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2267) · [libpq-fe.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L485) · [libpq-fe.h:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L486) · [testlibpq.c:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq.c#L51)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQexec](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_7cca44c86807a073"></a>
## `PQexecParams`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `command` | `const_char_ptr` | Текст SQL-команды, передаваемый PostgreSQL для подготовки или выполнения. † |
| `nParams` | `int` | Число SQL-параметров, описанных сопровождающими массивами параметров. † |
| `paramTypes` | `@const_Oid` | Массив OID типов PostgreSQL для SQL-параметров; неуказанный тип определяется сервером. † |
| `paramValues` | `const_char_ptr_const_ptr` | Массив адресов значений параметров; элемент NULL означает SQL NULL, остальные значения имеют соответствующий текстовый или двоичный формат. † |
| `paramLengths` | `const_int_ptr` | Длины двоичных значений SQL-параметров в байтах; текстовые параметры используют строки с завершающим нулём. † |
| `paramFormats` | `const_int_ptr` | Коды формата каждого параметра: 0 — текстовый, 1 — двоичный. † |
| `resultFormat` | `int` | Запрошенный формат полей результата: 0 — текстовый, 1 — двоичный. † |

**Тип результата LMX:** `@PGresult`.

```c
extern PGresult * PQexecParams ( PGconn * conn , const char * command , int nParams , const Oid * paramTypes , const char * const * paramValues , const int * paramLengths , const int * paramFormats , int resultFormat )
```

PQexecParams Как и PQexec, но использует расширенный протокол запросов, чтобы мы могли передавать parameter.

**Нативный результат:** `PGresult *`.

**Фрагмент исходного примера:**

```c
 */

/* Here is our out-of-line parameter value */
paramValues[0] = "joe's place";

res = PQexecParams(conn,
				   "SELECT * FROM test1 WHERE t = $1",
				   1,		/* one param */
				   NULL,	/* let the backend deduce param type */
				   paramValues,
				   NULL,	/* don't need param lengths since text */
				   NULL,	/* default to all text params */
				   1);		/* ask for binary results */
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: PostgreSQL AND BSD-3-Clause (поддержка SHA1/SHA2/MD5/snprintf) AND ISC (inet_net_ntop/timingsafe_bcmp). Пример не запускался (NOT_RUN). Условия запуска: PostgreSQL; сначала выполните соседний testlibpq3.sql в отдельной тестовой БД.

**Форма вызова [`PQexecParams`](../db.lm2#L23068):**

```lm2
db\sql\postgresql_libpq\PQexecParams(input_conn input_command input_nParams input_paramTypes input_paramValues input_paramLengths input_paramFormats input_resultFormat)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:2293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2293)

Источник: [fe-exec.c:2288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2288) · [libpq-fe.h:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L487) · [testlibpq3.c:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq3.c#L169)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQexecParams](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_bb1789318fb9f97d"></a>
## `PQexecPrepared`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `stmtName` | `const_char_ptr` | Имя подготовленного оператора на сервере; пустое имя выбирает безымянный оператор. † |
| `nParams` | `int` | Число SQL-параметров, описанных сопровождающими массивами параметров. † |
| `paramValues` | `const_char_ptr_const_ptr` | Массив адресов значений параметров; элемент NULL означает SQL NULL, остальные значения имеют соответствующий текстовый или двоичный формат. † |
| `paramLengths` | `const_int_ptr` | Длины двоичных значений SQL-параметров в байтах; текстовые параметры используют строки с завершающим нулём. † |
| `paramFormats` | `const_int_ptr` | Коды формата каждого параметра: 0 — текстовый, 1 — двоичный. † |
| `resultFormat` | `int` | Запрошенный формат полей результата: 0 — текстовый, 1 — двоичный. † |

**Тип результата LMX:** `@PGresult`.

```c
extern PGresult * PQexecPrepared ( PGconn * conn , const char * stmtName , int nParams , const char * const * paramValues , const int * paramLengths , const int * paramFormats , int resultFormat )
```

PQexecPrepared Как и PQexec, но выполняет заранее подготовленный оператор, используя расширенный протокол запросов, чтобы мы могли передавать parameter.

**Нативный результат:** `PGresult *`.

**Форма вызова [`PQexecPrepared`](../db.lm2#L23019):**

```lm2
db\sql\postgresql_libpq\PQexecPrepared(input_conn input_stmtName input_nParams input_paramValues input_paramLengths input_paramFormats input_resultFormat)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:2340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2340)

Источник: [fe-exec.c:2334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2334) · [libpq-fe.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L498)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQexecPrepared](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_70379624e079ade6"></a>
## `PQexitPipelineMode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQexitPipelineMode ( PGconn * conn )
```

PQexitPipelineMode Завершить режим конвейера и вернуться в обычный командный режим.

Возвращает 1 в случае успеха (режим конвейера успешно завершен или не в режиме конвейера).

Возвращает 0, если он находится в конвейерном режиме и его еще нельзя завершить.  Будет установлено сообщение об ошибке.

**Нативный результат:** `int`.

**Форма вызова [`PQexitPipelineMode`](../db.lm2#L23935):**

```lm2
db\sql\postgresql_libpq\PQexitPipelineMode(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:3104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3104)

Источник: [fe-exec.c:3093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3093) · [libpq-fe.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L538)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQexitPipelineMode](https://www.postgresql.org/docs/18/libpq-pipeline-mode.html#LIBPQ-PIPELINE-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_a917453df7ad9830"></a>
## `PQfformat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `@const_PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `field_num` | `int` | Индекс столбца результата запроса, начиная с нуля. † |

**Тип результата LMX:** `int`.

```c
extern int PQfformat ( const PGresult * res , int field_num )
```

**Нативный результат:** `int`.

**Форма вызова [`PQfformat`](../db.lm2#L23591):**

```lm2
db\sql\postgresql_libpq\PQfformat(input_res input_field_num)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:3739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3739)

Источник: [libpq-fe.h:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L596)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQfformat](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_135fd64ce24116bc"></a>
## `PQfinish`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

```c
extern void PQfinish ( PGconn * conn )
```

закройте текущее соединение и освободите structure данных PGconn

PQfinish: правильно закройте соединение с серверной частью. Также освобождается structure данных PGconn, поэтому ее нельзя использовать повторно после этого.

**Нативный результат:** `void`.

**Фрагмент исходного примера:**

```c
#include "libpq-fe.h"

static void
exit_nicely(PGconn *conn)
{
	PQfinish(conn);
	exit(1);
}

int
main(int argc, char **argv)
{
	const char *conninfo;
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: PostgreSQL AND BSD-3-Clause (поддержка SHA1/SHA2/MD5/snprintf) AND ISC (inet_net_ntop/timingsafe_bcmp). Пример не запускался (NOT_RUN). Условия запуска: PostgreSQL и conninfo в argv либо переменных окружения PG*; по умолчанию dbname=postgres.

**Форма вызова [`PQfinish`](../db.lm2#L24073):**

```lm2
db\sql\postgresql_libpq\PQfinish(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-connect.c:5307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-5307)

Источник: [fe-connect.c:5302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L5302) · [libpq-fe.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L342) · [libpq-fe.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L343) · [testlibpq.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq.c#L16)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQfinish](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_52ce87fc84ba364c"></a>
## `PQfireResultCreateEvents`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `res` | `@PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |

**Тип результата LMX:** `int`.

```c
extern int PQfireResultCreateEvents ( PGconn * conn , PGresult * res )
```

Вызывает события RESULTCREATE для созданного приложением PGresult.

Вызов событий RESULTCREATE для созданного приложением PGresult.

argument conn может быть NULL, если процедуры обработки событий не будут его использовать.

**Нативный результат:** `int`.

**Форма вызова [`PQfireResultCreateEvents`](../db.lm2#L23331):**

```lm2
db\sql\postgresql_libpq\PQfireResultCreateEvents(input_conn input_res)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [libpq-events.c:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=ru#line-185)

Источник: [libpq-events.c:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.c#L179) · [libpq-events.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L87) · [libpq-events.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L88)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQfireResultCreateEvents](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_ce7407ccb78bc59e"></a>
## `PQflush`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQflush ( PGconn * conn )
```

Принудительно записать buffer записи (или хотя бы попробовать)

попробуйте принудительно удалить данные, это действительно полезно только для неблокирующих пользователей

**Нативный результат:** `int`.

**Форма вызова [`PQflush`](../db.lm2#L23941):**

```lm2
db\sql\postgresql_libpq\PQflush(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:4031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4031)

Источник: [fe-exec.c:4029](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L4029) · [libpq-fe.h:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L566) · [libpq-fe.h:567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L567)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQflush](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_10e0f223877bcad8"></a>
## `PQfmod`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `@const_PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `field_num` | `int` | Индекс столбца результата запроса, начиная с нуля. † |

**Тип результата LMX:** `int`.

```c
extern int PQfmod ( const PGresult * res , int field_num )
```

**Нативный результат:** `int`.

**Форма вызова [`PQfmod`](../db.lm2#L23597):**

```lm2
db\sql\postgresql_libpq\PQfmod(input_res input_field_num)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:3772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3772)

Источник: [libpq-fe.h:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L599)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQfmod](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_1ed84f44e7849762"></a>
## `PQfn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с backend. |
| `fnid` | `int` | OID вызываемой function. |
| `result_buf` | `@int` | Pointer на result buffer. |
| `result_len` | `@int` | Сюда записывается фактическая length результата. |
| `result_is_int` | `int` | Если result — integer, должно быть 1; иначе — 0. |
| `args` | `@const_PQArgBlock` | Pointer на array arguments function; каждый содержит length, признак integer и value/pointer. |
| `nargs` | `int` | Число arguments в array args. |

**Тип результата LMX:** `@PGresult`.

```c
extern PGresult * PQfn ( PGconn * conn , int fnid , int * result_buf , int * result_len , int result_is_int , const PQArgBlock * args , int nargs )
```

Интерфейс "Fast path" --- не рекомендуется для использования в приложениях.

---------------- PQfn — отправить вызов function на серверную часть POSTGRES.

в противном случае это должно быть 0 (каждый имеет длину, если integer, и значение/pointer)

RETURNS PGresult со статусом = PGRES_COMMAND_OK в случае успеха.
*result_len > 0, если есть return value, или 0, если нет.
PGresult со статусом = PGRES_FATAL_ERROR, если серверная часть возвращает ошибку.
NULL при сбое связи.  conn->errorMessage будет установлен.
----------------

**Нативный результат:** `PGresult *`.

**Форма вызова [`PQfn`](../db.lm2#L23291):**

```lm2
db\sql\postgresql_libpq\PQfn(input_conn input_fnid input_result_buf input_result_len input_result_is_int input_args input_nargs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:2997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2997)

Источник: [fe-exec.c:2975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2975) · [libpq-fe.h:569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L569) · [libpq-fe.h:573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L573) · [fe-exec.c:2984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2984) · [fe-exec.c:2978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2978) · [fe-exec.c:2979](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2979) · [fe-exec.c:2986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2986) · [fe-exec.c:2980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2980) · [fe-exec.c:2982](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2982) · [fe-exec.c:2981](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2981)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQfn](https://www.postgresql.org/docs/18/libpq-fastpath.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_19121871f8b2c522"></a>
## `PQfname`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `@const_PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `field_num` | `int` | Индекс столбца результата запроса, начиная с нуля. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQfname ( const PGresult * res , int field_num )
```

возвращает NULL, если field_num недействителен.

**Нативный результат:** `char *`.

**Фрагмент исходного примера:**

```c
}

/* first, print out the attribute names */
nFields = PQnfields(res);
for (i = 0; i < nFields; i++)
	printf("%-15s", PQfname(res, i));
printf("\n\n");

/* next, print out the rows */
for (i = 0; i < PQntuples(res); i++)
{
	for (j = 0; j < nFields; j++)
		printf("%-15s", PQgetvalue(res, i, j));
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: PostgreSQL AND BSD-3-Clause (поддержка SHA1/SHA2/MD5/snprintf) AND ISC (inet_net_ntop/timingsafe_bcmp). Пример не запускался (NOT_RUN). Условия запуска: PostgreSQL и conninfo в argv либо переменных окружения PG*; по умолчанию dbname=postgres.

**Форма вызова [`PQfname`](../db.lm2#L23621):**

```lm2
db\sql\postgresql_libpq\PQfname(input_res input_field_num)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:3598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3598)

Источник: [fe-exec.c:3594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3594) · [libpq-fe.h:592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L592) · [testlibpq.c:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq.c#L106)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQfname](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_4678cef32a8d0a90"></a>
## `PQfnumber`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `@const_PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `field_name` | `const_char_ptr` | Имя столбца результата, индекс которого запрашивается. † |

**Тип результата LMX:** `int`.

```c
extern int PQfnumber ( const PGresult * res , const char * field_name )
```

PQfnumber: найти номер столбца по имени столбца

Имя столбца анализируется так же, как если бы оно было в инструкции SQL, включая свертывание регистра и обработку кавычек double.  Но обратите внимание на возможную ошибку:
уменьшение регистра во внешнем интерфейсе может соответствовать другим правилам локали, чем уменьшение регистра во внутреннем интерфейсе...

Возвращает -1, если совпадений нет.  В нынешнем бэкэнде также возможно иметь несколько совпадений, и в этом случае будет найдено первое из них.

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
int			i_fnum,
			t_fnum,
			b_fnum;

/* Use PQfnumber to avoid assumptions about field order in result */
i_fnum = PQfnumber(res, "i");
t_fnum = PQfnumber(res, "t");
b_fnum = PQfnumber(res, "b");

for (i = 0; i < PQntuples(res); i++)
{
	char	   *iptr;
	char	   *tptr;
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: PostgreSQL AND BSD-3-Clause (поддержка SHA1/SHA2/MD5/snprintf) AND ISC (inet_net_ntop/timingsafe_bcmp). Пример не запускался (NOT_RUN). Условия запуска: PostgreSQL; сначала выполните соседний testlibpq3.sql в отдельной тестовой БД.

**Форма вызова [`PQfnumber`](../db.lm2#L23562):**

```lm2
db\sql\postgresql_libpq\PQfnumber(input_res input_field_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:3620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3620)

Источник: [fe-exec.c:3608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3608) · [libpq-fe.h:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L593) · [testlibpq3.c:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq3.c#L69)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQfnumber](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_36b664606c5510c8"></a>
## `PQfreeCancel`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cancel` | `@PGcancel` | Дескриптор отмены запроса PostgreSQL. † |

```c
extern void PQfreeCancel ( PGcancel * cancel )
```

освободить structure отмены

PQfreeCancel: освободить structure отмены

**Нативный результат:** `void`.

**Форма вызова [`PQfreeCancel`](../db.lm2#L23837):**

```lm2
db\sql\postgresql_libpq\PQfreeCancel(input_cancel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-cancel.c:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-502)

Источник: [fe-cancel.c:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L500) · [libpq-fe.h:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L389) · [libpq-fe.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L390)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQfreeCancel](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-DEPRECATED) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_0deeb3a8e58729c6"></a>
## `PQfreemem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ptr` | `@` | Память, ранее возвращённая libpq и теперь освобождаемая. † |

```c
extern void PQfreemem ( void * ptr )
```

Для освобождения других выделенных результатов, таких как структуры PGnotify.

PQfreemem — безопасно освобождает выделенную memory

Требуется в основном для Win32, кроме многопоточного DLL (/MD in VC6) Используется для освобождения memory из PQescapeBytea()/PQunescapeBytea().

**Нативный результат:** `void`.

**Фрагмент исходного примера:**

```c
	while ((notify = PQnotifies(conn)) != NULL)
	{
		fprintf(stderr,
				"ASYNC NOTIFY of '%s' received from backend PID %d\n",
				notify->relname, notify->be_pid);
		PQfreemem(notify);
		nnotifies++;
		PQconsumeInput(conn);
	}
}

fprintf(stderr, "Done.\n");

```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: PostgreSQL AND BSD-3-Clause (поддержка SHA1/SHA2/MD5/snprintf) AND ISC (inet_net_ntop/timingsafe_bcmp). Пример не запускался (NOT_RUN). Условия запуска: PostgreSQL и четыре команды NOTIFY TBL2 из второго клиента; дополнительный SQL-файл показывает вариант с rule.

**Форма вызова [`PQfreemem`](../db.lm2#L23827):**

```lm2
db\sql\postgresql_libpq\PQfreemem(input_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:4063](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4063)

Источник: [fe-exec.c:4056](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L4056) · [libpq-fe.h:625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L625) · [libpq-fe.h:626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L626) · [testlibpq2.c:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq2.c#L138)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQfreemem](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_60d272bf93404955"></a>
## `PQfsize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `@const_PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `field_num` | `int` | Индекс столбца результата запроса, начиная с нуля. † |

**Тип результата LMX:** `int`.

```c
extern int PQfsize ( const PGresult * res , int field_num )
```

**Нативный результат:** `int`.

**Форма вызова [`PQfsize`](../db.lm2#L23603):**

```lm2
db\sql\postgresql_libpq\PQfsize(input_res input_field_num)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:3761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3761)

Источник: [libpq-fe.h:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L598)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQfsize](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_ab2114117f8cbff1"></a>
## `PQftable`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `@const_PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `field_num` | `int` | Индекс столбца результата запроса, начиная с нуля. † |

**Тип результата LMX:** `Oid`.

```c
extern Oid PQftable ( const PGresult * res , int field_num )
```

**Нативный результат:** `Oid`.

**Форма вызова [`PQftable`](../db.lm2#L23574):**

```lm2
db\sql\postgresql_libpq\PQftable(input_res input_field_num)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:3717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3717)

Источник: [libpq-fe.h:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L594)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQftable](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_2c16cd2c65ad2d13"></a>
## `PQftablecol`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `@const_PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `field_num` | `int` | Индекс столбца результата запроса, начиная с нуля. † |

**Тип результата LMX:** `int`.

```c
extern int PQftablecol ( const PGresult * res , int field_num )
```

**Нативный результат:** `int`.

**Форма вызова [`PQftablecol`](../db.lm2#L23609):**

```lm2
db\sql\postgresql_libpq\PQftablecol(input_res input_field_num)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:3728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3728)

Источник: [libpq-fe.h:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L595)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQftablecol](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_14b0434ee9d70c48"></a>
## `PQftype`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `@const_PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `field_num` | `int` | Индекс столбца результата запроса, начиная с нуля. † |

**Тип результата LMX:** `Oid`.

```c
extern Oid PQftype ( const PGresult * res , int field_num )
```

**Нативный результат:** `Oid`.

**Форма вызова [`PQftype`](../db.lm2#L23580):**

```lm2
db\sql\postgresql_libpq\PQftype(input_res input_field_num)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:3750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3750)

Источник: [libpq-fe.h:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L597)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQftype](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_020b185303706717"></a>
## `PQfullProtocolVersion`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@const_PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQfullProtocolVersion ( const PGconn * conn )
```

**Нативный результат:** `int`.

**Форма вызова [`PQfullProtocolVersion`](../db.lm2#L24214):**

```lm2
db\sql\postgresql_libpq\PQfullProtocolVersion(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-connect.c:7624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7624)

Источник: [libpq-fe.h:412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L412)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQfullProtocolVersion](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_264f89bca91ebd31"></a>
## `PQgetAuthDataHook`

### Аргументы

Без аргументов.

**Тип результата LMX:** `PQauthDataHook_type`.

```c
extern PQauthDataHook_type PQgetAuthDataHook ( void )
```

**Нативный результат:** `PQauthDataHook_type`.

**Форма вызова [`PQgetAuthDataHook`](../db.lm2#L23739):**

```lm2
db\sql\postgresql_libpq\PQgetAuthDataHook()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [fe-auth.c:1591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=ru#line-1591)

Источник: [libpq-fe.h:816](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L816)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetAuthDataHook](https://www.postgresql.org/docs/18/libpq-oauth.html#LIBPQ-OAUTH-AUTHDATA-HOOKS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_a1ffc3e6b9f7ebc7"></a>
## `PQgetCancel`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `@PGcancel`.

```c
extern PGcancel * PQgetCancel ( PGconn * conn )
```

запросить structure отмены

PQgetCancel: получить structure PGcancel, соответствующую соединению.

Копия необходима, чтобы иметь возможность отменить выполняющийся запрос из другого thread. Если используется одна и та же structure, все member structure должны быть заблокированы по отдельности (если бы вся structure была заблокирована, было бы невозможно отменить синхронный запрос, поскольку structure должна была бы оставаться заблокированной на протяжении всего запроса).

**Нативный результат:** `PGcancel *`.

**Форма вызова [`PQgetCancel`](../db.lm2#L24023):**

```lm2
db\sql\postgresql_libpq\PQgetCancel(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-cancel.c:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-368)

Источник: [fe-cancel.c:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L358) · [libpq-fe.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L386) · [libpq-fe.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L387)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetCancel](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-DEPRECATED) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_3454c7dc13dfc011"></a>
## `PQgetCopyData`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `buffer` | `@@char` | Принимает очередной блок данных COPY от PostgreSQL. † |
| `async` | `int` | Признак немедленного возврата, если блок данных COPY пока недоступен. † |

**Тип результата LMX:** `int`.

```c
extern int PQgetCopyData ( PGconn * conn , char * * buffer , int async )
```

PQgetCopyData — чтение строки данных из серверной части во время COPY OUT  или COPY BOTH.

В случае успеха устанавливает *buffer так, чтобы он указывал на выделенную строку данных, и в качестве результата возвращает длину строки (всегда > 0).
Возвращает 0, если строка еще не доступна (возможно, только если асинхронное значение истинно), -1, если конец копии (см. PQgetResult), или -2, если ошибка (см. PQerrorMessage).

**Нативный результат:** `int`.

**Форма вызова [`PQgetCopyData`](../db.lm2#L23402):**

```lm2
db\sql\postgresql_libpq\PQgetCopyData(input_conn input_buffer input_async)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:2833](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2833)

Источник: [fe-exec.c:2822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2822) · [libpq-fe.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L549)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetCopyData](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-RECEIVE) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_7d4abc4afccf6035"></a>
## `PQgetCurrentTimeUSec`

### Аргументы

Без аргументов.

**Тип результата LMX:** `pg_usec_time_t`.

```c
extern pg_usec_time_t PQgetCurrentTimeUSec ( void )
```

Получите текущее время в форме, которую хочет PQsocketPoll.

PQgetCurrentTimeUSec: получить текущее время с точностью до микросекунды.

Это обеспечивает независимый от платформы способ создания эталонного значения для parameter timeout PQsocketPoll.

**Нативный результат:** `pg_usec_time_t`.

**Форма вызова [`PQgetCurrentTimeUSec`](../db.lm2#L23778):**

```lm2
db\sql\postgresql_libpq\PQgetCurrentTimeUSec()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [fe-misc.c:1379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=ru#line-1379)

Источник: [fe-misc.c:1372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-misc.c#L1372) · [libpq-fe.h:715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L715) · [libpq-fe.h:716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L716)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetCurrentTimeUSec](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_9b5cc8aa80d5d156"></a>
## `PQgetResult`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `@PGresult`.

```c
extern PGresult * PQgetResult ( PGconn * conn )
```

PQgetResult Получите следующий результат PGresult, полученный в результате запроса. Возвращает NULL, если не осталось работы по запросу или произошла ошибка (например, нехватка memory).

В режиме конвейера после возврата всех результатов запроса PQgetResult возвращает NULL, чтобы сообщить пользователю, что следующий запрос обрабатывается.  В конце конвейера возвращает результат с PQresultStatus(result) == PGRES_PIPELINE_SYNC.

**Нативный результат:** `PGresult *`.

**Форма вызова [`PQgetResult`](../db.lm2#L24054):**

```lm2
db\sql\postgresql_libpq\PQgetResult(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:2079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2079)

Источник: [fe-exec.c:2067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2067) · [libpq-fe.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L530)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetResult](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_1387c16ef3c109e8"></a>
## `PQgetSSLKeyPassHook_OpenSSL`

### Аргументы

Без аргументов.

**Тип результата LMX:** `PQsslKeyPassHook_OpenSSL_type`.

```c
extern PQsslKeyPassHook_OpenSSL_type PQgetSSLKeyPassHook_OpenSSL ( void )
```

Фиктивные версии function перехвата пароля ключа OpenSSL, созданные без OpenSSL.

**Нативный результат:** `PQsslKeyPassHook_OpenSSL_type`.

**Форма вызова [`PQgetSSLKeyPassHook_OpenSSL`](../db.lm2#L23748):**

```lm2
db\sql\postgresql_libpq\PQgetSSLKeyPassHook_OpenSSL()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C — варианты исходников:** [fe-secure-openssl.c:1954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=ru#line-1954) · [fe-secure.c:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-485)

Источник: [fe-secure.c:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-secure.c#L478) · [libpq-fe.h:829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L829)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetSSLKeyPassHook_OpenSSL](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_7e52e6cdc3070775"></a>
## `PQgetgssctx`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `@`.

```c
extern void * PQgetgssctx ( PGconn * conn )
```

Возвращает context GSSAPI, если GSSAPI используется.

**Нативный результат:** `void *`.

**Форма вызова [`PQgetgssctx`](../db.lm2#L24006):**

```lm2
db\sql\postgresql_libpq\PQgetgssctx(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [fe-secure-gssapi.c:766](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-gssapi.c&lang=ru#line-766) · [fe-secure.c:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-507)

Источник: [libpq-fe.h:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L443) · [libpq-fe.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L444)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_90da7a1ea658bc17"></a>
## `PQgetisnull`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `@const_PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `tup_num` | `int` | Индекс строки результата запроса, начиная с нуля. † |
| `field_num` | `int` | Индекс столбца результата запроса, начиная с нуля. † |

**Тип результата LMX:** `int`.

```c
extern int PQgetisnull ( const PGresult * res , int tup_num , int field_num )
```

PQgetisnull: возвращает нулевой статус значения field.

**Нативный результат:** `int`.

**Форма вызова [`PQgetisnull`](../db.lm2#L23671):**

```lm2
db\sql\postgresql_libpq\PQgetisnull(input_res input_tup_num input_field_num)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:3932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3932)

Источник: [fe-exec.c:3928](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3928) · [libpq-fe.h:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L606)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetisnull](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_7901027b43865f89"></a>
## `PQgetlength`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `@const_PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `tup_num` | `int` | Индекс строки результата запроса, начиная с нуля. † |
| `field_num` | `int` | Индекс столбца результата запроса, начиная с нуля. † |

**Тип результата LMX:** `int`.

```c
extern int PQgetlength ( const PGresult * res , int tup_num , int field_num )
```

PQgetlength: возвращает фактическую длину значения field в byte.

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
 * as a C string.
 *
 * The binary representation of BYTEA is a bunch of bytes, which could
 * include embedded nulls so we have to pay attention to field length.
 */
blen = PQgetlength(res, i, b_fnum);

printf("tuple %d: got\n", i);
printf(" i = (%d bytes) %d\n",
	   PQgetlength(res, i, i_fnum), ival);
printf(" t = (%d bytes) '%s'\n",
	   PQgetlength(res, i, t_fnum), tptr);
printf(" b = (%d bytes) ", blen);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: PostgreSQL AND BSD-3-Clause (поддержка SHA1/SHA2/MD5/snprintf) AND ISC (inet_net_ntop/timingsafe_bcmp). Пример не запускался (NOT_RUN). Условия запуска: PostgreSQL; сначала выполните соседний testlibpq3.sql в отдельной тестовой БД.

**Форма вызова [`PQgetlength`](../db.lm2#L23679):**

```lm2
db\sql\postgresql_libpq\PQgetlength(input_res input_tup_num input_field_num)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:3918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3918)

Источник: [fe-exec.c:3914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3914) · [libpq-fe.h:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L605) · [testlibpq3.c:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq3.c#L100)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetlength](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_1b0657429fc20bba"></a>
## `PQgetline`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `buffer` | `@char` | Целевой буфер для текста, полученного из потока COPY. † |
| `length` | `int` | Вместимость целевого буфера приёма COPY в байтах. † |

**Тип результата LMX:** `int`.

```c
extern int PQgetline ( PGconn * conn , char * buffer , int length )
```

Устаревшие процедуры для копирования и вывода

PQgetline — получает строку, завершающуюся новой строкой, из серверной части.

В основном здесь, чтобы приложения могли использовать "COPY <rel> to stdout" и читать выходную строку.  Возвращает строку с нулевым завершением в `buffer`.

XXX . Эта процедура теперь устарела, поскольку не может обрабатывать двоичные данные.
Если вызывается во время COPY BINARY , мы возвращаем EOF.

PQgetline считывает символы до `length`-1  (например, fgets(3)), но удаляет завершающий \n (например,gets(3)).

Внимание: вызывающая сторона несет ответственность за обнаружение сигнала конца копирования (строка, содержащая только "\.") при использовании этой процедуры.

**Результат:** EOF, если ошибка (например, заданы недопустимые argument) 0, если достигнут EOL (т. е. был прочитан \n) (это необходимо для обратной совместимости — эта процедура всегда возвращает EOF или 0, предполагая, что строка заканчивается внутри `length` byte.) 1 в других случаях (т. е. buffer был заполнен до достижения \n)

**Форма вызова [`PQgetline`](../db.lm2#L23387):**

```lm2
db\sql\postgresql_libpq\PQgetline(input_conn input_buffer input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:2871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2871)

Источник: [fe-exec.c:2847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2847) · [libpq-fe.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L551) · [libpq-fe.h:552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L552)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetline](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-DEPRECATED) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_d9e4b02283e316a6"></a>
## `PQgetlineAsync`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `buffer` | `@char` | Целевой буфер для текста, полученного из потока COPY. † |
| `bufsize` | `int` | Вместимость целевого буфера приёма COPY в байтах. † |

**Тип результата LMX:** `int`.

```c
extern int PQgetlineAsync ( PGconn * conn , char * buffer , int bufsize )
```

PQgetlineAsync — получает строку данных COPY без блокировки.

Эта процедура предназначена для приложений, которые хотят выполнять "COPY <rel> to stdout" асинхронно, то есть без блокировки.  Выдав команду COPY и получив ответ PGRES_COPY_OUT, приложение должно вызывать PQconsumeInput и эту процедуру до тех пор, пока не будет обнаружен сигнал конца данных.  В отличие от PQgetline, эта процедура берет на себя ответственность за обнаружение конца данных.

При каждом вызове PQgetlineAsync будет возвращать данные, если во input buffer libpq доступна полная строка данных.  В противном случае данные не возвращаются до тех пор, пока не будет получена остальная часть строки.

Если возвращается -1, сигнал конца данных распознан (и удален из input buffer libpq).  Вызывающая сторона *должна* затем вызвать PQendcopy и затем вернуться к нормальной обработке.

**Результат:** -1, если маркер конца данных копирования распознан. 0, если данные недоступны.
>0 количество возвращенных byte.

Возвращенные данные не выходят за пределы границы строки данных.  Если возможно, будет возвращена целая строка за один раз.  Но если buffer, предлагаемый вызывающей стороной, слишком мал для хранения строки, отправленной серверной частью, будет возвращена частичная строка данных.  В текстовом режиме это можно определить, проверив, является ли последний возвращенный byte '\n' или нет.

Возвращенные данные *не* завершаются нулем.

**Форма вызова [`PQgetlineAsync`](../db.lm2#L23370):**

```lm2
db\sql\postgresql_libpq\PQgetlineAsync(input_conn input_buffer input_bufsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:2918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2918)

Источник: [fe-exec.c:2886](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2886) · [libpq-fe.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L554)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetlineAsync](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-DEPRECATED) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_65f9a6d1b0e37570"></a>
## `PQgetssl`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `@`.

```c
extern void * PQgetssl ( PGconn * conn )
```

Получите structure OpenSSL, связанную с соединением. Возвращает NULL для незашифрованных соединений или если используется какая-либо другая библиотека TLS.

**Нативный результат:** `void *`.

**Форма вызова [`PQgetssl`](../db.lm2#L24013):**

```lm2
db\sql\postgresql_libpq\PQgetssl(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [fe-secure-openssl.c:1658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=ru#line-1658) · [fe-secure.c:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-452)

Источник: [libpq-fe.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L430) · [libpq-fe.h:432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L432)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetssl](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_71f5881f91148b30"></a>
## `PQgetvalue`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `@const_PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `tup_num` | `int` | Индекс строки результата запроса, начиная с нуля. † |
| `field_num` | `int` | Индекс столбца результата запроса, начиная с нуля. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQgetvalue ( const PGresult * res , int tup_num , int field_num )
```

PQgetvalue: возвращает значение field 'field_num' строки 'tup_num'.

**Нативный результат:** `char *`.

**Фрагмент исходного примера:**

```c

/* next, print out the rows */
for (i = 0; i < PQntuples(res); i++)
{
	for (j = 0; j < nFields; j++)
		printf("%-15s", PQgetvalue(res, i, j));
	printf("\n");
}

PQclear(res);

/* close the portal ... we don't bother to check for errors ... */
res = PQexec(conn, "CLOSE myportal");
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: PostgreSQL AND BSD-3-Clause (поддержка SHA1/SHA2/MD5/snprintf) AND ISC (inet_net_ntop/timingsafe_bcmp). Пример не запускался (NOT_RUN). Условия запуска: PostgreSQL и conninfo в argv либо переменных окружения PG*; по умолчанию dbname=postgres.

**Форма вызова [`PQgetvalue`](../db.lm2#L23693):**

```lm2
db\sql\postgresql_libpq\PQgetvalue(input_res input_tup_num input_field_num)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:3907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3907)

Источник: [fe-exec.c:3902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3902) · [libpq-fe.h:604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L604) · [testlibpq.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq.c#L113)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetvalue](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_22504fbe18361486"></a>
## `PQgssEncInUse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQgssEncInUse ( PGconn * conn )
```

Возвращайте true, если используется шифрование GSSAPI.

Возвращайте true, если используется шифрование GSSAPI.

**Нативный результат:** `int`.

**Форма вызова [`PQgssEncInUse`](../db.lm2#L23947):**

```lm2
db\sql\postgresql_libpq\PQgssEncInUse(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [fe-secure-gssapi.c:778](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-gssapi.c&lang=ru#line-778) · [fe-secure.c:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-513)

Источник: [fe-secure-gssapi.c:774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-secure-gssapi.c#L774) · [libpq-fe.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L440) · [libpq-fe.h:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L441)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_fa1a70c2384010a5"></a>
## `PQhost`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@const_PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQhost ( const PGconn * conn )
```

**Нативный результат:** `char *`.

**Форма вызова [`PQhost`](../db.lm2#L24258):**

```lm2
db\sql\postgresql_libpq\PQhost(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-connect.c:7511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7511)

Источник: [libpq-fe.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L402)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQhost](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_f345c1bfb592b769"></a>
## `PQhostaddr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@const_PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQhostaddr ( const PGconn * conn )
```

**Нативный результат:** `char *`.

**Форма вызова [`PQhostaddr`](../db.lm2#L24263):**

```lm2
db\sql\postgresql_libpq\PQhostaddr(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-connect.c:7534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7534)

Источник: [libpq-fe.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L403)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQhostaddr](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_9a93daf5c6108986"></a>
## `PQinitOpenSSL`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `do_ssl` | `int` | Признак инициализации подсистемы SSL OpenSSL библиотекой libpq. † |
| `do_crypto` | `int` | Признак инициализации криптографической подсистемы OpenSSL библиотекой libpq. † |

```c
extern void PQinitOpenSSL ( int do_ssl , int do_crypto )
```

Более подробный способ сообщить libpq, нужно ли ему инициализировать OpenSSL.

Экспортированная function, позволяющая приложению сообщать нам, что OpenSSL уже инициализирован.  Поскольку OpenSSL 1.1.0 it больше не требуется для явной инициализации libssl и libcrypto, это не является операцией.  Эта function остается для обратной совместимости с API.

**Нативный результат:** `void`.

**Форма вызова [`PQinitOpenSSL`](../db.lm2#L22349):**

```lm2
db\sql\postgresql_libpq\PQinitOpenSSL(input_do_ssl input_do_crypto)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-secure.c:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-129)

Источник: [fe-secure.c:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-secure.c#L122) · [libpq-fe.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L437) · [libpq-fe.h:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L438)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQinitOpenSSL](https://www.postgresql.org/docs/18/libpq-ssl.html#LIBPQ-SSL-INITIALIZE) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_6c1fe25e5e449290"></a>
## `PQinitSSL`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `do_init` | `int` | Признак выполнения libpq инициализации библиотеки SSL от имени приложения. † |

```c
extern void PQinitSSL ( int do_init )
```

Сообщите libpq, нужно ли инициализировать OpenSSL.

Экспортированная function, позволяющая приложению сообщать нам, что OpenSSL уже инициализирован.  Поскольку OpenSSL 1.1.0 it больше не требуется для явной инициализации libssl и libcrypto, это не является операцией.  Эта function остается для обратной совместимости с API.

**Нативный результат:** `void`.

**Форма вызова [`PQinitSSL`](../db.lm2#L22338):**

```lm2
db\sql\postgresql_libpq\PQinitSSL(input_do_init)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-secure.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-117)

Источник: [fe-secure.c:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-secure.c#L110) · [libpq-fe.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L434) · [libpq-fe.h:435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L435)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQinitSSL](https://www.postgresql.org/docs/18/libpq-ssl.html#LIBPQ-SSL-INITIALIZE) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_93f307338fee5218"></a>
## `PQinstanceData`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@const_PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `proc` | `PGEventProc` | Зарегистрированный обработчик событий libpq, идентифицирующий прикладное состояние событий. † |

**Тип результата LMX:** `@`.

```c
extern void * PQinstanceData ( const PGconn * conn , PGEventProc proc )
```

Получает данные instance PGconn для предоставленной процедуры.

Получите "instance data", если таковой имеется, для этого события.

**Нативный результат:** `void *`.

**Форма вызова [`PQinstanceData`](../db.lm2#L23510):**

```lm2
db\sql\postgresql_libpq\PQinstanceData(input_conn input_proc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [libpq-events.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=ru#line-121)

Источник: [libpq-events.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.c#L117) · [libpq-events.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L78) · [libpq-events.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L79)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQinstanceData](https://www.postgresql.org/docs/18/libpq-events.html#LIBPQ-EVENTS-FUNCS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_eb9f0e6c4b851751"></a>
## `PQisBusy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQisBusy ( PGconn * conn )
```

Подпрограммы для управления асинхронным запросом

PQisBusy Возвращает true, если PQgetResult блокирует ожидание ввода.

**Нативный результат:** `int`.

**Форма вызова [`PQisBusy`](../db.lm2#L23953):**

```lm2
db\sql\postgresql_libpq\PQisBusy(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:2048](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2048)

Источник: [fe-exec.c:2042](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2042) · [libpq-fe.h:532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L532) · [libpq-fe.h:533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L533)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQisBusy](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_a8465bd2557f87b1"></a>
## `PQisnonblocking`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@const_PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQisnonblocking ( const PGconn * conn )
```

вернуть статус блокировки соединения с базой данных true == неблокируется, false == блокируется

**Нативный результат:** `int`.

**Форма вызова [`PQisnonblocking`](../db.lm2#L24220):**

```lm2
db\sql\postgresql_libpq\PQisnonblocking(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:4014](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4014)

Источник: [fe-exec.c:4009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L4009) · [libpq-fe.h:560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L560)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQisnonblocking](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_552ba7505e6ffeff"></a>
## `PQisthreadsafe`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
extern int PQisthreadsafe ( void )
```

libpq является thread-safe?

**Нативный результат:** `int`.

**Форма вызова [`PQisthreadsafe`](../db.lm2#L23763):**

```lm2
db\sql\postgresql_libpq\PQisthreadsafe()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [fe-exec.c:4023](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4023)

Источник: [fe-exec.c:4021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L4021) · [libpq-fe.h:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L561)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQisthreadsafe](https://www.postgresql.org/docs/18/libpq-threading.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_51a6709113661bd7"></a>
## `PQlibVersion`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
extern int PQlibVersion ( void )
```

Получите используемую версию библиотеки libpq.

PQlibVersion: вернуть номер версии libpq.

**Нативный результат:** `int`.

**Форма вызова [`PQlibVersion`](../db.lm2#L23769):**

```lm2
db\sql\postgresql_libpq\PQlibVersion()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [fe-misc.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=ru#line-65)

Источник: [fe-misc.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-misc.c#L61) · [libpq-fe.h:708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L708) · [libpq-fe.h:709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L709)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQlibVersion](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_5efa0868403e3496"></a>
## `PQmakeEmptyPGresult`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `status` | `ExecStatusType` | Код состояния выполнения запроса из ExecStatusType. † |

**Тип результата LMX:** `@PGresult`.

```c
extern PGresult * PQmakeEmptyPGresult ( PGconn * conn , ExecStatusType status )
```

Создание и управление PGresults

PQmakeEmptyPGresult возвращает вновь выделенный инициализированный PGresult с заданным статусом.
Если conn не NULL и статус указывает на ошибку, копируется errorMessage conn.  Кроме того, все PGEvents копируются из conn.

Примечание: логика копирования errorMessage conn теперь является рудиментарной; ни один внутренний вызывающий абонент не использует его.  Однако такое поведение задокументировано для внешних вызывающих абонентов, поэтому лучше оставить его.

**Нативный результат:** `PGresult *`.

**Форма вызова [`PQmakeEmptyPGresult`](../db.lm2#L22546):**

```lm2
db\sql\postgresql_libpq\PQmakeEmptyPGresult(input_conn input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-160)

Источник: [fe-exec.c:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L149) · [libpq-fe.h:635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L635) · [libpq-fe.h:636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L636)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQmakeEmptyPGresult](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_167abcbd36f69441"></a>
## `PQmblen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const_char_ptr` | Начало закодированного символа, длина в байтах или ширина отображения которого запрашивается. † |
| `encoding` | `int` | Идентификатор кодировки PostgreSQL для трактовки текста. † |

**Тип результата LMX:** `int`.

```c
extern int PQmblen ( const char * s , int encoding )
```

Определить длину многобайтового кода char в *s

Как pg_encoding_mblen().  Используйте это в вызывающих программах, которым нужна позиция динамически связанной библиотеки libpq в отношении кодировок, даже если это означает различное поведение при разных запусках исполняемого файла.

**Нативный результат:** `int`.

**Форма вызова [`PQmblen`](../db.lm2#L22438):**

```lm2
db\sql\postgresql_libpq\PQmblen(input_s input_encoding)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-misc.c:1399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=ru#line-1399)

Источник: [fe-misc.c:1393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-misc.c#L1393) · [libpq-fe.h:718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L718) · [libpq-fe.h:719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L719)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_4f8444466ea33269"></a>
## `PQmblenBounded`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const_char_ptr` | Начало закодированного символа, длина в байтах или ширина отображения которого запрашивается. † |
| `encoding` | `int` | Идентификатор кодировки PostgreSQL для трактовки текста. † |

**Тип результата LMX:** `int`.

```c
extern int PQmblenBounded ( const char * s , int encoding )
```

То же, но не более расстояния до конца string s.

Как pg_encoding_mblen_bounded().  Используйте это в вызывающих программах, которым нужна позиция динамически связанной библиотеки libpq в отношении кодировок, даже если это означает различное поведение при разных запусках исполняемого файла.

**Нативный результат:** `int`.

**Форма вызова [`PQmblenBounded`](../db.lm2#L22445):**

```lm2
db\sql\postgresql_libpq\PQmblenBounded(input_s input_encoding)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-misc.c:1410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=ru#line-1410)

Источник: [fe-misc.c:1404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-misc.c#L1404) · [libpq-fe.h:721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L721) · [libpq-fe.h:722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L722)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_8d25bcfd3a33d199"></a>
## `PQnfields`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `@const_PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |

**Тип результата LMX:** `int`.

```c
extern int PQnfields ( const PGresult * res )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
	PQclear(res);
	exit_nicely(conn);
}

/* first, print out the attribute names */
nFields = PQnfields(res);
for (i = 0; i < nFields; i++)
	printf("%-15s", PQfname(res, i));
printf("\n\n");

/* next, print out the rows */
for (i = 0; i < PQntuples(res); i++)
{
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: PostgreSQL AND BSD-3-Clause (поддержка SHA1/SHA2/MD5/snprintf) AND ISC (inet_net_ntop/timingsafe_bcmp). Пример не запускался (NOT_RUN). Условия запуска: PostgreSQL и conninfo в argv либо переменных окружения PG*; по умолчанию dbname=postgres.

**Форма вызова [`PQnfields`](../db.lm2#L24324):**

```lm2
db\sql\postgresql_libpq\PQnfields(input_res)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:3520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3520)

Источник: [libpq-fe.h:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L590) · [testlibpq.c:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq.c#L104)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQnfields](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_1c54b57dc0028e9e"></a>
## `PQnotifies`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `@PGnotify`.

```c
extern PGnotify * PQnotifies ( PGconn * conn )
```

LISTEN/NOTIFY поддержка

PQnotifies возвращает structure PGnotify* последнего асинхронного уведомления, которое еще не было обработано.

возвращает NULL, если в данный момент нет необработанного асинхронного уведомления от серверной части

Возвращённую structure должен освободить вызывающий код.

Обратите внимание, что эта function не считывает новые данные из socket; поэтому обычно вызывающая сторона должна сначала вызвать PQconsumeInput().

**Нативный результат:** `PGnotify *`.

**Фрагмент исходного примера:**

```c
	exit_nicely(conn);
}

/* Now check for input */
PQconsumeInput(conn);
while ((notify = PQnotifies(conn)) != NULL)
{
	fprintf(stderr,
			"ASYNC NOTIFY of '%s' received from backend PID %d\n",
			notify->relname, notify->be_pid);
	PQfreemem(notify);
	nnotifies++;
	PQconsumeInput(conn);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: PostgreSQL AND BSD-3-Clause (поддержка SHA1/SHA2/MD5/snprintf) AND ISC (inet_net_ntop/timingsafe_bcmp). Пример не запускался (NOT_RUN). Условия запуска: PostgreSQL и четыре команды NOTIFY TBL2 из второго клиента; дополнительный SQL-файл показывает вариант с rule.

**Форма вызова [`PQnotifies`](../db.lm2#L24043):**

```lm2
db\sql\postgresql_libpq\PQnotifies(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:2684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2684)

Источник: [fe-exec.c:2670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2670) · [libpq-fe.h:543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L543) · [libpq-fe.h:544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L544) · [testlibpq2.c:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq2.c#L133)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQnotifies](https://www.postgresql.org/docs/18/libpq-notify.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_a14ba45879f8d0ca"></a>
## `PQnparams`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `@const_PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |

**Тип результата LMX:** `int`.

```c
extern int PQnparams ( const PGresult * res )
```

PQnparams: возвращает количество входных parameter подготовленного оператора.

**Нативный результат:** `int`.

**Форма вызова [`PQnparams`](../db.lm2#L24330):**

```lm2
db\sql\postgresql_libpq\PQnparams(input_res)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:3946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3946)

Источник: [fe-exec.c:3942](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3942) · [libpq-fe.h:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L607)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQnparams](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_71abeabd8e94a5cd"></a>
## `PQntuples`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `@const_PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |

**Тип результата LMX:** `int`.

```c
extern int PQntuples ( const PGresult * res )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
for (i = 0; i < nFields; i++)
	printf("%-15s", PQfname(res, i));
printf("\n\n");

/* next, print out the rows */
for (i = 0; i < PQntuples(res); i++)
{
	for (j = 0; j < nFields; j++)
		printf("%-15s", PQgetvalue(res, i, j));
	printf("\n");
}

PQclear(res);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: PostgreSQL AND BSD-3-Clause (поддержка SHA1/SHA2/MD5/snprintf) AND ISC (inet_net_ntop/timingsafe_bcmp). Пример не запускался (NOT_RUN). Условия запуска: PostgreSQL и conninfo в argv либо переменных окружения PG*; по умолчанию dbname=postgres.

**Форма вызова [`PQntuples`](../db.lm2#L24335):**

```lm2
db\sql\postgresql_libpq\PQntuples(input_res)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:3512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3512)

Источник: [libpq-fe.h:589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L589) · [testlibpq.c:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq.c#L110)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQntuples](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_b9e0d4879b63ac42"></a>
## `PQoidStatus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `@const_PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQoidStatus ( const PGresult * res )
```

старый и уродливый

PQoidStatus — если последней командой был INSERT, вернуть string oid, если нет, вернуть "".

**Нативный результат:** `char *`.

**Форма вызова [`PQoidStatus`](../db.lm2#L24345):**

```lm2
db\sql\postgresql_libpq\PQoidStatus(input_res)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:3796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3796)

Источник: [fe-exec.c:3790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3790) · [libpq-fe.h:601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L601)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQoidStatus](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-NONSELECT) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_1b8dba7f43977f57"></a>
## `PQoidValue`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `@const_PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |

**Тип результата LMX:** `Oid`.

```c
extern Oid PQoidValue ( const PGresult * res )
```

новый и улучшенный

PQoidValue — возможно, предпочтительная форма приведенного выше, которая просто возвращает type Oid.

**Нативный результат:** `Oid`.

**Форма вызова [`PQoidValue`](../db.lm2#L24310):**

```lm2
db\sql\postgresql_libpq\PQoidValue(input_res)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:3824](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3824)

Источник: [fe-exec.c:3818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3818) · [libpq-fe.h:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L602)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQoidValue](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-NONSELECT) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_659cd3481e2a06ac"></a>
## `PQoptions`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@const_PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQoptions ( const PGconn * conn )
```

**Нативный результат:** `char *`.

**Форма вызова [`PQoptions`](../db.lm2#L24268):**

```lm2
db\sql\postgresql_libpq\PQoptions(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-connect.c:7573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7573)

Источник: [libpq-fe.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L406)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQoptions](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_6a20c39eea6ac8ad"></a>
## `PQparameterStatus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@const_PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `paramName` | `const_char_ptr` | Имя серверного параметра времени выполнения, сообщённое значение которого запрашивается. † |

**Тип результата LMX:** `const_char_ptr`.

```c
extern const char * PQparameterStatus ( const PGconn * conn , const char * paramName )
```

**Нативный результат:** `const char *`.

**Форма вызова [`PQparameterStatus`](../db.lm2#L23522):**

```lm2
db\sql\postgresql_libpq\PQparameterStatus(input_conn input_paramName)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-connect.c:7599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7599)

Источник: [libpq-fe.h:409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L409)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQparameterStatus](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_8b8b260757aca338"></a>
## `PQparamtype`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `@const_PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `param_num` | `int` | Индекс параметра в описании подготовленного SQL-оператора, начиная с нуля. † |

**Тип результата LMX:** `Oid`.

```c
extern Oid PQparamtype ( const PGresult * res , int param_num )
```

PQparamtype: возвращает type Oid указанного parameter оператора.

**Нативный результат:** `Oid`.

**Форма вызова [`PQparamtype`](../db.lm2#L23644):**

```lm2
db\sql\postgresql_libpq\PQparamtype(input_res input_param_num)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:3957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3957)

Источник: [fe-exec.c:3953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3953) · [libpq-fe.h:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L608)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQparamtype](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_fe7ea39cdccb8474"></a>
## `PQpass`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@const_PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQpass ( const PGconn * conn )
```

**Нативный результат:** `char *`.

**Форма вызова [`PQpass`](../db.lm2#L24273):**

```lm2
db\sql\postgresql_libpq\PQpass(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-connect.c:7494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7494)

Источник: [libpq-fe.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L401)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQpass](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_6e2d3baf67cf8618"></a>
## `PQping`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conninfo` | `const_char_ptr` | Спецификация соединения с параметрами подключения PostgreSQL или URI соединения. † |

**Тип результата LMX:** `PGPing`.

```c
extern PGPing PQping ( const char * conninfo )
```

PQping

проверить статус сервера, принимая parameter, идентичные PQconnectdb

**Нативный результат:** `PGPing`.

**Форма вызова [`PQping`](../db.lm2#L22268):**

```lm2
db\sql\postgresql_libpq\PQping(input_conninfo)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-connect.c:836](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-836)

Источник: [fe-connect.c:830](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L830) · [libpq-fe.h:562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L562)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQping](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_f7efc3a945203fa4"></a>
## `PQpingParams`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `keywords` | `const_char_ptr_const_ptr` | Массив имён параметров подключения PostgreSQL с завершающим NULL. † |
| `values` | `const_char_ptr_const_ptr` | Значения параметров подключения, соответствующие массиву keywords. † |
| `expand_dbname` | `int` | Признак разрешения развёртывания первого значения dbname как строки или URI подключения. † |

**Тип результата LMX:** `PGPing`.

```c
extern PGPing PQpingParams ( const char * const * keywords , const char * const * values , int expand_dbname )
```

PQpingParams

проверить статус сервера, принимая parameter, идентичные PQconnectdbParams

**Нативный результат:** `PGPing`.

**Форма вызова [`PQpingParams`](../db.lm2#L22396):**

```lm2
db\sql\postgresql_libpq\PQpingParams(input_keywords input_values input_expand_dbname)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-connect.c:783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-783)

Источник: [fe-connect.c:777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L777) · [libpq-fe.h:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L563)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQpingParams](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_a1726c6d25f486d3"></a>
## `PQpipelineStatus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@const_PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `PGpipelineStatus`.

```c
extern PGpipelineStatus PQpipelineStatus ( const PGconn * conn )
```

**Нативный результат:** `PGpipelineStatus`.

**Форма вызова [`PQpipelineStatus`](../db.lm2#L24180):**

```lm2
db\sql\postgresql_libpq\PQpipelineStatus(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-connect.c:7688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7688)

Источник: [libpq-fe.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L417)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQpipelineStatus](https://www.postgresql.org/docs/18/libpq-pipeline-mode.html#LIBPQ-PIPELINE-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_6eba9f66de093279"></a>
## `PQpipelineSync`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQpipelineSync ( PGconn * conn )
```

PQpipelineSync Отправьте сообщение синхронизации как часть конвейера и сбросьте его на сервер.

**Нативный результат:** `int`.

**Форма вызова [`PQpipelineSync`](../db.lm2#L23959):**

```lm2
db\sql\postgresql_libpq\PQpipelineSync(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:3303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3303)

Источник: [fe-exec.c:3298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3298) · [libpq-fe.h:539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L539)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQpipelineSync](https://www.postgresql.org/docs/18/libpq-pipeline-mode.html#LIBPQ-PIPELINE-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_608f8b8d54740278"></a>
## `PQport`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@const_PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQport ( const PGconn * conn )
```

**Нативный результат:** `char *`.

**Форма вызова [`PQport`](../db.lm2#L24278):**

```lm2
db\sql\postgresql_libpq\PQport(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-connect.c:7547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7547)

Источник: [libpq-fe.h:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L404)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQport](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_bc7928d0325a346f"></a>
## `PQprepare`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `stmtName` | `const_char_ptr` | Имя подготовленного оператора на сервере; пустое имя выбирает безымянный оператор. † |
| `query` | `const_char_ptr` | Текст SQL-команды, передаваемый PostgreSQL для подготовки или выполнения. † |
| `nParams` | `int` | Число SQL-параметров, описанных сопровождающими массивами параметров. † |
| `paramTypes` | `@const_Oid` | Массив OID типов PostgreSQL для SQL-параметров; неуказанный тип определяется сервером. † |

**Тип результата LMX:** `@PGresult`.

```c
extern PGresult * PQprepare ( PGconn * conn , const char * stmtName , const char * query , int nParams , const Oid * paramTypes )
```

PQprepare Создает подготовленный оператор, отправляя сообщение синтаксического анализа.

Если запрос даже не был отправлен, верните NULL; conn->errorMessage установлено на соответствующее сообщение.
Если запрос был отправлен, возвращается новый PGresult (который может указывать либо на успех, либо на неудачу).
Пользователь несет ответственность за освобождение PGresult с помощью PQclear() после завершения работы с ним.

**Нативный результат:** `PGresult *`.

**Форма вызова [`PQprepare`](../db.lm2#L22949):**

```lm2
db\sql\postgresql_libpq\PQprepare(input_conn input_stmtName input_query input_nParams input_paramTypes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:2323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2323)

Источник: [fe-exec.c:2311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2311) · [libpq-fe.h:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L495)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQprepare](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_2014a73354f65f9c"></a>
## `PQprint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fout` | `@FILE` | Output stream. |
| `res` | `@const_PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `po` | `@const_PQprintOpt` | Настройки оформления таблицы результата запроса, включая заголовки, разделители полей, выравнивание и вид вывода. † |

```c
extern void PQprint ( FILE * fout , const PGresult * res , const PQprintOpt * po )
```

=== в fe-print.c ===

PQprint()

Отформатируйте результаты запроса для печати.

PQprintOpt — это typedef (structure), содержащая различные flag и параметры. за подробностями обратитесь к libpq-fe.h

Вероятно, эту function когда-нибудь придется удалить, поскольку psql ее больше не использует. Однако неясно, в какой степени это используется внешними клиентами.

**Нативный результат:** `void`.

**Форма вызова [`PQprint`](../db.lm2#L22518):**

```lm2
db\sql\postgresql_libpq\PQprint(input_fout input_res input_po)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-print.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-print.c&lang=ru#line-69)

Источник: [fe-print.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-print.c#L55) · [libpq-fe.h:662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L662) · [libpq-fe.h:664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L664)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQprint](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_de477fb6bc7fe76f"></a>
## `PQprintTuples`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `@const_PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `fout` | `@FILE` | Output stream. |
| `PrintAttNames` | `int` | Выводить ли имена attributes. |
| `TerseOutput` | `int` | Выводить ли вертикальные разделители. |
| `colWidth` | `int` | Ширина column; 0 означает переменную ширину. |

```c
extern void PQprintTuples ( const PGresult * res , FILE * fout , int PrintAttNames , int TerseOutput , int colWidth )
```

**Нативный результат:** `void`.

**Форма вызова [`PQprintTuples`](../db.lm2#L23730):**

```lm2
db\sql\postgresql_libpq\PQprintTuples(input_res input_fout input_PrintAttNames input_TerseOutput input_colWidth)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-print.c:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-print.c&lang=ru#line-702)

Источник: [libpq-fe.h:678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L678) · [fe-print.c:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-print.c#L704) · [fe-print.c:705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-print.c#L705) · [fe-print.c:706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-print.c#L706) · [fe-print.c:703](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-print.c#L703)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_1536917162c64970"></a>
## `PQprotocolVersion`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@const_PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQprotocolVersion ( const PGconn * conn )
```

**Нативный результат:** `int`.

**Форма вызова [`PQprotocolVersion`](../db.lm2#L24225):**

```lm2
db\sql\postgresql_libpq\PQprotocolVersion(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-connect.c:7614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7614)

Источник: [libpq-fe.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L411)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQprotocolVersion](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_dc07b41fde6a582f"></a>
## `PQputCopyData`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `buffer` | `const_char_ptr` | Исходные байты для отправки в потоке COPY. † |
| `nbytes` | `int` | Объём данных в байтах. † |

**Тип результата LMX:** `int`.

```c
extern int PQputCopyData ( PGconn * conn , const char * buffer , int nbytes )
```

Подпрограммы для копирования/вывода

PQputCopyData — отправка некоторых данных на сервер во время COPY IN  или COPY BOTH

. Возвращает 1 в случае успеха, 0, если данные не удалось отправить (возможно только в неблокирующем режиме), или -1, если возникает ошибка.

**Нативный результат:** `int`.

**Форма вызова [`PQputCopyData`](../db.lm2#L22964):**

```lm2
db\sql\postgresql_libpq\PQputCopyData(input_conn input_buffer input_nbytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:2712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2712)

Источник: [fe-exec.c:2705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2705) · [libpq-fe.h:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L546) · [libpq-fe.h:547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L547)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQputCopyData](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-SEND) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_d8bd8e97a94ab97e"></a>
## `PQputCopyEnd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `errormsg` | `const_char_ptr` | Сообщение об ошибке при прерывании COPY; отсутствие сообщения означает нормальное завершение. † |

**Тип результата LMX:** `int`.

```c
extern int PQputCopyEnd ( PGconn * conn , const char * errormsg )
```

PQputCopyEnd — отправить индикацию EOF на серверную часть во время COPY IN.

После вызова используйте PQgetResult(), чтобы проверить статус завершения команды.

Возвращает 1 в случае успеха или -1 в случае возникновения ошибки.

**Нативный результат:** `int`.

**Форма вызова [`PQputCopyEnd`](../db.lm2#L22723):**

```lm2
db\sql\postgresql_libpq\PQputCopyEnd(input_conn input_errormsg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:2766](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2766)

Источник: [fe-exec.c:2758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2758) · [libpq-fe.h:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L548)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQputCopyEnd](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-SEND) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_8c4e46202d2e9589"></a>
## `PQputline`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `string` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `int`.

```c
extern int PQputline ( PGconn * conn , const char * string )
```

PQputline — отправляет string на сервер во время COPY IN. . Возвращает 0, если OK, EOF , если нет.

Это устарело в первую очередь потому, что соглашение о возврате не позволяет вызывающей стороне определить разницу между серьезной ошибкой и сбоем отправки в неблочном режиме.

**Нативный результат:** `int`.

**Форма вызова [`PQputline`](../db.lm2#L22853):**

```lm2
db\sql\postgresql_libpq\PQputline(input_conn input_string)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:2935](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2935)

Источник: [fe-exec.c:2926](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2926) · [libpq-fe.h:553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L553)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQputline](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-DEPRECATED) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_bb0dc4c26c535b9a"></a>
## `PQputnbytes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `buffer` | `const_char_ptr` | Исходные байты для отправки в потоке COPY. † |
| `nbytes` | `int` | Объём данных в байтах. † |

**Тип результата LMX:** `int`.

```c
extern int PQputnbytes ( PGconn * conn , const char * buffer , int nbytes )
```

PQputnbytes — аналогично PQputline, но buffer не обязательно должен заканчиваться нулем. Возвращает 0, если OK, EOF , если нет.

**Нативный результат:** `int`.

**Форма вызова [`PQputnbytes`](../db.lm2#L22972):**

```lm2
db\sql\postgresql_libpq\PQputnbytes(input_conn input_buffer input_nbytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:2945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2945)

Источник: [fe-exec.c:2940](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2940) · [libpq-fe.h:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L555)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQputnbytes](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-DEPRECATED) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_a6ab7031e747b0a8"></a>
## `PQregisterEventProc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `proc` | `PGEventProc` | Зарегистрированный обработчик событий libpq, идентифицирующий прикладное состояние событий. † |
| `name` | `const_char_ptr` | Диагностическое имя регистрируемого обработчика событий libpq. † |
| `passThrough` | `@` | Контекст приложения, передаваемый зарегистрированному обработчику событий libpq. † |

**Тип результата LMX:** `int`.

```c
extern int PQregisterEventProc ( PGconn * conn , PGEventProc proc , const char * name , void * passThrough )
```

Регистрирует процесс события с данным PGconn.

Регистрирует процесс события с данным PGconn.

Один и тот же процесс не может быть зарегистрирован более одного раза в PGconn.  Это ограничение необходимо, поскольку мы используем адрес процедуры для идентификации события для таких целей, как PQinstanceData().

argument name используется в сообщениях об ошибках для облегчения отладки.
Необходимо указать имя, но оно не обязательно должно быть уникальным.  string копируется, поэтому переданное значение не обязательно должно быть долгоживущим.

argument passThrough представляет собой pointer на приложение, и ему может быть присвоено значение NULL, если это не требуется.  Он передается в процесс обработки событий всякий раз, когда вызывается процесс события, и libpq не затрагивает его иным образом.

В случае успеха function возвращает ненулевое значение.  Если function завершается неудачей, возвращается ноль.

**Нативный результат:** `int`.

**Форма вызова [`PQregisterEventProc`](../db.lm2#L22631):**

```lm2
db\sql\postgresql_libpq\PQregisterEventProc(input_conn input_proc input_name input_passThrough)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [libpq-events.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=ru#line-40)

Источник: [libpq-events.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.c#L21) · [libpq-events.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L71) · [libpq-events.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L72)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQregisterEventProc](https://www.postgresql.org/docs/18/libpq-events.html#LIBPQ-EVENTS-FUNCS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_972d55051d9c385c"></a>
## `PQregisterThreadLock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `newhandler` | `pgthreadlock_t` | Прикладной обработчик блокировки и разблокировки для общих средств libpq, чувствительных к многопоточности. † |

**Тип результата LMX:** `pgthreadlock_t`.

```c
extern pgthreadlock_t PQregisterThreadLock ( pgthreadlock_t newhandler )
```

**Нативный результат:** `pgthreadlock_t`.

**Форма вызова [`PQregisterThreadLock`](../db.lm2#L23817):**

```lm2
db\sql\postgresql_libpq\PQregisterThreadLock(input_newhandler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-connect.c:8302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-8302)

Источник: [libpq-fe.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L470)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_24f9f58d02f19d73"></a>
## `PQrequestCancel`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQrequestCancel ( PGconn * conn )
```

устаревшая версия PQcancel; не thread-safe

PQrequestCancel: старая, не thread-safe function для запроса отмены запроса.

Возвращает true, если можно отправить запрос на отмену, и false, если нет.

В случае сбоя сообщение об ошибке сохраняется в conn->errorMessage; это означает, что это нельзя использовать, когда с object соединения могут выполняться другие активные операции.

Примечание: сообщения об ошибках будут обрезаны при текущем размере buffer сообщений об ошибках, поскольку мы не смеем пытаться расширить conn->errorMessage!

**Нативный результат:** `int`.

**Форма вызова [`PQrequestCancel`](../db.lm2#L23965):**

```lm2
db\sql\postgresql_libpq\PQrequestCancel(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-cancel.c:752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-752)

Источник: [fe-cancel.c:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L739) · [libpq-fe.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L395) · [libpq-fe.h:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L396)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQrequestCancel](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-DEPRECATED) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_531a7731b7f2a7e5"></a>
## `PQresStatus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `status` | `ExecStatusType` | Код состояния выполнения запроса из ExecStatusType. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQresStatus ( ExecStatusType status )
```

**Нативный результат:** `char *`.

**Форма вызова [`PQresStatus`](../db.lm2#L21979):**

```lm2
db\sql\postgresql_libpq\PQresStatus(input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:3450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3450)

Источник: [libpq-fe.h:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L583)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQresStatus](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_2a5e68a16c1c201c"></a>
## `PQreset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

```c
extern void PQreset ( PGconn * conn )
```

Синхронный (блокирующий)

PQreset: сбрасывает соединение с серверной частью, закрыв существующее соединение и создав новое.

**Нативный результат:** `void`.

**Форма вызова [`PQreset`](../db.lm2#L24079):**

```lm2
db\sql\postgresql_libpq\PQreset(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-connect.c:5321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-5321)

Источник: [fe-connect.c:5316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L5316) · [libpq-fe.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L365) · [libpq-fe.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L366)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQreset](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_c1e3bbf5e177a551"></a>
## `PQresetPoll`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `PostgresPollingStatusType`.

```c
extern PostgresPollingStatusType PQresetPoll ( PGconn * conn )
```

PQresetPoll: сбрасывает соединение с серверной частью, закрывает существующее соединение и создает новое.

**Нативный результат:** `PostgresPollingStatusType`.

**Форма вызова [`PQresetPoll`](../db.lm2#L23896):**

```lm2
db\sql\postgresql_libpq\PQresetPoll(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-connect.c:5373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-5373)

Источник: [fe-connect.c:5367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L5367) · [libpq-fe.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L363)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQresetPoll](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_fb6b9afa7f627f9e"></a>
## `PQresetStart`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQresetStart ( PGconn * conn )
```

Асинхронный (неблокирующий)

PQresetStart:
сбрасывает соединение с серверной частью, закрывает существующее соединение и устанавливает новое. Возвращает 1 в случае успеха, 0 в случае неудачи.

**Нативный результат:** `int`.

**Форма вызова [`PQresetStart`](../db.lm2#L23971):**

```lm2
db\sql\postgresql_libpq\PQresetStart(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-connect.c:5354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-5354)

Источник: [fe-connect.c:5347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L5347) · [libpq-fe.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L361) · [libpq-fe.h:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L362)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQresetStart](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_6599626b902f959a"></a>
## `PQresultAlloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `@PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `nBytes` | `size_t` | Число байтов для выделения со временем жизни объекта результата. † |

**Тип результата LMX:** `@`.

```c
extern void * PQresultAlloc ( PGresult * res , size_t nBytes )
```

pqResultAlloc — экспортированная процедура выделения локального storage в PGresult.

Мы принудительно выровняем все такие выделения по максимальному значению, поскольку не знаем, может ли значение быть двоичным.

**Нативный результат:** `void *`.

**Форма вызова [`PQresultAlloc`](../db.lm2#L23466):**

```lm2
db\sql\postgresql_libpq\PQresultAlloc(input_res input_nBytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-544)

Источник: [fe-exec.c:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L537) · [libpq-fe.h:639](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L639)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQresultAlloc](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_086dd6fd63d07323"></a>
## `PQresultErrorField`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `@const_PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `fieldcode` | `int` | Код PG_DIAG_*, выбирающий поле серверной диагностики ошибки. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQresultErrorField ( const PGresult * res , int fieldcode )
```

**Нативный результат:** `char *`.

**Форма вызова [`PQresultErrorField`](../db.lm2#L23632):**

```lm2
db\sql\postgresql_libpq\PQresultErrorField(input_res input_fieldcode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:3497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3497)

Источник: [libpq-fe.h:588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L588)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQresultErrorField](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_d426753168b4a60d"></a>
## `PQresultErrorMessage`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `@const_PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQresultErrorMessage ( const PGresult * res )
```

**Нативный результат:** `char *`.

**Форма вызова [`PQresultErrorMessage`](../db.lm2#L24350):**

```lm2
db\sql\postgresql_libpq\PQresultErrorMessage(input_res)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:3458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3458)

Источник: [libpq-fe.h:584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L584)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQresultErrorMessage](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_f33a274741a4c5ab"></a>
## `PQresultInstanceData`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@const_PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `proc` | `PGEventProc` | Зарегистрированный обработчик событий libpq, идентифицирующий прикладное состояние событий. † |

**Тип результата LMX:** `@`.

```c
extern void * PQresultInstanceData ( const PGresult * result , PGEventProc proc )
```

Получает данные instance PGresult для предоставленной процедуры.

Получите "instance data", если таковой имеется, для этого события.

**Нативный результат:** `void *`.

**Форма вызова [`PQresultInstanceData`](../db.lm2#L23535):**

```lm2
db\sql\postgresql_libpq\PQresultInstanceData(input_result input_proc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [libpq-events.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=ru#line-165)

Источник: [libpq-events.c:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.c#L161) · [libpq-events.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L84) · [libpq-events.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L85)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQresultInstanceData](https://www.postgresql.org/docs/18/libpq-events.html#LIBPQ-EVENTS-FUNCS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_0c74532658c20014"></a>
## `PQresultMemorySize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `@const_PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |

**Тип результата LMX:** `size_t`.

```c
extern size_t PQresultMemorySize ( const PGresult * res )
```

PQresultMemorySize — возвращает общий объем пространства, выделенного для PGresult.

**Нативный результат:** `size_t`.

**Форма вызова [`PQresultMemorySize`](../db.lm2#L24360):**

```lm2
db\sql\postgresql_libpq\PQresultMemorySize(input_res)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-669)

Источник: [fe-exec.c:664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L664) · [libpq-fe.h:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L640)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQresultMemorySize](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_25ba80f8b21d591c"></a>
## `PQresultSetInstanceData`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `proc` | `PGEventProc` | Зарегистрированный обработчик событий libpq, идентифицирующий прикладное состояние событий. † |
| `data` | `@` | Прикладное состояние, связываемое с этим соединением или результатом и указанным обработчиком событий. † |

**Тип результата LMX:** `int`.

```c
extern int PQresultSetInstanceData ( PGresult * result , PGEventProc proc , void * data )
```

Устанавливает данные instance PGresult для предоставленной процедуры в data.

Установите "instance data" для события в PGresult.
Возвращает ненулевое значение в случае успеха и ноль в случае неудачи.

**Нативный результат:** `int`.

**Форма вызова [`PQresultSetInstanceData`](../db.lm2#L23417):**

```lm2
db\sql\postgresql_libpq\PQresultSetInstanceData(input_result input_proc input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [libpq-events.c:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=ru#line-142)

Источник: [libpq-events.c:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.c#L137) · [libpq-events.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L81) · [libpq-events.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L82)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQresultSetInstanceData](https://www.postgresql.org/docs/18/libpq-events.html#LIBPQ-EVENTS-FUNCS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_7caee68362a66b3e"></a>
## `PQresultStatus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `@const_PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |

**Тип результата LMX:** `ExecStatusType`.

```c
extern ExecStatusType PQresultStatus ( const PGresult * res )
```

function доступа для object PGresult

====== функции доступа для PGresult ========

**Нативный результат:** `ExecStatusType`.

**Фрагмент исходного примера:**

```c
}

/* Set always-secure search path, so malicious users can't take control. */
res = PQexec(conn,
			 "SELECT pg_catalog.set_config('search_path', '', false)");
if (PQresultStatus(res) != PGRES_TUPLES_OK)
{
	fprintf(stderr, "SET failed: %s", PQerrorMessage(conn));
	PQclear(res);
	exit_nicely(conn);
}

/*
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: PostgreSQL AND BSD-3-Clause (поддержка SHA1/SHA2/MD5/snprintf) AND ISC (inet_net_ntop/timingsafe_bcmp). Пример не запускался (NOT_RUN). Условия запуска: PostgreSQL и conninfo в argv либо переменных окружения PG*; по умолчанию dbname=postgres.

**Форма вызова [`PQresultStatus`](../db.lm2#L24300):**

```lm2
db\sql\postgresql_libpq\PQresultStatus(input_res)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:3442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3442)

Источник: [fe-exec.c:3439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3439) · [libpq-fe.h:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L581) · [libpq-fe.h:582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L582) · [testlibpq.c:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq.c#L53)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQresultStatus](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_db30008ed106c43f"></a>
## `PQresultVerboseErrorMessage`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `@const_PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `verbosity` | `PGVerbosity` | Уровень подробности форматирования сообщений об ошибках PostgreSQL. † |
| `show_context` | `PGContextVisibility` | Правило включения контекста в сообщение об ошибке PostgreSQL. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQresultVerboseErrorMessage ( const PGresult * res , PGVerbosity verbosity , PGContextVisibility show_context )
```

**Нативный результат:** `char *`.

**Форма вызова [`PQresultVerboseErrorMessage`](../db.lm2#L23549):**

```lm2
db\sql\postgresql_libpq\PQresultVerboseErrorMessage(input_res input_verbosity input_show_context)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:3466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3466)

Источник: [libpq-fe.h:585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L585)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQresultVerboseErrorMessage](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_1574e6bb85dda079"></a>
## `PQsendClosePortal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `portal` | `const_char_ptr` | Имя серверного портала, обозначающего выполнение запроса или курсор. † |

**Тип результата LMX:** `int`.

```c
extern int PQsendClosePortal ( PGconn * conn , const char * portal )
```

PQsendClosePortal Отправьте команду закрытия портала, но не ждите ее завершения.

**Результат:** 1 в случае успешной отправки 0 в случае ошибки (установлен conn->errorMessage)

**Форма вызова [`PQsendClosePortal`](../db.lm2#L22748):**

```lm2
db\sql\postgresql_libpq\PQsendClosePortal(input_conn input_portal)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:2586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2586)

Источник: [fe-exec.c:2578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2578) · [libpq-fe.h:620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L620)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsendClosePortal](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_18d98ab5b962c8d6"></a>
## `PQsendClosePrepared`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `stmt` | `const_char_ptr` | Имя подготовленного оператора на сервере; пустое имя выбирает безымянный оператор. † |

**Тип результата LMX:** `int`.

```c
extern int PQsendClosePrepared ( PGconn * conn , const char * stmt )
```

PQsendClosePrepared Отправьте команду Close Statement, но не ждите ее завершения.

**Результат:** 1 в случае успешной отправки 0 в случае ошибки (установлен conn->errorMessage)

**Форма вызова [`PQsendClosePrepared`](../db.lm2#L22814):**

```lm2
db\sql\postgresql_libpq\PQsendClosePrepared(input_conn input_stmt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:2573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2573)

Источник: [fe-exec.c:2565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2565) · [libpq-fe.h:619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L619)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsendClosePrepared](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_5769a7bbf6a50c23"></a>
## `PQsendDescribePortal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `portal` | `const_char_ptr` | Имя серверного портала, обозначающего выполнение запроса или курсор. † |

**Тип результата LMX:** `int`.

```c
extern int PQsendDescribePortal ( PGconn * conn , const char * portal )
```

PQsendDescribePortal Отправьте команду описания портала, но не ждите ее завершения.

**Результат:** 1 в случае успешной отправки 0 в случае ошибки (установлен conn->errorMessage)

**Форма вызова [`PQsendDescribePortal`](../db.lm2#L22756):**

```lm2
db\sql\postgresql_libpq\PQsendDescribePortal(input_conn input_portal)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:2521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2521)

Источник: [fe-exec.c:2513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2513) · [libpq-fe.h:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L614)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsendDescribePortal](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_45aaef07403f834e"></a>
## `PQsendDescribePrepared`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `stmt` | `const_char_ptr` | Имя подготовленного оператора на сервере; пустое имя выбирает безымянный оператор. † |

**Тип результата LMX:** `int`.

```c
extern int PQsendDescribePrepared ( PGconn * conn , const char * stmt )
```

PQsendDescribePrepared Отправьте команду описания оператора, но не ждите ее завершения.

**Результат:** 1 в случае успешной отправки 0 в случае ошибки (установлен conn->errorMessage)

**Форма вызова [`PQsendDescribePrepared`](../db.lm2#L22822):**

```lm2
db\sql\postgresql_libpq\PQsendDescribePrepared(input_conn input_stmt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:2508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2508)

Источник: [fe-exec.c:2500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2500) · [libpq-fe.h:613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L613)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsendDescribePrepared](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_dc3d7031404d37d9"></a>
## `PQsendFlushRequest`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQsendFlushRequest ( PGconn * conn )
```

PQsendFlushRequest Отправьте серверу запрос на очистку buffer. Полезно в режиме конвейера, когда точка синхронизации нежелательна.

**Нативный результат:** `int`.

**Форма вызова [`PQsendFlushRequest`](../db.lm2#L23978):**

```lm2
db\sql\postgresql_libpq\PQsendFlushRequest(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:3402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3402)

Источник: [fe-exec.c:3396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3396) · [libpq-fe.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L540)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsendFlushRequest](https://www.postgresql.org/docs/18/libpq-pipeline-mode.html#LIBPQ-PIPELINE-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_500ec2cf085a9f76"></a>
## `PQsendPipelineSync`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQsendPipelineSync ( PGconn * conn )
```

PQsendPipelineSync Отправка сообщения синхронизации как часть конвейера без сброса на сервер.

**Нативный результат:** `int`.

**Форма вызова [`PQsendPipelineSync`](../db.lm2#L23984):**

```lm2
db\sql\postgresql_libpq\PQsendPipelineSync(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:3313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3313)

Источник: [fe-exec.c:3308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3308) · [libpq-fe.h:541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L541)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsendPipelineSync](https://www.postgresql.org/docs/18/libpq-pipeline-mode.html#LIBPQ-PIPELINE-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_f7b62e287666405b"></a>
## `PQsendPrepare`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `stmtName` | `const_char_ptr` | Имя подготовленного оператора на сервере; пустое имя выбирает безымянный оператор. † |
| `query` | `const_char_ptr` | Текст SQL-команды, передаваемый PostgreSQL для подготовки или выполнения. † |
| `nParams` | `int` | Число SQL-параметров, описанных сопровождающими массивами параметров. † |
| `paramTypes` | `@const_Oid` | Массив OID типов PostgreSQL для SQL-параметров; неуказанный тип определяется сервером. † |

**Тип результата LMX:** `int`.

```c
extern int PQsendPrepare ( PGconn * conn , const char * stmtName , const char * query , int nParams , const Oid * paramTypes )
```

PQsendPrepare Отправьте сообщение синтаксического анализа, но не ждите его завершения.

**Результат:** 1 в случае успешной отправки 0 в случае ошибки (установлен conn->errorMessage)

**Форма вызова [`PQsendPrepare`](../db.lm2#L22931):**

```lm2
db\sql\postgresql_libpq\PQsendPrepare(input_conn input_stmtName input_query input_nParams input_paramTypes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:1553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-1553)

Источник: [fe-exec.c:1545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L1545) · [libpq-fe.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L518)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsendPrepare](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_21d3c3e6b8fb80da"></a>
## `PQsendQuery`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `query` | `const_char_ptr` | Текст SQL-команды, передаваемый PostgreSQL для подготовки или выполнения. † |

**Тип результата LMX:** `int`.

```c
extern int PQsendQuery ( PGconn * conn , const char * query )
```

Интерфейс для множественных результатов или асинхронных запросов

PQsendQuery Отправьте запрос, но не ждите его завершения.

**Результат:** 1 в случае успешной отправки 0 в случае ошибки (установлен conn->errorMessage)

PQsendQueryContinue — это неэкспортируемая версия, которая ведет себя идентично, за исключением того, что она не сбрасывает conn->errorMessage.

**Форма вызова [`PQsendQuery`](../db.lm2#L22789):**

```lm2
db\sql\postgresql_libpq\PQsendQuery(input_conn input_query)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:1433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-1433)

Источник: [fe-exec.c:1422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L1422) · [libpq-fe.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L506) · [libpq-fe.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L509)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsendQuery](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_f666e02076d960fb"></a>
## `PQsendQueryParams`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `command` | `const_char_ptr` | Текст SQL-команды, передаваемый PostgreSQL для подготовки или выполнения. † |
| `nParams` | `int` | Число SQL-параметров, описанных сопровождающими массивами параметров. † |
| `paramTypes` | `@const_Oid` | Массив OID типов PostgreSQL для SQL-параметров; неуказанный тип определяется сервером. † |
| `paramValues` | `const_char_ptr_const_ptr` | Массив адресов значений параметров; элемент NULL означает SQL NULL, остальные значения имеют соответствующий текстовый или двоичный формат. † |
| `paramLengths` | `const_int_ptr` | Длины двоичных значений SQL-параметров в байтах; текстовые параметры используют строки с завершающим нулём. † |
| `paramFormats` | `const_int_ptr` | Коды формата каждого параметра: 0 — текстовый, 1 — двоичный. † |
| `resultFormat` | `int` | Запрошенный формат полей результата: 0 — текстовый, 1 — двоичный. † |

**Тип результата LMX:** `int`.

```c
extern int PQsendQueryParams ( PGconn * conn , const char * command , int nParams , const Oid * paramTypes , const char * const * paramValues , const int * paramLengths , const int * paramFormats , int resultFormat )
```

PQsendQueryParams Как и PQsendQuery, но использует расширенный протокол запросов, чтобы можно было передавать parameter.

**Нативный результат:** `int`.

**Форма вызова [`PQsendQueryParams`](../db.lm2#L23044):**

```lm2
db\sql\postgresql_libpq\PQsendQueryParams(input_conn input_command input_nParams input_paramTypes input_paramValues input_paramLengths input_paramFormats input_resultFormat)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:1509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-1509)

Источник: [fe-exec.c:1504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L1504) · [libpq-fe.h:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L510)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsendQueryParams](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_58f09a7b71f4a2ea"></a>
## `PQsendQueryPrepared`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `stmtName` | `const_char_ptr` | Имя подготовленного оператора на сервере; пустое имя выбирает безымянный оператор. † |
| `nParams` | `int` | Число SQL-параметров, описанных сопровождающими массивами параметров. † |
| `paramValues` | `const_char_ptr_const_ptr` | Массив адресов значений параметров; элемент NULL означает SQL NULL, остальные значения имеют соответствующий текстовый или двоичный формат. † |
| `paramLengths` | `const_int_ptr` | Длины двоичных значений SQL-параметров в байтах; текстовые параметры используют строки с завершающим нулём. † |
| `paramFormats` | `const_int_ptr` | Коды формата каждого параметра: 0 — текстовый, 1 — двоичный. † |
| `resultFormat` | `int` | Запрошенный формат полей результата: 0 — текстовый, 1 — двоичный. † |

**Тип результата LMX:** `int`.

```c
extern int PQsendQueryPrepared ( PGconn * conn , const char * stmtName , int nParams , const char * const * paramValues , const int * paramLengths , const int * paramFormats , int resultFormat )
```

PQsendQueryPrepared Как и PQsendQuery, но выполняет заранее подготовленный оператор, используя расширенный протокол запроса, чтобы мы могли передавать parameter.

**Нативный результат:** `int`.

**Форма вызова [`PQsendQueryPrepared`](../db.lm2#L22996):**

```lm2
db\sql\postgresql_libpq\PQsendQueryPrepared(input_conn input_stmtName input_nParams input_paramValues input_paramLengths input_paramFormats input_resultFormat)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:1650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-1650)

Источник: [fe-exec.c:1644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L1644) · [libpq-fe.h:521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L521)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsendQueryPrepared](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_49d20a699dab8821"></a>
## `PQserverVersion`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@const_PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQserverVersion ( const PGconn * conn )
```

**Нативный результат:** `int`.

**Форма вызова [`PQserverVersion`](../db.lm2#L24230):**

```lm2
db\sql\postgresql_libpq\PQserverVersion(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-connect.c:7634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7634)

Источник: [libpq-fe.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L413)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQserverVersion](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_4862c38c91fee26c"></a>
## `PQsetAuthDataHook`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hook` | `PQauthDataHook_type` | Прикладной обработчик предоставления дополнительных данных аутентификации, например учётных данных OAuth. † |

```c
extern void PQsetAuthDataHook ( PQauthDataHook_type hook )
```

**Нативный результат:** `void`.

**Форма вызова [`PQsetAuthDataHook`](../db.lm2#L22138):**

```lm2
db\sql\postgresql_libpq\PQsetAuthDataHook(input_hook)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-auth.c:1597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=ru#line-1597)

Источник: [libpq-fe.h:815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L815)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetAuthDataHook](https://www.postgresql.org/docs/18/libpq-oauth.html#LIBPQ-OAUTH-AUTHDATA-HOOKS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_27d2dc7177d1c7fd"></a>
## `PQsetChunkedRowsMode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `chunkSize` | `int` | Максимальное число строк результата, выдаваемых вместе одной порцией. † |

**Тип результата LMX:** `int`.

```c
extern int PQsetChunkedRowsMode ( PGconn * conn , int chunkSize )
```

Выбор режима обработки результатов по частям

**Нативный результат:** `int`.

**Форма вызова [`PQsetChunkedRowsMode`](../db.lm2#L23130):**

```lm2
db\sql\postgresql_libpq\PQsetChunkedRowsMode(input_conn input_chunkSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:1982](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-1982)

Источник: [fe-exec.c:1978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L1978) · [libpq-fe.h:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L529)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetChunkedRowsMode](https://www.postgresql.org/docs/18/libpq-single-row-mode.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_c0ec5f7560a1f09c"></a>
## `PQsetClientEncoding`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `encoding` | `const_char_ptr` | Имя кодировки обмена текстом между клиентом и сервером. † |

**Тип результата LMX:** `int`.

```c
extern int PQsetClientEncoding ( PGconn * conn , const char * encoding )
```

**Нативный результат:** `int`.

**Форма вызова [`PQsetClientEncoding`](../db.lm2#L22711):**

```lm2
db\sql\postgresql_libpq\PQsetClientEncoding(input_conn input_encoding)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-connect.c:7742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7742)

Источник: [libpq-fe.h:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L422)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetClientEncoding](https://www.postgresql.org/docs/18/libpq-control.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_d6ef48a0451aaa70"></a>
## `PQsetErrorContextVisibility`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `show_context` | `PGContextVisibility` | Правило включения контекста в сообщение об ошибке PostgreSQL. † |

**Тип результата LMX:** `PGContextVisibility`.

```c
extern PGContextVisibility PQsetErrorContextVisibility ( PGconn * conn , PGContextVisibility show_context )
```

Установите видимость CONTEXT для PQerrorMessage и PQresultErrorMessage.

**Нативный результат:** `PGContextVisibility`.

**Форма вызова [`PQsetErrorContextVisibility`](../db.lm2#L22614):**

```lm2
db\sql\postgresql_libpq\PQsetErrorContextVisibility(input_conn input_show_context)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-connect.c:7796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7796)

Источник: [libpq-fe.h:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L449) · [libpq-fe.h:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L450)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetErrorContextVisibility](https://www.postgresql.org/docs/18/libpq-control.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_07be57f94f2e4840"></a>
## `PQsetErrorVerbosity`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `verbosity` | `PGVerbosity` | Уровень подробности форматирования сообщений об ошибках PostgreSQL. † |

**Тип результата LMX:** `PGVerbosity`.

```c
extern PGVerbosity PQsetErrorVerbosity ( PGconn * conn , PGVerbosity verbosity )
```

Установите уровень детализации для PQerrorMessage и PQresultErrorMessage.

**Нативный результат:** `PGVerbosity`.

**Форма вызова [`PQsetErrorVerbosity`](../db.lm2#L22659):**

```lm2
db\sql\postgresql_libpq\PQsetErrorVerbosity(input_conn input_verbosity)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-connect.c:7784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7784)

Источник: [libpq-fe.h:446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L446) · [libpq-fe.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L447)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetErrorVerbosity](https://www.postgresql.org/docs/18/libpq-control.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_dae8f0e0d686e8d4"></a>
## `PQsetInstanceData`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `proc` | `PGEventProc` | Зарегистрированный обработчик событий libpq, идентифицирующий прикладное состояние событий. † |
| `data` | `@` | Прикладное состояние, связываемое с этим соединением или результатом и указанным обработчиком событий. † |

**Тип результата LMX:** `int`.

```c
extern int PQsetInstanceData ( PGconn * conn , PGEventProc proc , void * data )
```

Устанавливает данные instance PGconn для предоставленной процедуры в data.

Установите "instance data" для события в PGconn.
Возвращает ненулевое значение в случае успеха и ноль в случае неудачи.

**Нативный результат:** `int`.

**Форма вызова [`PQsetInstanceData`](../db.lm2#L22646):**

```lm2
db\sql\postgresql_libpq\PQsetInstanceData(input_conn input_proc input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [libpq-events.c:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=ru#line-98)

Источник: [libpq-events.c:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.c#L93) · [libpq-events.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L75) · [libpq-events.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L76)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetInstanceData](https://www.postgresql.org/docs/18/libpq-events.html#LIBPQ-EVENTS-FUNCS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_9d0efff01db42379"></a>
## `PQsetNoticeProcessor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `proc` | `PQnoticeProcessor` | Обработчик приложения, получающий уведомления PostgreSQL текстом или структурированным результатом. † |
| `arg` | `@` | Контекст приложения, передаваемый обработчику уведомлений. † |

**Тип результата LMX:** `PQnoticeProcessor`.

```c
extern PQnoticeProcessor PQsetNoticeProcessor ( PGconn * conn , PQnoticeProcessor proc , void * arg )
```

**Нативный результат:** `PQnoticeProcessor`.

**Форма вызова [`PQsetNoticeProcessor`](../db.lm2#L22673):**

```lm2
db\sql\postgresql_libpq\PQsetNoticeProcessor(input_conn input_proc input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-connect.c:7825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7825)

Источник: [libpq-fe.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L457)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetNoticeProcessor](https://www.postgresql.org/docs/18/libpq-notice-processing.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_7052b33d44523309"></a>
## `PQsetNoticeReceiver`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `proc` | `PQnoticeReceiver` | Обработчик приложения, получающий уведомления PostgreSQL текстом или структурированным результатом. † |
| `arg` | `@` | Контекст приложения, передаваемый обработчику уведомлений. † |

**Тип результата LMX:** `PQnoticeReceiver`.

```c
extern PQnoticeReceiver PQsetNoticeReceiver ( PGconn * conn , PQnoticeReceiver proc , void * arg )
```

Переопределить процедуры обработки уведомлений по умолчанию

**Нативный результат:** `PQnoticeReceiver`.

**Форма вызова [`PQsetNoticeReceiver`](../db.lm2#L22688):**

```lm2
db\sql\postgresql_libpq\PQsetNoticeReceiver(input_conn input_proc input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-connect.c:7808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7808)

Источник: [libpq-fe.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L453) · [libpq-fe.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L454)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetNoticeReceiver](https://www.postgresql.org/docs/18/libpq-notice-processing.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_7d50885762e6316c"></a>
## `PQsetResultAttrs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `@PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `numAttributes` | `int` | Число переданных описаний столбцов результата. † |
| `attDescs` | `@PGresAttDesc` | Описания столбцов результата с именами, идентификаторами таблиц и типов, размерами и форматами. † |

**Тип результата LMX:** `int`.

```c
extern int PQsetResultAttrs ( PGresult * res , int numAttributes , PGresAttDesc * attDescs )
```

PQsetResultAttrs

Установите атрибуты для данного результата.  Эта function завершается с ошибкой, если в предоставленном результате уже содержатся атрибуты.  Вызов игнорируется, если numAttributes равен нулю или attDescs равен NULL.  Если function завершается неудачно, она возвращает ноль.  Если function завершается успешно, она возвращает ненулевое значение.

**Нативный результат:** `int`.

**Форма вызова [`PQsetResultAttrs`](../db.lm2#L23453):**

```lm2
db\sql\postgresql_libpq\PQsetResultAttrs(input_res input_numAttributes input_attDescs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-250)

Источник: [fe-exec.c:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L240) · [libpq-fe.h:638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L638)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetResultAttrs](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_841abab3e29dbefb"></a>
## `PQsetSSLKeyPassHook_OpenSSL`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hook` | `PQsslKeyPassHook_OpenSSL_type` | Прикладной обработчик предоставления пароля зашифрованного закрытого ключа TLS. † |

```c
extern void PQsetSSLKeyPassHook_OpenSSL ( PQsslKeyPassHook_OpenSSL_type hook )
```

**Нативный результат:** `void`.

**Форма вызова [`PQsetSSLKeyPassHook_OpenSSL`](../db.lm2#L22187):**

```lm2
db\sql\postgresql_libpq\PQsetSSLKeyPassHook_OpenSSL(input_hook)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [fe-secure-openssl.c:1960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=ru#line-1960) · [fe-secure.c:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-491)

Источник: [libpq-fe.h:830](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L830)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetSSLKeyPassHook_OpenSSL](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_08731f9fe29d51bf"></a>
## `PQsetSingleRowMode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQsetSingleRowMode ( PGconn * conn )
```

Выбор режима построчной обработки

**Нативный результат:** `int`.

**Форма вызова [`PQsetSingleRowMode`](../db.lm2#L23990):**

```lm2
db\sql\postgresql_libpq\PQsetSingleRowMode(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:1965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-1965)

Источник: [fe-exec.c:1961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L1961) · [libpq-fe.h:528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L528)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetSingleRowMode](https://www.postgresql.org/docs/18/libpq-single-row-mode.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_1c5cd23286110e49"></a>
## `PQsetTraceFlags`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `flags` | `int` | Битовая маска выбора копируемого содержимого результата либо деталей трассировки протокола согласно этой операции. † |

```c
extern void PQsetTraceFlags ( PGconn * conn , int flags )
```

редактировать части некоторых сообщений для тестирования фреймворков

Установить flag для текущего сеанса трассировки

**Нативный результат:** `void`.

**Форма вызова [`PQsetTraceFlags`](../db.lm2#L23172):**

```lm2
db\sql\postgresql_libpq\PQsetTraceFlags(input_conn input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-trace.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-trace.c&lang=ru#line-64)

Источник: [fe-trace.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-trace.c#L62) · [libpq-fe.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L479) · [libpq-fe.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L481)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetTraceFlags](https://www.postgresql.org/docs/18/libpq-control.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_07cb86e3c1e643f5"></a>
## `PQsetdbLogin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pghost` | `const_char_ptr` | Имя или адрес сервера PostgreSQL либо каталог сокета Unix. † |
| `pgport` | `const_char_ptr` | Номер порта сервера, заданный текстом. † |
| `pgoptions` | `const_char_ptr` | Параметры командной строки сервера, передаваемые при открытии сеанса PostgreSQL. † |
| `pgtty` | `const_char_ptr` | Устаревший параметр подключения tty, сохранённый для совместимости API. † |
| `dbName` | `const_char_ptr` | Имя базы PostgreSQL для подключения. † |
| `login` | `const_char_ptr` | Имя роли или пользователя PostgreSQL для аутентификации либо обработки пароля. † |
| `pwd` | `const_char_ptr` | Пароль для аутентификации соединения PostgreSQL. † |

**Тип результата LMX:** `@PGconn`.

```c
extern PGconn * PQsetdbLogin ( const char * pghost , const char * pgport , const char * pgoptions , const char * pgtty , const char * dbName , const char * login , const char * pwd )
```

---------------- PQsetdbLogin

устанавливает соединение с серверной частью postgres через мастера почты на указанном хосте и порту.

возвращает PGconn*, который необходим для всех последующих вызовов libpq.

если field состояния возвращаемого соединения — CONNECTION_BAD, то, скорее всего, будет полезен только errorMessage.
----------------

**Нативный результат:** `PGconn *`.

**Форма вызова [`PQsetdbLogin`](../db.lm2#L22328):**

```lm2
db\sql\postgresql_libpq\PQsetdbLogin(input_pghost input_pgport input_pgoptions input_pgtty input_dbName input_login input_pwd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-connect.c:2231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-2231)

Источник: [fe-connect.c:2218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L2218) · [libpq-fe.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L334)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetdbLogin](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_e2ff0b29dce9a641"></a>
## `PQsetnonblocking`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `arg` | `int` | Признак перевода соединения libpq в неблокирующий режим. † |

**Тип результата LMX:** `int`.

```c
extern int PQsetnonblocking ( PGconn * conn , int arg )
```

Установить блокирующее/неблокирующее соединение с серверной частью

PQsetnonblocking:
устанавливает неблокируемое соединение с базой данных PGconn, если аргумент имеет значение true, или блокирует его, если аргумент имеет значение false. Это не защитит вас от PQexec(), вы будете в безопасности только при использовании неблокирующего API.
Необходимо вызывать только при подключенном соединении с базой данных.

**Нативный результат:** `int`.

**Форма вызова [`PQsetnonblocking`](../db.lm2#L23118):**

```lm2
db\sql\postgresql_libpq\PQsetnonblocking(input_conn input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:3975](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3975)

Источник: [fe-exec.c:3968](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3968) · [libpq-fe.h:558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L558) · [libpq-fe.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L559)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetnonblocking](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_a60a9700a3175403"></a>
## `PQsetvalue`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `@PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `tup_num` | `int` | Индекс строки результата запроса, начиная с нуля. † |
| `field_num` | `int` | Индекс столбца результата запроса, начиная с нуля. † |
| `value` | `@char` | Новое содержимое выбранной ячейки результата; NULL означает SQL NULL. † |
| `len` | `int` | Длина переданного содержимого ячейки результата в байтах. † |

**Тип результата LMX:** `int`.

```c
extern int PQsetvalue ( PGresult * res , int tup_num , int field_num , char * value , int len )
```

Устанавливает значение для field кортежа. tup_num должен быть меньше или равен PQntuples(res). Если он равен, создается новый кортеж и добавляется к результату. Возвращает ненулевое значение в случае успеха и ноль в случае неудачи. (В случае сбоя мы сообщаем о конкретной проблеме через pqInternalNotice.)

**Нативный результат:** `int`.

**Форма вызова [`PQsetvalue`](../db.lm2#L23438):**

```lm2
db\sql\postgresql_libpq\PQsetvalue(input_res input_tup_num input_field_num input_value input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-453)

Источник: [fe-exec.c:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L445) · [libpq-fe.h:641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L641)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetvalue](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_0973d5d1bdfcd4a4"></a>
## `PQsocket`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@const_PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQsocket ( const PGconn * conn )
```

В Windows значения socket являются unsigned, а недопустимое значение socket (INVALID_SOCKET) — ~0, что при сравнении равно -1 (без предупреждения compiler). В идеале мы должны возвращать unsigned значение для PQsocket() в Windows, но это приведет к тому, что return value function будет отличаться от Unix, поэтому мы просто возвращаем -1 для недопустимых socket. http://msdn.microsoft.com/en-us/library/windows/desktop/cc507522%28v=vs.85%29.aspx http://stackoverflow.com/questions/10817252/why-is-invalid-socket-defined-as-0-in-winsock2-h-c

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
 * facilities.
 */
int			sock;
fd_set		input_mask;

sock = PQsocket(conn);

if (sock < 0)
	break;				/* shouldn't happen */

FD_ZERO(&input_mask);
FD_SET(sock, &input_mask);

```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: PostgreSQL AND BSD-3-Clause (поддержка SHA1/SHA2/MD5/snprintf) AND ISC (inet_net_ntop/timingsafe_bcmp). Пример не запускался (NOT_RUN). Условия запуска: PostgreSQL и четыре команды NOTIFY TBL2 из второго клиента; дополнительный SQL-файл показывает вариант с rule.

**Форма вызова [`PQsocket`](../db.lm2#L24238):**

```lm2
db\sql\postgresql_libpq\PQsocket(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-connect.c:7670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7670)

Источник: [fe-connect.c:7660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L7660) · [libpq-fe.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L415) · [testlibpq2.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq2.c#L117)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsocket](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_7c0046fbe1bb1c37"></a>
## `PQsocketPoll`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | Сокет соединения, готовность которого проверяется. † |
| `forRead` | `int` | Признак ожидания готовности сокета к чтению. † |
| `forWrite` | `int` | Признак ожидания готовности сокета к записи. † |
| `end_time` | `pg_usec_time_t` | Абсолютный срок ожидания в микросекундном представлении времени, возвращаемом PQgetCurrentTimeUSec. † |

**Тип результата LMX:** `int`.

```c
extern int PQsocketPoll ( int sock , int forRead , int forWrite , pg_usec_time_t end_time )
```

Опрос socket на чтение и/или запись с дополнительным timeout

Проверьте file descriptor на наличие данных чтения и/или записи, возможно, ожидание.
Если ни forRead, ни forWrite не установлены, немедленно верните условие timeout (без ожидания).  Верните >0, если условие выполнено, 0, если произошел timeout, -1, если произошла ошибка или прерывание.

timeout задается значением end_time, которое представляет собой число int64 микросекунд с начала эпохи Unix (то есть time_t, умноженное на 1 миллион).
timeout бесконечен, если end_time равен -1.  timeout происходит немедленно (без блокировки), если end_time равен 0 (или действительно в любое время до этого момента).

**Нативный результат:** `int`.

**Форма вызова [`PQsocketPoll`](../db.lm2#L22504):**

```lm2
db\sql\postgresql_libpq\PQsocketPoll(input_sock input_forRead input_forWrite input_end_time)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-misc.c:1285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=ru#line-1285)

Источник: [fe-misc.c:1273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-misc.c#L1273) · [libpq-fe.h:711](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L711) · [libpq-fe.h:712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L712)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsocketPoll](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_e13bce1f165db1d9"></a>
## `PQsslAttribute`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `attribute_name` | `const_char_ptr` | Имя атрибута соединения TLS для получения. † |

**Тип результата LMX:** `const_char_ptr`.

```c
extern const char * PQsslAttribute ( PGconn * conn , const char * attribute_name )
```

**Нативный результат:** `const char *`.

**Форма вызова [`PQsslAttribute`](../db.lm2#L22700):**

```lm2
db\sql\postgresql_libpq\PQsslAttribute(input_conn input_attribute_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [fe-secure-openssl.c:1703](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=ru#line-1703) · [fe-secure.c:464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-464)

Источник: [libpq-fe.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L427)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsslAttribute](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_168a90da81afb603"></a>
## `PQsslAttributeNames`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `const_char_ptr_const_ptr`.

```c
extern const char * const * PQsslAttributeNames ( PGconn * conn )
```

**Нативный результат:** `const char * const *`.

**Форма вызова [`PQsslAttributeNames`](../db.lm2#L23905):**

```lm2
db\sql\postgresql_libpq\PQsslAttributeNames(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [fe-secure-openssl.c:1676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=ru#line-1676) · [fe-secure.c:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-470)

Источник: [libpq-fe.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L428)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsslAttributeNames](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_6437f8275ec19391"></a>
## `PQsslInUse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQsslInUse ( PGconn * conn )
```

SSL информационные function

**Нативный результат:** `int`.

**Форма вызова [`PQsslInUse`](../db.lm2#L23996):**

```lm2
db\sql\postgresql_libpq\PQsslInUse(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-secure.c:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-103)

Источник: [libpq-fe.h:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L424) · [libpq-fe.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L425)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsslInUse](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_ebbc602c948bdeef"></a>
## `PQsslStruct`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `struct_name` | `const_char_ptr` | Имя реализации TLS для выбора структуры соединения конкретной реализации. † |

**Тип результата LMX:** `@`.

```c
extern void * PQsslStruct ( PGconn * conn , const char * struct_name )
```

**Нативный результат:** `void *`.

**Форма вызова [`PQsslStruct`](../db.lm2#L22864):**

```lm2
db\sql\postgresql_libpq\PQsslStruct(input_conn input_struct_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [fe-secure-openssl.c:1666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=ru#line-1666) · [fe-secure.c:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-458)

Источник: [libpq-fe.h:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L426)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsslStruct](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_9b2050117e282cc1"></a>
## `PQstatus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@const_PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `ConnStatusType`.

```c
extern ConnStatusType PQstatus ( const PGconn * conn )
```

**Нативный результат:** `ConnStatusType`.

**Фрагмент исходного примера:**

```c

/* Make a connection to the database */
conn = PQconnectdb(conninfo);

/* Check to see that the backend connection was successfully made */
if (PQstatus(conn) != CONNECTION_OK)
{
	fprintf(stderr, "%s", PQerrorMessage(conn));
	exit_nicely(conn);
}

/* Set always-secure search path, so malicious users can't take control. */
res = PQexec(conn,
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: PostgreSQL AND BSD-3-Clause (поддержка SHA1/SHA2/MD5/snprintf) AND ISC (inet_net_ntop/timingsafe_bcmp). Пример не запускался (NOT_RUN). Условия запуска: PostgreSQL и conninfo в argv либо переменных окружения PG*; по умолчанию dbname=postgres.

**Форма вызова [`PQstatus`](../db.lm2#L24162):**

```lm2
db\sql\postgresql_libpq\PQstatus(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-connect.c:7581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7581)

Источник: [libpq-fe.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L407) · [testlibpq.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq.c#L44)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQstatus](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_9c441e6a6aa680d9"></a>
## `PQtrace`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `debug_port` | `@FILE` | Файловый поток C, используемый операцией. † |

```c
extern void PQtrace ( PGconn * conn , FILE * debug_port )
```

=== в fe-trace.c ===

Включить трассировку

**Нативный результат:** `void`.

**Форма вызова [`PQtrace`](../db.lm2#L23318):**

```lm2
db\sql\postgresql_libpq\PQtrace(input_conn input_debug_port)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-trace.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-trace.c&lang=ru#line-35)

Источник: [fe-trace.c:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-trace.c#L33) · [libpq-fe.h:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L472) · [libpq-fe.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L473)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQtrace](https://www.postgresql.org/docs/18/libpq-control.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_aaca8b2eac1f832c"></a>
## `PQtransactionStatus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@const_PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `PGTransactionStatusType`.

```c
extern PGTransactionStatusType PQtransactionStatus ( const PGconn * conn )
```

**Нативный результат:** `PGTransactionStatusType`.

**Форма вызова [`PQtransactionStatus`](../db.lm2#L24171):**

```lm2
db\sql\postgresql_libpq\PQtransactionStatus(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-connect.c:7589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7589)

Источник: [libpq-fe.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L408)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQtransactionStatus](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_accd3a7c7c3ee010"></a>
## `PQtty`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@const_PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQtty ( const PGconn * conn )
```

Больше ничего не делает, но function осталась для обратной совместимости API.

**Нативный результат:** `char *`.

**Форма вызова [`PQtty`](../db.lm2#L24284):**

```lm2
db\sql\postgresql_libpq\PQtty(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-connect.c:7565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7565)

Источник: [fe-connect.c:7560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L7560) · [libpq-fe.h:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L405)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQtty](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_6336daac7f012c89"></a>
## `PQunescapeBytea`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `strtext` | `const_uchar_ptr` | Текстовое SQL-представление bytea для декодирования в исходные байты. † |
| `retbuflen` | `@size_t` | Принимает число декодированных двоичных байтов. † |

**Тип результата LMX:** `@uchar`.

```c
extern unsigned char * PQunescapeBytea ( const unsigned char * strtext , size_t * retbuflen )
```

PQunescapeBytea — преобразует строковое представление байта с нулевым завершением, strtext, в двоичное, заполняя buffer. Он возвращает pointer на buffer (или NULL в случае ошибки) и размер buffer в retbuflen. pointer впоследствии может быть использован в качестве argument function PQfreemem.

Производятся следующие преобразования:
\\ == ASCII 92 == \ == byte, значение которого = ooo (ooo — восьмеричное число) == x (x — любой символ, не соответствующий указанным выше преобразованиям)

**Нативный результат:** `unsigned char *`.

**Форма вызова [`PQunescapeBytea`](../db.lm2#L22473):**

```lm2
db\sql\postgresql_libpq\PQunescapeBytea(input_strtext input_retbuflen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-exec.c:4631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4631)

Источник: [fe-exec.c:4618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L4618) · [libpq-fe.h:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L652)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQunescapeBytea](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_b020f1a8a3c32deb"></a>
## `PQuntrace`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

```c
extern void PQuntrace ( PGconn * conn )
```

Отключить отслеживание

**Нативный результат:** `void`.

**Форма вызова [`PQuntrace`](../db.lm2#L24085):**

```lm2
db\sql\postgresql_libpq\PQuntrace(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-trace.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-trace.c&lang=ru#line-49)

Источник: [fe-trace.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-trace.c#L47) · [libpq-fe.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L474)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQuntrace](https://www.postgresql.org/docs/18/libpq-control.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_d1d4ae74e15e059b"></a>
## `PQuser`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@const_PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQuser ( const PGconn * conn )
```

**Нативный результат:** `char *`.

**Форма вызова [`PQuser`](../db.lm2#L24289):**

```lm2
db\sql\postgresql_libpq\PQuser(input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-connect.c:7486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7486)

Источник: [libpq-fe.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L400)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQuser](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_b73d4797df732f6b"></a>
## `lo_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `fd` | `int` | Дескриптор открытого большого объекта PostgreSQL в рамках соединения. † |

**Тип результата LMX:** `int`.

```c
extern int lo_close ( PGconn * conn , int fd )
```

lo_close закрывает существующий большой object.

возвращает 0 в случае успеха. Возвращает -1 в случае неудачи.

**Нативный результат:** `int`.

**Форма вызова [`lo_close`](../db.lm2#L23142):**

```lm2
db\sql\postgresql_libpq\lo_close(input_conn input_fd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-lobj.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-96)

Источник: [fe-lobj.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L88) · [libpq-fe.h:690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L690)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_5d119dfa6bd9dafe"></a>
## `lo_creat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `mode` | `int` | Флаги доступа к большому объекту, выбирающие чтение и/или запись. † |

**Тип результата LMX:** `Oid`.

```c
extern Oid lo_creat ( PGconn * conn , int mode )
```

lo_creat создать новый большой object, режим игнорируется (когда-то он использовался)

возвращает oid созданного большого object или InvalidOid в случае сбоя

**Нативный результат:** `Oid`.

**Форма вызова [`lo_creat`](../db.lm2#L23184):**

```lm2
db\sql\postgresql_libpq\lo_creat(input_conn input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-lobj.c:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-438)

Источник: [fe-lobj.c:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L429) · [libpq-fe.h:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L695)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_be672b335b628e40"></a>
## `lo_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `lobjId` | `Oid` | OID, идентифицирующий большой объект PostgreSQL. † |

**Тип результата LMX:** `Oid`.

```c
extern Oid lo_create ( PGconn * conn , Oid lobjId )
```

lo_create создает новый большой object, если lobjId не InvalidOid, он указывает OID для (попытки) создания

возвращает oid созданного большого object или InvalidOid в случае сбоя

**Нативный результат:** `Oid`.

**Форма вызова [`lo_create`](../db.lm2#L22559):**

```lm2
db\sql\postgresql_libpq\lo_create(input_conn input_lobjId)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-lobj.c:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-474)

Источник: [fe-lobj.c:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L465) · [libpq-fe.h:696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L696)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_f215e8ad605065c6"></a>
## `lo_export`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `lobjId` | `Oid` | OID, идентифицирующий большой объект PostgreSQL. † |
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `int`.

```c
extern int lo_export ( PGconn * conn , Oid lobjId , const char * filename )
```

lo_export — экспортирует (инверсию) большой object. возвращает -1 в случае сбоя, 1, если OK

**Нативный результат:** `int`.

**Форма вызова [`lo_export`](../db.lm2#L22586):**

```lm2
db\sql\postgresql_libpq\lo_export(input_conn input_lobjId input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-lobj.c:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-748)

Источник: [fe-lobj.c:742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L742) · [libpq-fe.h:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L704)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_1caf7baff5337260"></a>
## `lo_import`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `Oid`.

```c
extern Oid lo_import ( PGconn * conn , const char * filename )
```

lo_import — импортирует файл как (инверсный) большой object.

возвращает oid этого object в случае успеха, возвращает InvalidOid в случае неудачи

**Нативный результат:** `Oid`.

**Форма вызова [`lo_import`](../db.lm2#L22735):**

```lm2
db\sql\postgresql_libpq\lo_import(input_conn input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-lobj.c:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-626)

Источник: [fe-lobj.c:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L617) · [libpq-fe.h:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L702)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_6890e9f26bc40f9e"></a>
## `lo_import_with_oid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `lobjId` | `Oid` | OID, идентифицирующий большой объект PostgreSQL. † |

**Тип результата LMX:** `Oid`.

```c
extern Oid lo_import_with_oid ( PGconn * conn , const char * filename , Oid lobjId )
```

lo_import_with_oid — импортирует файл как (инверсный) большой object. можно указать большой идентификатор object.

возвращает oid этого object в случае успеха, возвращает InvalidOid в случае неудачи

**Нативный результат:** `Oid`.

**Форма вызова [`lo_import_with_oid`](../db.lm2#L22879):**

```lm2
db\sql\postgresql_libpq\lo_import_with_oid(input_conn input_filename input_lobjId)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-lobj.c:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-641)

Источник: [fe-lobj.c:631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L631) · [libpq-fe.h:703](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L703)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_be303b7b603bdd67"></a>
## `lo_lseek`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `fd` | `int` | Дескриптор открытого большого объекта PostgreSQL в рамках соединения. † |
| `offset` | `int` | Смещение в байтах для перемещения курсора большого объекта. † |
| `whence` | `int` | Точка отсчёта смещения: начало, текущая позиция или конец. † |

**Тип результата LMX:** `int`.

```c
extern int lo_lseek ( PGconn * conn , int fd , int offset , int whence )
```

lo_lseek изменить текущее местоположение чтения или записи на большом object

**Нативный результат:** `int`.

**Форма вызова [`lo_lseek`](../db.lm2#L23250):**

```lm2
db\sql\postgresql_libpq\lo_lseek(input_conn input_fd input_offset input_whence)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-lobj.c:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-344)

Источник: [fe-lobj.c:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L339) · [libpq-fe.h:693](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L693)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_cf15bec7a2e71bb0"></a>
## `lo_lseek64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `fd` | `int` | Дескриптор открытого большого объекта PostgreSQL в рамках соединения. † |
| `offset` | `int64_t` | Смещение в байтах для перемещения курсора большого объекта. † |
| `whence` | `int` | Точка отсчёта смещения: начало, текущая позиция или конец. † |

**Тип результата LMX:** `int64_t`.

```c
extern int64_t lo_lseek64 ( PGconn * conn , int fd , int64_t offset , int whence )
```

lo_lseek64 изменить текущее местоположение чтения или записи на большом object

**Нативный результат:** `int64_t`.

**Форма вызова [`lo_lseek64`](../db.lm2#L23233):**

```lm2
db\sql\postgresql_libpq\lo_lseek64(input_conn input_fd input_offset input_whence)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-lobj.c:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-385)

Источник: [fe-lobj.c:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L380) · [libpq-fe.h:694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L694)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_e564f94d327dea04"></a>
## `lo_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `lobjId` | `Oid` | OID, идентифицирующий большой объект PostgreSQL. † |
| `mode` | `int` | Флаги доступа к большому объекту, выбирающие чтение и/или запись. † |

**Тип результата LMX:** `int`.

```c
extern int lo_open ( PGconn * conn , Oid lobjId , int mode )
```

Процедуры доступа к большим object

lo_open открывает существующий большой object.

возвращает file descriptor для использования в последующих вызовах lo_*, в случае неудачи возвращает -1.

**Нативный результат:** `int`.

**Форма вызова [`lo_open`](../db.lm2#L22601):**

```lm2
db\sql\postgresql_libpq\lo_open(input_conn input_lobjId input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-lobj.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-57)

Источник: [fe-lobj.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L49) · [libpq-fe.h:688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L688) · [libpq-fe.h:689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L689)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_20788dcc76eaf198"></a>
## `lo_read`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `fd` | `int` | Дескриптор открытого большого объекта PostgreSQL в рамках соединения. † |
| `buf` | `@char` | Место записи байтов, прочитанных из большого объекта. † |
| `len` | `size_t` | Максимальное число байтов для передачи при чтении или записи большого объекта. † |

**Тип результата LMX:** `int`.

```c
extern int lo_read ( PGconn * conn , int fd , char * buf , size_t len )
```

lo_read читает len byte большого object в buf

возвращает количество прочитанных byte или -1 в случае ошибки.
CALLER должен был выделить достаточно места для хранения возвращаемого результата

**Нативный результат:** `int`.

**Форма вызова [`lo_read`](../db.lm2#L23267):**

```lm2
db\sql\postgresql_libpq\lo_read(input_conn input_fd input_buf input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-lobj.c:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-245)

Источник: [fe-lobj.c:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L236) · [libpq-fe.h:691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L691)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_41757a893ccf2860"></a>
## `lo_tell`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `fd` | `int` | Дескриптор открытого большого объекта PostgreSQL в рамках соединения. † |

**Тип результата LMX:** `int`.

```c
extern int lo_tell ( PGconn * conn , int fd )
```

lo_tell возвращает текущее местоположение поиска большого object.

**Нативный результат:** `int`.

**Форма вызова [`lo_tell`](../db.lm2#L23149):**

```lm2
db\sql\postgresql_libpq\lo_tell(input_conn input_fd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-lobj.c:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-515)

Источник: [fe-lobj.c:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L510) · [libpq-fe.h:697](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L697)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_94e9269a9d49e41e"></a>
## `lo_tell64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `fd` | `int` | Дескриптор открытого большого объекта PostgreSQL в рамках соединения. † |

**Тип результата LMX:** `int64_t`.

```c
extern int64_t lo_tell64 ( PGconn * conn , int fd )
```

lo_tell64 возвращает текущее местоположение поиска большого object.

**Нативный результат:** `int64_t`.

**Форма вызова [`lo_tell64`](../db.lm2#L23161):**

```lm2
db\sql\postgresql_libpq\lo_tell64(input_conn input_fd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-lobj.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-548)

Источник: [fe-lobj.c:543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L543) · [libpq-fe.h:698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L698)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_b63d35d389fbf0a3"></a>
## `lo_truncate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `fd` | `int` | Дескриптор открытого большого объекта PostgreSQL в рамках соединения. † |
| `len` | `size_t` | Новая длина большого объекта в байтах. † |

**Тип результата LMX:** `int`.

```c
extern int lo_truncate ( PGconn * conn , int fd , size_t len )
```

lo_truncate усекает существующий большой object до заданного размера.

возвращает 0 в случае успеха возвращает -1 в случае неудачи

**Нативный результат:** `int`.

**Форма вызова [`lo_truncate`](../db.lm2#L23306):**

```lm2
db\sql\postgresql_libpq\lo_truncate(input_conn input_fd input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-lobj.c:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-131)

Источник: [fe-lobj.c:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L123) · [libpq-fe.h:699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L699)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_4e08eab15b69b572"></a>
## `lo_truncate64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `fd` | `int` | Дескриптор открытого большого объекта PostgreSQL в рамках соединения. † |
| `len` | `int64_t` | Новая длина большого объекта в байтах. † |

**Тип результата LMX:** `int`.

```c
extern int lo_truncate64 ( PGconn * conn , int fd , int64_t len )
```

lo_truncate64 усекает существующий большой object до заданного размера.

возвращает 0 в случае успеха возвращает -1 в случае неудачи

**Нативный результат:** `int`.

**Форма вызова [`lo_truncate64`](../db.lm2#L23216):**

```lm2
db\sql\postgresql_libpq\lo_truncate64(input_conn input_fd input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-lobj.c:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-195)

Источник: [fe-lobj.c:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L187) · [libpq-fe.h:700](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L700)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_a2ba3fefd354c8f1"></a>
## `lo_unlink`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `lobjId` | `Oid` | OID, идентифицирующий большой объект PostgreSQL. † |

**Тип результата LMX:** `int`.

```c
extern int lo_unlink ( PGconn * conn , Oid lobjId )
```

lo_unlink удалить файл

**Нативный результат:** `int`.

**Форма вызова [`lo_unlink`](../db.lm2#L22571):**

```lm2
db\sql\postgresql_libpq\lo_unlink(input_conn input_lobjId)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-lobj.c:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-589)

Источник: [fe-lobj.c:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L583) · [libpq-fe.h:701](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L701)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_5ee0d41b18ff9158"></a>
## `lo_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `fd` | `int` | Дескриптор открытого большого объекта PostgreSQL в рамках соединения. † |
| `buf` | `const_char_ptr` | Исходные байты для записи в большой объект. † |
| `len` | `size_t` | Максимальное число байтов для передачи при чтении или записи большого объекта. † |

**Тип результата LMX:** `int`.

```c
extern int lo_write ( PGconn * conn , int fd , const char * buf , size_t len )
```

lo_write записать len byte buf в большой object fd

возвращает количество записанных byte или -1 в случае ошибки.

**Нативный результат:** `int`.

**Форма вызова [`lo_write`](../db.lm2#L23201):**

```lm2
db\sql\postgresql_libpq\lo_write(input_conn input_fd input_buf input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fe-lobj.c:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-295)

Источник: [fe-lobj.c:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L288) · [libpq-fe.h:692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L692)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_b00b64568a124534"></a>
## `pg_char_to_encoding`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `name` | `const_char_ptr` | Имя кодировки для преобразования в идентификатор кодировки PostgreSQL. † |

**Тип результата LMX:** `int`.

```c
extern int pg_char_to_encoding ( const char * name )
```

=== в encnames.c ===

Поиск кодировки по имени кодировки

Возвращает кодировку ID или -1, если она не распознана.

**Нативный результат:** `int`.

**Форма вызова [`pg_char_to_encoding`](../db.lm2#L22294):**

```lm2
db\sql\postgresql_libpq\pg_char_to_encoding(input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [encnames.c:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Fcommon%2Fencnames.c&lang=ru#line-552)

Источник: [encnames.c:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/common/encnames.c#L546) · [libpq-fe.h:819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L819) · [libpq-fe.h:821](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L821)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_8efc0e1eb3dfa629"></a>
## `pg_encoding_to_char`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoding` | `int` | Идентификатор кодировки PostgreSQL для трактовки текста. † |

**Тип результата LMX:** `const_char_ptr`.

```c
extern const char * pg_encoding_to_char ( int encoding )
```

**Нативный результат:** `const char *`.

**Форма вызова [`pg_encoding_to_char`](../db.lm2#L22367):**

```lm2
db\sql\postgresql_libpq\pg_encoding_to_char(input_encoding)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [encnames.c:590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Fcommon%2Fencnames.c&lang=ru#line-590)

Источник: [libpq-fe.h:822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L822)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_3db551cead9666fa"></a>
## `pg_valid_server_encoding_id`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoding` | `int` | Идентификатор кодировки PostgreSQL для трактовки текста. † |

**Тип результата LMX:** `int`.

```c
extern int pg_valid_server_encoding_id ( int encoding )
```

**Нативный результат:** `int`.

**Форма вызова [`pg_valid_server_encoding_id`](../db.lm2#L22358):**

```lm2
db\sql\postgresql_libpq\pg_valid_server_encoding_id(input_encoding)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [encnames.c:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Fcommon%2Fencnames.c&lang=ru#line-516)

Источник: [libpq-fe.h:823](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L823)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)
