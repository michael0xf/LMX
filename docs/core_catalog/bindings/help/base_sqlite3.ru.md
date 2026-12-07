# base:sqlite3 — справка по методам

Закреплённая версия исходников: `3.54.1`. Лицензия: Общественное достояние.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_26bc3456e01e54cb"></a>
## `sqlite3_activate_cerod`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zPassPhrase` | `const_char_ptr` | Фраза активации |

```c
SQLITE_API void sqlite3_activate_cerod ( const char * zPassPhrase )
```

* Укажите ключ активации для базы данных CEROD. Если * не активировано, ни одна из процедур CEROD не будет работать.

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_activate_cerod`](../db.lm2#L24776):**

```lm2
db\sql\sqlite3\activate_cerod(input_zPassPhrase)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:6831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6831) · [sqlite3.h:6835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6835) · [sqlite3.c:7157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L7157)


<a id="method-capi_e1cc24bef5c63f33"></a>
## `sqlite3_aggregate_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_context` | Контекст выполнения SQL-функции приложения, используемый для её результата, состояния агрегирования и связанных пользовательских данных. |
| `nBytes` | `int` | — |

**Тип результата LMX:** `@`.

```c
SQLITE_API void * sqlite3_aggregate_context ( sqlite3_context * , int nBytes )
```

* CAPI3REF: Получение context агрегатной function * METHOD: sqlite3_context * * Реализации агрегатных function SQL используют эту * процедуру для выделения memory для хранения своего состояния. * * ^При первом вызове подпрограммы sqlite3_aggregate_context(C,N) * для конкретной агрегатной function SQLite выделяет * N byte memory, обнуляет эту memory и возвращает * pointer на новую memory. ^При втором и последующих вызовах * sqlite3_aggregate_context() для одного и того же instance агрегатной function * возвращается один и тот же buffer. Sqlite3_aggregate_context() обычно * вызывается один раз при каждом вызове callback xStep, а затем один * последний раз при вызове callback xFinal. ^(Если ни одна строка не соответствует * агрегатному запросу, callback xStep() реализации агрегатной function * никогда не вызывается, а xFinal() вызывается ровно один раз. * В этих случаях sqlite3_aggregate_context() может быть вызван * в первый раз из xFinal().)^ * * ^The Подпрограмма sqlite3_aggregate_context(C,N) возвращает pointer NULL * при первом вызове, если N меньше или равно нулю или если * произошла ошибка выделения memory. * * ^(Объем пространства, выделенного sqlite3_aggregate_context(C,N) * определяется parameter N при первом успешном вызове. Изменение * значения N при любом последующем вызове sqlite3_aggregate_context() внутри * того же instance агрегатной function не приведет к изменению размера * выделения memory.)^ В callback xFinal принято устанавливать * N=0 в вызовах sqlite3_aggregate_context(C,N), чтобы * не происходило бессмысленного выделения memory. * * ^SQLite автоматически освобождает memory, выделенную * sqlite3_aggregate_context(), когда агрегатный запрос завершается. * * Первый parameter должен быть копией * [sqlite3_context | SQL function context], который является первым parameter * процедуры callback xStep или xFinal, реализующей агрегатную * function. * * Эта подпрограмма должна вызываться из того же thread, * в котором выполняется агрегатная function SQL.

* Выделение или возврат совокупного context для пользовательской function.  новый
* context выделяется при первом вызове.  Последующие вызовы возвращают
* тот же context, который был возвращен при предыдущих вызовах.

**Нативный результат:** `void *`.

**Форма вызова [`sqlite3_aggregate_context`](../db.lm2#L26694):**

```lm2
db\sql\sqlite3\aggregate_context(input_arg1 input_nBytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:94454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94454) · [sqlite3.h:6260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6260) · [sqlite3.h:6303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6303) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_56b29468625ce303"></a>
## `sqlite3_aggregate_count`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_context` | Контекст выполнения SQL-функции приложения, используемый для её результата, состояния агрегирования и связанных пользовательских данных. |

**Тип результата LMX:** `int`.

```c
SQLITE_API SQLITE_DEPRECATED int sqlite3_aggregate_count ( sqlite3_context * )
```

* CAPI3REF: Устаревшие function * устарели * * Эти function [устарели]. Для обеспечения * обратной совместимости со старым кодом эти function продолжают * поддерживаться. Однако новым приложениям следует * избегать использования этих function. Чтобы побудить программистов избегать * этих function, мы не будем объяснять, что они делают.

* Возвращает количество раз, когда выполнялась function Step агрегата.
* Позвонил.
*
* Эта function устарела.  Не используйте его для нового кода.  Это
* предоставляем только во избежание нарушения устаревшего кода.  Новая агрегатная function
* реализации должны сохранять свои собственные счетчики в пределах своего агрегата
* context.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_aggregate_count`](../db.lm2#L29101):**

```lm2
db\sql\sqlite3\aggregate_count(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:94559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94559) · [sqlite3.h:6041](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6041) · [sqlite3.h:6052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6052) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_c30f9febd05f0729"></a>
## `sqlite3_auto_extension`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `xEntryPoint` | `sqlite3_auto_extension_xEntryPoint_callback` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_auto_extension ( void ( * xEntryPoint ) ( void ) )
```

* CAPI3REF: автоматическая загрузка статически связанных расширений * * ^Этот интерфейс вызывает вызов function xEntryPoint() для * каждого нового [соединения с базой данных], которое создается. Идея здесь в том, что * xEntryPoint() является точкой входа для статически связанного [расширения SQLite] *, которое должно автоматически загружаться во все новые подключения к базе данных. * * ^(Хотя прототип function показывает, что xEntryPoint() не принимает * никаких argument и возвращает void, SQLite вызывает xEntryPoint() с тремя * argument и ожидает integer результат, как если бы signature точки входа * была следующей: * * * int xEntryPoint( * sqlite3 *db, * char **pzErrMsg, * const struct sqlite3_api_routines *pThunk * ); * )^ * * Если подпрограмма xEntryPoint обнаруживает ошибку, она должна указать *pzErrMsg * на соответствующее сообщение об ошибке (полученное из [sqlite3_mprintf()]) * и вернуть соответствующий [error code] ^SQLite гарантирует, что *pzErrMsg *. является NULL перед вызовом xEntryPoint(). ^SQLite вызовет * [sqlite3_free()] для *pzErrMsg после возврата xEntryPoint(). ^ Если какой-либо * xEntryPoint() возвращает ошибку, [sqlite3_open()], [sqlite3_open16()], * or] Вызов [sqlite3_open_v2()], вызвавший xEntryPoint(), завершится неудачно. * * ^Вызов sqlite3_auto_extension(X) с точкой входа X, которая уже * находится в списке автоматических расширений, является безобидным бездействием. ^Никакая точка входа * не будет вызываться более одного раза для каждого открытого соединения с базой данных. * * См. также: [sqlite3_reset_auto_extension()] * и [sqlite3_cancel_auto_extension()]

* Зарегистрируйте статически связанное расширение, которое автоматически
* загружается при каждом новом подключении к базе данных.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_auto_extension`](../db.lm2#L29748):**

```lm2
db\sql\sqlite3\auto_extension(input_xEntryPoint)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:144508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L144508) · [sqlite3.h:7657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7657) · [sqlite3.h:7693](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7693)


<a id="method-capi_7a0bd18455d85d0d"></a>
## `sqlite3_autovacuum_pages`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |
| `arg2` | `sqlite3_autovacuum_pages_arg2_callback` | — |
| `arg3` | `@` | — |
| `arg4` | `sqlite3_autovacuum_pages_arg4_callback` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_autovacuum_pages ( sqlite3 * db , unsigned int ( * ) ( void * , const char * , unsigned int , unsigned int , unsigned int ) , void * , void ( * ) ( void * ) )
```

* CAPI3REF: callback суммы сжатия автоочистки * METHOD: sqlite3 * * ^Интерфейс sqlite3_autovacuum_pages(D,C,P,X) регистрирует callback * C, которая вызывается перед каждой автоматической очисткой * файла базы данных. ^callback передается копия общего pointer данных (P), * имя схемы подключенной базы данных, которая автоматически очищается, * размер файла базы данных в страницах, количество свободных страниц * и количество byte на странице соответственно. callback должен * возвращать количество свободных страниц, которые должны быть удалены при * автоочистке. ^Если callback возвращает ноль, автоочистка не происходит. * ^Если return value больше или равно количеству * свободных страниц, происходит полная автоочистка. * * ^Если существует несколько файлов базы данных с кодом ATTACH, которые * изменяются в рамках фиксации транзакции, то callback автоочистки страниц * вызывается отдельно для каждого файла. * * callback не является реентерабельным. callback * не должна пытаться вызвать какой-либо другой интерфейс SQLite. В противном случае могут произойти плохие * вещи, включая ошибки сегментации и повреждение * файлов базы данных. callback должна быть простой function, которая * выполняет некоторые арифметические действия над входными parameter и возвращает результат. * * ^parameter X для sqlite3_autovacuum_pages(D,C,P,X) является необязательным * деструктором для parameter P. ^Если X не NULL, то X(P) * вызывается всякий раз, когда закрывается соединение с базой данных или когда callback * перезаписывается другим вызовом sqlite3_autovacuum_pages(). * * ^Для каждого подключения к базе данных предусмотрен только один callback страниц автоочистки. * ^Каждый вызов интерфейса sqlite3_autovacuum_pages() отменяет все * предыдущие вызовы для этого соединения с базой данных. ^Если argument callback * (C) для sqlite3_autovacuum_pages(D,C,P,X) является pointer NULL, * тогда callback шагов автоочистки отменяется. return value * из sqlite3_autovacuum_pages() обычно равно SQLITE_OK, но может * быть другим error code, если что-то пойдет не так. Текущая * реализация будет возвращать только SQLITE_OK или SQLITE_MISUSE, но другие * коды возврата могут быть добавлены в будущих выпусках. * * Если callback автоочистки страниц не указан (обычный случай) или * для callback указан pointer NULL, * тогда по умолчанию выполняется очистка всех свободных страниц. Другими словами, поведение по умолчанию такое же, как если бы callback * была примерно такой: * * * unsigned int demonstration_autovac_pages_callback( * void *pClientData, * const char *zSchema, * unsigned int nDbPage, * unsigned int nFreePage, * unsigned int nBytePerPage * ){ * return nFreePage; * } *

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_autovacuum_pages`](../db.lm2#L27457):**

```lm2
db\sql\sqlite3\autovacuum_pages(input_db input_arg2 input_arg3 input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:7214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7214) · [sqlite3.h:7272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7272) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_848f9f2442847981"></a>
## `sqlite3_backup_finish`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@sqlite3_backup` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_backup_finish ( sqlite3_backup * p )
```

* Освободите все ресурсы, связанные с handle sqlite3_backup*.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_backup_finish`](../db.lm2#L29019):**

```lm2
db\sql\sqlite3\backup_finish(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:84983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L84983) · [sqlite3.h:9843](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9843)


<a id="method-capi_47dbd8a055218cee"></a>
## `sqlite3_backup_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pDest` | `@sqlite3` | Handle целевой database |
| `zDestName` | `const_char_ptr` | Имя целевой database |
| `pSource` | `@sqlite3` | Handle исходной database |
| `zSourceName` | `const_char_ptr` | Имя исходной database |

**Тип результата LMX:** `@sqlite3_backup`.

```c
SQLITE_API sqlite3_backup * sqlite3_backup_init ( sqlite3 * pDest , const char * zDestName , sqlite3 * pSource , const char * zSourceName )
```

* CAPI3REF: онлайн-резервное копирование API. * * Резервная копия API копирует содержимое одной базы данных в другую. * Это полезно либо для создания резервных копий баз данных, либо для * копирования баз данных в memory в постоянные файлы или из них. * * См. также: [Использование SQLite Online Backup API] * * ^SQLite сохраняет открытой транзакцию записи в целевом файле базы данных * на время операции резервного копирования. * ^Исходная база данных заблокирована для чтения только во время чтения; * он не заблокирован постоянно на протяжении всей операции резервного копирования. * ^Таким образом, резервное копирование может выполняться для активной исходной базы данных, * не препятствуя другим соединениям с базой данных * читать или записывать в исходную базу данных во время резервного копирования. * * ^(Для выполнения операции резервного копирования: * <ol> * <li> sqlite3_backup_init()  вызывается один раз для инициализации * резервной копии, * <li> sqlite3_backup_step()  вызывается один или несколько раз для передачи * данных между двумя базами данных и, наконец, * <li> sqlite3_backup_finish()  вызывается для освобождения всех ресурсов, * связанных с операцией резервного копирования. * </ol>)^ * Каждому успешному вызову sqlite3_backup_init() должен соответствовать ровно один вызов sqlite3_backup_finish(). * * [[sqlite3_backup_init()]] sqlite3_backup_init() * * ^Arguments D и N в sqlite3_backup_init(D,N,S,M) задают соответственно * [database connection] целевой database * и её имя. * ^Имя database — "main" для основной database, "temp" для * временной database или имя, указанное после keyword AS в * statement [ATTACH] для присоединённой database. * ^argument S и M, передаваемые в * sqlite3_backup_init(D,N,S,M), идентифицируют [соединение с базой данных] * и имя базы данных-источника соответственно. * ^Источник и пункт назначения [подключения к базе данных] (parameter S и D) * должны быть разными, иначе sqlite3_backup_init(D,N,S,M) завершится с * ошибкой. * * ^Вызов sqlite3_backup_init() завершится неудачей и вернет NULL, если * уже открыта транзакция чтения или чтения-записи в * целевой базе данных. * * ^Если ошибка возникает внутри sqlite3_backup_init(D,N,S,M), то NULL * возвращается, а error code и сообщение об ошибке сохраняются в * месте назначения [соединение с базой данных] D. * ^error code и сообщение о неудачном вызове sqlite3_backup_init() * можно получить с помощью [sqlite3_errcode()], [sqlite3_errmsg()], and/или * function [sqlite3_errmsg16()]. * ^Успешный вызов sqlite3_backup_init() возвращает pointer на object * [sqlite3_backup]. * ^object [sqlite3_backup] может использоваться с function sqlite3_backup_step() и * sqlite3_backup_finish() для выполнения указанной * операции резервного копирования. * * [[sqlite3_backup_step()]] sqlite3_backup_step() * * ^function sqlite3_backup_step(B,N) скопирует до N страниц между * исходной и целевой базами данных, указанными в [sqlite3_backup] object B. * ^Если N отрицательно, копируются все оставшиеся исходные страницы. * ^Если sqlite3_backup_step(B,N) успешно копирует N страниц и осталось * еще скопировать страницы, то function возвращает [SQLITE_OK]. * ^Если sqlite3_backup_step(B,N) успешно завершает копирование всех страниц * из источника в место назначения, он возвращает [SQLITE_DONE]. * ^Если при выполнении sqlite3_backup_step(B,N) возникает ошибка, * то возвращается [error code]. ^Помимо [SQLITE_OK] и * [SQLITE_DONE], вызов sqlite3_backup_step() может вернуть [SQLITE_READONLY], * [SQLITE_NOMEM], [SQLITE_BUSY], [SQLITE_LOCKED],  или * [SQLITE_IOERR_ACCESS | SQLITE_IOERR_XXX] расширенный error code. * * ^(sqlite3_backup_step() может вернуть [SQLITE_READONLY], если * <ol> * <li>  целевая база данных была открыта read-only, или * <li> целевая база данных использует журнал упреждающей записи * и размеры целевой и исходной страниц различаются, или * <li> целевая база данных является базой данных в memory и * размеры целевой и исходной страниц различаются. * </ol>)^ * * ^Если sqlite3_backup_step() не может получить необходимую lock файловой системы, * то [sqlite3_busy_handler | function busy-handler] * вызывается (если она указана). ^ Если * обработчик занятости возвращает ненулевое значение до того, как lock становится доступной, то * [SQLITE_BUSY] возвращается вызывающей стороне. ^В этом случае вызов * sqlite3_backup_step() можно повторить позже. ^Если источник * [соединение с базой данных] * используется для записи в исходную базу данных при вызове sqlite3_backup_step() *, то [SQLITE_LOCKED] возвращается немедленно. ^ Опять же, в этом * случае вызов sqlite3_backup_step() можно повторить позже. ^(Если возвращается * [SQLITE_IOERR_ACCESS | SQLITE_IOERR_XXX], [SQLITE_NOMEM], or * [SQLITE_READONLY], то * нет смысла повторять вызов sqlite3_backup_step(). Эти * ошибки считаются фатальными.)^ Приложение должно признать *, что операция резервного копирования не удалась, и передать handle операции резервного копирования * в sqlite3_backup_finish() для освобождения связанных ресурсов. * * ^Первый вызов sqlite3_backup_step() получает исключительную lock * файла назначения. ^Исключительная lock не снимается до тех пор, пока * не будет вызвана sqlite3_backup_finish() или не завершится операция резервного копирования * и sqlite3_backup_step() не вернет [SQLITE_DONE]. ^Каждый вызов * sqlite3_backup_step() получает [общую lock] исходной базы данных, которая * действует в течение всего времени вызова sqlite3_backup_step(). * ^Поскольку исходная база данных не блокируется между вызовами * sqlite3_backup_step(), исходная база данных может быть изменена в середине * процесса резервного копирования. ^Если исходная база данных изменена * внешним процессом или через соединение с базой данных, отличное от того, которое * используется операцией резервного копирования, то резервное копирование будет автоматически * перезапущено при следующем вызове sqlite3_backup_step(). ^Если исходная * база данных изменена с использованием того же соединения с базой данных, которое используется * при операции резервного копирования, то резервная база данных * автоматически обновляется в то же время. * * [[sqlite3_backup_finish()]] sqlite3_backup_finish() * * Когда sqlite3_backup_step() вернул [SQLITE_DONE] или когда * приложение хочет отказаться от операции резервного копирования, приложение * должно уничтожить [sqlite3_backup], передав его в sqlite3_backup_finish(). * ^Интерфейсы sqlite3_backup_finish() освобождают все * ресурсы, связанные с object [sqlite3_backup]. * ^Если sqlite3_backup_step() еще не вернул [SQLITE_DONE], то любая * активная транзакция записи в целевой базе данных откатывается. * object [sqlite3_backup] недействителен * и не может использоваться после вызова sqlite3_backup_finish(). * * ^Значение, возвращаемое sqlite3_backup_finish, равно [SQLITE_OK], если * sqlite3_backup_step() не произошло ошибок, независимо от того, * sqlite3_backup_step() завершена или нет. * ^Если во время любого предыдущего * sqlite3_backup_step() вызова того же object [sqlite3_backup] возникла ситуация нехватки memory или ошибка IO, то * sqlite3_backup_finish() возвращает соответствующий [error code]. * * ^Возврат [SQLITE_BUSY] или [SQLITE_LOCKED] из sqlite3_backup_step() * не является постоянной ошибкой и не влияет на return value * sqlite3_backup_finish(). * * [[sqlite3_backup_remaining()]] [[sqlite3_backup_pagecount()]] * sqlite3_backup_remaining()  и sqlite3_backup_pagecount() * * ^Процедура sqlite3_backup_remaining() возвращает количество страниц, * которые еще необходимо сохранить в резервной копии. вывод самого последнего sqlite3_backup_step(). * ^Процедура sqlite3_backup_pagecount() возвращает общее количество страниц * в исходной базе данных по завершении самого последнего * sqlite3_backup_step(). * ^(Значения, возвращаемые этими function, обновляются только с помощью * sqlite3_backup_step(). Если исходная база данных изменена таким образом, что * меняет размер исходной базы данных или количество оставшихся страниц, * эти изменения не отражаются в выводе sqlite3_backup_pagecount() * и sqlite3_backup_remaining() до следующего * sqlite3_backup_step().)^ * * Параллельное использование базы данных handle * * ^Источник [соединение с базой данных] может использоваться приложением для других * целей во время операции резервного копирования. или инициализируется. * ^Если SQLite скомпилирован и настроен для поддержки потоковобезопасных * соединений с базой данных, то соединение с исходной базой данных может использоваться * одновременно из других thread. * * Однако приложение должно гарантировать, что назначение * [соединение с базой данных] не будет передано какому-либо другому API (любым thread) после * sqlite3_backup_init() и до соответствующего вызова * sqlite3_backup_finish(). SQLite в настоящее время не проверяет *, обращается ли приложение к месту назначения [подключение к базе данных] * и поэтому error code не сообщается, но операции, тем не менее, могут работать неправильно *. Использование соединения с целевой базой данных во время * резервного копирования также может привести к взаимоблокировке mutex. * * При работе в [режиме общего cache] приложение должно * гарантировать, что общий cache, используемый целевой базой данных *, не будет доступен во время резервного копирования. На практике это означает, * что приложение должно гарантировать, что к файлу диска, на котором * создается резервная копия, не будет доступа ни для одного соединения внутри процесса, * а не только для конкретного соединения, которое было передано в sqlite3_backup_init(). * * Сам object [sqlite3_backup] частично потокобезопасен. Несколько * thread могут безопасно выполнять несколько одновременных вызовов sqlite3_backup_step(). * Однако API sqlite3_backup_remaining() и sqlite3_backup_pagecount() *, строго говоря, не являются потокобезопасными. Если они вызываются * в то же время, когда другой thread вызывает sqlite3_backup_step(), * возможно, что они возвращают недопустимые значения. * * Альтернативы использованию резервной копии API * * Другие методы безопасного создания согласованной резервной копии базы данных SQLite * включают: * * <ul> * <li> The [VACUUM INTO] command. * <li> Утилита [sqlite3_rsync]. * </ul>

**Нативный результат:** `sqlite3_backup *`.

**Форма вызова [`sqlite3_backup_init`](../db.lm2#L26270):**

```lm2
db\sql\sqlite3\backup_init(input_pDest input_zDestName input_pSource input_zSourceName)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:9640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9640) · [sqlite3.h:9836](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9836) · [sqlite3.c:10158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L10158) · [sqlite3.c:10160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L10160) · [sqlite3.c:10159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L10159) · [sqlite3.c:10161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L10161)


<a id="method-capi_634eb57b6bb82d58"></a>
## `sqlite3_backup_pagecount`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@sqlite3_backup` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_backup_pagecount ( sqlite3_backup * p )
```

* Возвращает общее количество страниц в исходной базе данных на момент * самого последнего вызова sqlite3_backup_step().

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_backup_pagecount`](../db.lm2#L29025):**

```lm2
db\sql\sqlite3\backup_pagecount(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:85052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L85052) · [sqlite3.h:9845](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9845)


<a id="method-capi_8e71cdc34bef7cba"></a>
## `sqlite3_backup_remaining`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@sqlite3_backup` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_backup_remaining ( sqlite3_backup * p )
```

* Возвращает количество страниц, подлежащих резервному копированию, на момент последнего * вызова sqlite3_backup_step().

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_backup_remaining`](../db.lm2#L29031):**

```lm2
db\sql\sqlite3\backup_remaining(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:85038](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L85038) · [sqlite3.h:9844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9844)


<a id="method-capi_2b921eceea567b06"></a>
## `sqlite3_backup_step`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@sqlite3_backup` | — |
| `nPage` | `int` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_backup_step ( sqlite3_backup * p , int nPage )
```

* Скопируйте страницы nPage из исходного b-дерева в место назначения.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_backup_step`](../db.lm2#L25291):**

```lm2
db\sql\sqlite3\backup_step(input_p input_nPage)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:84710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L84710) · [sqlite3.h:9842](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9842)


<a id="method-capi_4b88e6185656bda2"></a>
## `sqlite3_bind_blob`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |
| `arg2` | `int` | — |
| `arg3` | `const_void_ptr` | — |
| `n` | `int` | — |
| `arg5` | `sqlite3_bind_blob_arg5_callback` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_bind_blob ( sqlite3_stmt * , int , const void * , int n , void ( * ) ( void * ) )
```

* CAPI3REF: binding значений к подготовленным операторам * KEYWORDS: {parameter хоста} {parameter хоста} {имя parameter хоста} * KEYWORDS: {parameter SQL} {parameter SQL} {binding parameter} * METHOD: sqlite3_stmt * * ^(В Для ввода текста оператора SQL в [sqlite3_prepare_v2()] и его варианты * литералы могут быть заменены [parameter], который соответствует одному из следующих * шаблонов: * * <ul> * <li>  * <li>? ?NNN * <li> :VVV * <li> @VVV * <li> $VVV * </ul> * * В приведенных выше шаблонах NNN представляет собой integer литерал *, а VVV представляет собой буквенно-цифровой идентификатор.)^ ^Значения этих * parameter (также называемых "host parameter names" или "SQL parameters") * можно установить с помощью определенных здесь процедур sqlite3_bind_*(). * * ^Первый argument подпрограммы sqlite3_bind_*() всегда * является pointer на object [sqlite3_stmt], возвращаемый из * [sqlite3_prepare_v2()] или его вариантов. * * ^Второй argument — это index устанавливаемого parameter SQL. * ^Крайний левый parameter SQL имеет index 1. ^Если parameter с одним и тем же именем * SQL используется более одного раза, второе и последующие * вхождения имеют тот же index, что и первое вхождение. * ^index именованных parameter можно найти с помощью * [sqlite3_bind_parameter_index()] API , если необходимо. ^index * для parameter "?NNN" соответствует значению NNN. * ^Значение NNN должно находиться между 1 и parameter [sqlite3_limit()] * [SQLITE_LIMIT_VARIABLE_NUMBER] (значение по умолчанию: 32766). * * ^Третий argument — это значение, которое необходимо привязать к parameter. * ^Если третий parameter sqlite3_bind_text() или sqlite3_bind_text16() * или sqlite3_bind_blob() является pointer NULL, то четвертый parameter * игнорируется, и конечный результат тот же, что и sqlite3_bind_null(). * ^Если третий parameter sqlite3_bind_text() не NULL, то * это должен быть pointer на правильно сформированный текст UTF8. * ^Если третий parameter sqlite3_bind_text16() не NULL, то * это должен быть pointer на правильно сформированный текст UTF16. * ^Если третий parameter sqlite3_bind_text64() не NULL, то * он должен быть pointer на правильно сформированную string Юникода, которая имеет * либо UTF8, если шестой parameter равен SQLITE_UTF8, либо SQLITE_UTF8_ZT, * или UTF16 в противном случае. * * [[правила определения byte order]] ^byte order * входного текста UTF16 определяется меткой byte order (BOM, U+FEFF) *, находящейся в первом символе, который удаляется, или при отсутствии BOM * byte order является собственным byte order хоста * машины для sqlite3_bind_text16() или byte order, указанный в * 6-м parameter для sqlite3_bind_text64().)^ * ^Если входной текст UTF16 содержит недопустимые * символы Юникода, то SQLite может заменить эти недопустимые символы * на символ замены Юникода: U+FFFD. * * ^(В тех программах, которые имеют четвертый argument, его значением является * количество byte в parameter. Для ясности: значением является * количество <u>bytes</u> в значении, а не количество символов.)^ * ^Если четвертый parameter sqlite3_bind_text() или sqlite3_bind_text16() * отрицательен, то длина string — это * количество byte до первого нулевого терминатора. * Если четвертый parameter sqlite3_bind_blob() отрицательный, * поведение не определено. * Если для sqlite3_bind_text() * или sqlite3_bind_text16() или sqlite3_bind_text64() предоставлен неотрицательный четвертый parameter, то * этот parameter должен быть offset byte *, где будет стоять терминатор NUL, если предположить, что string завершена NUL *. Если какие-либо символы NUL встречаются со offset byte, меньшим * значения четвертого parameter, то результирующее строковое значение * будет содержать встроенные NUL. Результат выражений, включающих string * со встроенными NUL, не определен. * * ^Пятый argument интерфейса BLOB и binding string управляет * или указывает lifetime object, на который ссылается третий parameter. * Существуют следующие три parameter: * ^ (1) Можно передать деструктор для удаления BLOB или string после завершения работы SQLite. ^Он вызывается для удаления BLOB или string, даже * если вызов binding API завершается неудачно, за исключением того, что деструктор не вызывается, * если третий parameter является pointer NULL или четвертый parameter отрицательный. * ^ (2) Можно передать специальную константу [SQLITE_STATIC], чтобы указать, * что приложение продолжает отвечать за удаление object. ^В этом * случае object и предоставленный pointer на него должны оставаться действительными до тех пор, пока * либо подготовленный оператор не будет финализирован, либо тот же parameter SQL * не будет привязан к чему-то другому, в зависимости от того, что произойдет раньше. * ^ (3) Константу [SQLITE_TRANSIENT] можно передать, чтобы указать, что * object должен быть скопирован перед возвратом из sqlite3_bind_*(). ^object * и pointer на него должны оставаться действительными до этого момента. ^SQLite затем * будет управлять lifetime своей частной копии. * * ^Шестой argument (argument E) * для sqlite3_bind_text64(S,K,Z,N,D,E) должен быть одним из * [SQLITE_UTF8], [SQLITE_UTF8_ZT], [SQLITE_UTF16], [SQLITE_UTF16BE], * или [SQLITE_UTF16LE], чтобы указать кодировку текста * в третьем parameter, Z. Специальное значение [SQLITE_UTF8_ZT] означает, что строковый argument * является одновременно UTF-8 encoded и имеет нулевой конец. Другими словами, SQLITE_UTF8_ZT означает, что array Z выделен для хранения не менее * N+1 byte и что byte Z[N] равен нулю. Если * argument E для sqlite3_bind_text64(S,K,Z,N,D,E) не является одним из * допустимых значений, показанных выше, или если кодировка текста отличается * от кодировки, указанной шестым parameter, то поведение * не определено. * * ^Программа sqlite3_bind_zeroblob() связывает BLOB длины N, * заполненный нулями. ^ Нулевой object использует фиксированный объем memory * (просто integer для хранения его размера) во время обработки. * Zeroblobs предназначены для использования в качестве заполнителей для BLOB-object, * содержимое которых позже записывается с использованием * [sqlite3_blob_open | процедуры инкрементного ввода-вывода BLOB]. * ^Отрицательное значение для нулевого object приводит к нулевой длине BLOB. * * ^Подпрограмма sqlite3_bind_pointer(S,I,P,T,D) приводит к тому, что I-й parameter в * [prepared оператор] S имеет значение SQL, равное NULL, но также * связан с pointer P type T. ^D является либо pointer NULL, либо * pointer на function-деструктор для P. ^SQLite вызовет * деструктор D с одним argument P, когда он завершится с использованием * P, даже если вызов sqlite3_bind_pointer() завершится неудачей. Из-за особенностей * исторического дизайна результаты не определены, если D равно * SQLITE_TRANSIENT. parameter T должен быть статической string, * желательно строковым литералом. Подпрограмма sqlite3_bind_pointer() является * частью [интерфейса передачи pointer], добавленного для SQLite 3.20.0. * * ^Если какая-либо из подпрограмм sqlite3_bind_*() вызывается с pointer NULL * для [подготовленного оператора] или с подготовленным оператором, для которого * [sqlite3_step()] был вызван совсем недавно, чем [sqlite3_reset()], * тогда вызов вернет [SQLITE_MISUSE]. Если какой-либо подпрограмме sqlite3_bind_() * передается [подготовленный оператор], * который был финализирован, результат * не определен и, вероятно, вреден. * * ^binding не очищаются процедурой [sqlite3_reset()]. * ^Непривязанные parameter интерпретируются как NULL. * * ^Процедуры sqlite3_bind_* возвращают [SQLITE_OK] в случае успеха или * [error code], если что-то пойдет не так. * ^[SQLITE_TOOBIG] может быть возвращено, если размер string или BLOB * превышает ограничения, установленные [sqlite3_limit]([SQLITE_LIMIT_LENGTH]) or * [SQLITE_MAX_LENGTH]. * ^[SQLITE_RANGE] возвращается, если index parameter * выходит за пределы допустимого диапазона. ^[SQLITE_NOMEM] возвращается в случае сбоя malloc(). * * См. также: [sqlite3_bind_parameter_count()], * [sqlite3_bind_parameter_name()],  и [sqlite3_bind_parameter_index()].

* Привяжите значение большого двоичного объекта к переменной оператора SQL.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_bind_blob`](../db.lm2#L28052):**

```lm2
db\sql\sqlite3\bind_blob(input_arg1 input_arg2 input_arg3 input_n input_arg5)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:95068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95068) · [sqlite3.h:4911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4911) · [sqlite3.h:5058](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5058) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_2a6bd9ac6654fef6"></a>
## `sqlite3_bind_blob64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |
| `arg2` | `int` | — |
| `arg3` | `const_void_ptr` | — |
| `arg4` | `sqlite3_uint64` | — |
| `arg5` | `sqlite3_bind_blob64_arg5_callback` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_bind_blob64 ( sqlite3_stmt * , int , const void * , sqlite3_uint64 , void ( * ) ( void * ) )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_bind_blob64`](../db.lm2#L28090):**

```lm2
db\sql\sqlite3\bind_blob64(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:5059](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5059) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_5fceffb6a8c90c8d"></a>
## `sqlite3_bind_double`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |
| `arg2` | `int` | — |
| `arg3` | `double` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_bind_double ( sqlite3_stmt * , int , double )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_bind_double`](../db.lm2#L28105):**

```lm2
db\sql\sqlite3\bind_double(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:5061](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5061) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_de6428445d4f8c48"></a>
## `sqlite3_bind_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |
| `arg2` | `int` | — |
| `arg3` | `int` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_bind_int ( sqlite3_stmt * , int , int )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_bind_int`](../db.lm2#L28120):**

```lm2
db\sql\sqlite3\bind_int(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:5062](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5062) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_3dd3e1520f137066"></a>
## `sqlite3_bind_int64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |
| `arg2` | `int` | — |
| `arg3` | `sqlite3_int64` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_bind_int64 ( sqlite3_stmt * , int , sqlite3_int64 )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_bind_int64`](../db.lm2#L28288):**

```lm2
db\sql\sqlite3\bind_int64(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:5063](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5063) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_fa82b371cd451190"></a>
## `sqlite3_bind_null`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |
| `arg2` | `int` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_bind_null ( sqlite3_stmt * , int )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_bind_null`](../db.lm2#L27871):**

```lm2
db\sql\sqlite3\bind_null(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:5064](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5064) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_579dfd6c2576c7ba"></a>
## `sqlite3_bind_parameter_count`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_bind_parameter_count ( sqlite3_stmt * )
```

* CAPI3REF: Количество parameter SQL * METHOD: sqlite3_stmt * * ^Эта процедура может использоваться для определения количества [parameter SQL] * в [подготовленном операторе]. parameter SQL — это token * формы "?", "?NNN", ":AAA", "$AAA",  или "@AAA", которые служат * заполнителями для значений [sqlite3_bind_blob | привязано] * к parameter позже. * * ^(Эта процедура фактически возвращает index самого большого (самого правого) * parameter. Для всех форм, кроме ?NNN, это будет соответствовать * количеству уникальных parameter. Если используются parameter формы ?NNN, * в списке могут быть пробелы.)^ * * См. также: [sqlite3_bind_blob|sqlite3_bind()], * [sqlite3_bind_parameter_name()], and * [sqlite3_bind_parameter_index()].

* Возвращает количество подстановочных знаков, к которым потенциально можно привязать.
* Эта процедура добавлена ​​для поддержки DBD::SQLite.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_bind_parameter_count`](../db.lm2#L29338):**

```lm2
db\sql\sqlite3\bind_parameter_count(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:95280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95280) · [sqlite3.h:5074](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5074) · [sqlite3.h:5093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5093) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_23a68b4083209536"></a>
## `sqlite3_bind_parameter_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |
| `zName` | `const_char_ptr` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_bind_parameter_index ( sqlite3_stmt * , const char * zName )
```

* CAPI3REF: index parameter с заданным именем * METHOD: sqlite3_stmt * * ^Возвращает index parameter SQL с учетом его имени. ^Возвращённое * значение index подходит для использования в качестве второго * parameter для [sqlite3_bind_blob|sqlite3_bind()]. ^Нулевой * возвращается, если соответствующий parameter не найден. ^Имя parameter * должно быть указано в UTF-8 , даже если исходный оператор * был подготовлен из UTF-16 text с использованием [sqlite3_prepare16_v2()] или * [sqlite3_prepare16_v3()]. * * См. также: [sqlite3_bind_blob|sqlite3_bind()], * [sqlite3_bind_parameter_count()],  и *[sqlite3_bind_parameter_name()].

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_bind_parameter_index`](../db.lm2#L27742):**

```lm2
db\sql\sqlite3\bind_parameter_index(input_arg1 input_zName)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:5123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5123) · [sqlite3.h:5139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5139) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_ed30168210232fa0"></a>
## `sqlite3_bind_parameter_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |
| `arg2` | `int` | — |

**Тип результата LMX:** `const_char_ptr`.

```c
SQLITE_API const char * sqlite3_bind_parameter_name ( sqlite3_stmt * , int )
```

* CAPI3REF: Имя parameter хоста * METHOD: sqlite3_stmt * * ^Интерфейс sqlite3_bind_parameter_name(P,N) возвращает * имя N-го [parameter SQL] в [подготовленном операторе] P. * ^(SQL parameter формы "?NNN" или ":AAA" или "@AAA" или "$AAA" * имеют имя, представляющее собой string "?NNN" или ":AAA" или "@AAA" или "$AAA" * соответственно. * Другими словами, начальный ":" или "$" или "@" или "?" * включается как часть имени.)^ * ^parameter формы "?" без следующего integer не имеют имени * и называются "nameless" или "anonymous parameters". * * ^Первый parameter хоста имеет index 1, а не 0. * * ^Если значение N выходит за пределы допустимого диапазона или N-й parameter * безымянный, то возвращается NULL. ^Возвращаемая string * всегда имеет кодировку UTF-8 , даже если именованный parameter * изначально указан как UTF-16 in [sqlite3_prepare16()], * [sqlite3_prepare16_v2()], or [sqlite3_prepare16_v3()]. * * См. также: [sqlite3_bind_blob|sqlite3_bind()], * [sqlite3_bind_parameter_count()],  и *[sqlite3_bind_parameter_index()].

* Возвращает имя parameter с подстановочным знаком.  Верните NULL, если index
* находится за пределами диапазона или подстановочный знак не имеет имени.
*
* Результат всегда UTF-8..

**Нативный результат:** `const char *`.

**Форма вызова [`sqlite3_bind_parameter_name`](../db.lm2#L27786):**

```lm2
db\sql\sqlite3\bind_parameter_name(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:95289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95289) · [sqlite3.h:5095](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5095) · [sqlite3.h:5121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5121) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_5ef09556ab33e07e"></a>
## `sqlite3_bind_pointer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |
| `arg2` | `int` | — |
| `arg3` | `@` | — |
| `arg4` | `const_char_ptr` | — |
| `arg5` | `sqlite3_bind_pointer_arg5_callback` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_bind_pointer ( sqlite3_stmt * , int , void * , const char * , void ( * ) ( void * ) )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_bind_pointer`](../db.lm2#L28209):**

```lm2
db\sql\sqlite3\bind_pointer(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:5070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5070) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_adf86a231048feef"></a>
## `sqlite3_bind_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |
| `arg2` | `int` | — |
| `arg3` | `const_char_ptr` | — |
| `arg4` | `int` | — |
| `arg5` | `sqlite3_bind_text_arg5_callback` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_bind_text ( sqlite3_stmt * , int , const char * , int , void ( * ) ( void * ) )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_bind_text`](../db.lm2#L28009):**

```lm2
db\sql\sqlite3\bind_text(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5065) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_269f6b394356755f"></a>
## `sqlite3_bind_text16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |
| `arg2` | `int` | — |
| `arg3` | `const_void_ptr` | — |
| `arg4` | `int` | — |
| `arg5` | `sqlite3_bind_text16_arg5_callback` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_bind_text16 ( sqlite3_stmt * , int , const void * , int , void ( * ) ( void * ) )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_bind_text16`](../db.lm2#L28071):**

```lm2
db\sql\sqlite3\bind_text16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:5066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5066) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_957927c1345f2728"></a>
## `sqlite3_bind_text64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |
| `arg2` | `int` | — |
| `arg3` | `const_char_ptr` | — |
| `arg4` | `sqlite3_uint64` | — |
| `arg5` | `sqlite3_bind_text64_arg5_callback` | — |
| `encoding` | `uchar` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_bind_text64 ( sqlite3_stmt * , int , const char * , sqlite3_uint64 , void ( * ) ( void * ) , unsigned char encoding )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_bind_text64`](../db.lm2#L28030):**

```lm2
db\sql\sqlite3\bind_text64(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_encoding)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:5067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5067) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_959cec1556151451"></a>
## `sqlite3_bind_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |
| `arg2` | `int` | — |
| `arg3` | `@const_sqlite3_value` | Значение SQLite с динамическим типом: целое, число с плавающей точкой, текст, BLOB либо SQL NULL. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_bind_value ( sqlite3_stmt * , int , const sqlite3_value * )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_bind_value`](../db.lm2#L28273):**

```lm2
db\sql\sqlite3\bind_value(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:5069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5069) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_69d4ddcff1e0cbd0"></a>
## `sqlite3_bind_zeroblob`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |
| `arg2` | `int` | — |
| `n` | `int` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_bind_zeroblob ( sqlite3_stmt * , int , int n )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_bind_zeroblob`](../db.lm2#L28134):**

```lm2
db\sql\sqlite3\bind_zeroblob(input_arg1 input_arg2 input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:5071](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5071) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_3efae8bf0a97287c"></a>
## `sqlite3_bind_zeroblob64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |
| `arg2` | `int` | — |
| `arg3` | `sqlite3_uint64` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_bind_zeroblob64 ( sqlite3_stmt * , int , sqlite3_uint64 )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_bind_zeroblob64`](../db.lm2#L28303):**

```lm2
db\sql\sqlite3\bind_zeroblob64(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:5072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5072) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_d1176af1cb7e4ccb"></a>
## `sqlite3_blob_bytes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_blob` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_blob_bytes ( sqlite3_blob * )
```

* CAPI3REF: Возвращает размер открытого BLOB * METHOD: sqlite3_blob * * ^Возвращает размер в byte BLOB, доступного через * успешно открытый [handle BLOB] в своем единственном argument. ^Процедуры * инкрементного ввода-вывода больших двоичных объектов могут только читать или перезаписывать * существующее содержимое больших двоичных объектов; они не могут изменить размер капли. * * Эта процедура работает только с [BLOB handle], который был создан * предыдущим успешным вызовом [sqlite3_blob_open()] и который * не был закрыт с помощью [sqlite3_blob_close()]. Передача любого другого pointer в * этой подпрограмме приводит к неопределенному и, возможно, нежелательному поведению.

* Запросить handle большого двоичного объекта для получения размера данных.
*
* field Incrblob.nByte фиксировано на время существования Incrblob.
* поэтому для доступа не требуется mutex.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_blob_bytes`](../db.lm2#L29045):**

```lm2
db\sql\sqlite3\blob_bytes(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:106335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L106335) · [sqlite3.h:8278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8278) · [sqlite3.h:8292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8292)


<a id="method-capi_6b6977c05caba9d1"></a>
## `sqlite3_blob_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_blob` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_blob_close ( sqlite3_blob * )
```

* CAPI3REF: Закрыть handle BLOB * DESTRUCTOR: sqlite3_blob * * ^Эта function закрывает открытый handle [BLOB]. ^(handle BLOB закрывается * безусловно. Даже если эта подпрограмма возвращает error code, * handle по-прежнему закрыт.)^ * * ^Если закрываемый handle большого двоичного объекта был открыт для доступа read-write, и если * база данных находится в режиме автоматической фиксации и нет других открытых handle больших двоичных объектов read-write или активных операторов записи, текущая транзакция * фиксируется. ^Если при совершении транзакции возникает ошибка, * возвращается error code и транзакция откатывается. * * Вызов этой function с argument, который не является pointer NULL или * handle открытого объекта, приводит к неопределенному поведению. ^Вызов этой подпрограммы * с null pointer (например, который был бы возвращен при неудачном вызове * [sqlite3_blob_open()]) является безвредным бездействием. ^В противном случае, если этой function * передан действительный handle открытого объекта, значения, возвращаемые function * sqlite3_errcode() и sqlite3_errmsg(), устанавливаются перед возвратом.

* Закройте handle большого двоичного объекта, созданный ранее с помощью
* sqlite3_blob_open().

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_blob_close`](../db.lm2#L29053):**

```lm2
db\sql\sqlite3\blob_close(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:106209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L106209) · [sqlite3.h:8255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8255) · [sqlite3.h:8276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8276)


<a id="method-capi_26bbe51009b5a8bb"></a>
## `sqlite3_blob_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |
| `zDb` | `const_char_ptr` | — |
| `zTable` | `const_char_ptr` | — |
| `zColumn` | `const_char_ptr` | — |
| `iRow` | `sqlite3_int64` | — |
| `flags` | `int` | — |
| `ppBlob` | `@@sqlite3_blob` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_blob_open ( sqlite3 * , const char * zDb , const char * zTable , const char * zColumn , sqlite3_int64 iRow , int flags , sqlite3_blob * * ppBlob )
```

* CAPI3REF: открыть BLOB для инкрементального ввода-вывода * METHOD: sqlite3 * CONSTRUCTOR: sqlite3_blob * * ^(Этот интерфейс открывает [BLOB handle | handle] для BLOB, расположенного * в строке iRow, столбец zColumn, таблица zTable в базе данных zDb; * другими словами, тот же BLOB, который будет выбран по: * * * SELECT zColumn FROM zDb.zTable WHERE [rowid] = iRow * )^ * * ^(parameter zDb не является имя файла, содержащего базу данных, * а скорее символическое имя базы данных. Для подключенных баз данных это * имя, которое появляется после ключевого слова AS в операторе [ATTACH]. * Имя основного файла базы данных — "main". Для таблиц TEMP * имя базы данных — "temp".)^ * * ^Если parameter flags ненулевой, то BLOB открывается для чтения * и записи. ^Если parameter flags равен нулю, BLOB открывается * для доступа read-only. * * ^(В случае успеха возвращается [SQLITE_OK] и новый [handle BLOB] сохраняется * в *ppBlob. В противном случае возвращается [error code] и, если error code * не равен SQLITE_MISUSE, *ppBlob , устанавливается значение NULL.)^ ^Это означает, что при условии * API не используется неправильно, всегда безопасно вызвать [sqlite3_blob_close()] * для *ppBlob после возврата этой function. * * Эта function завершается с ошибкой SQLITE_ERROR, если выполняется любое из следующих условий: * <ul> * <li> ^(База данных zDb не существует)^, * <li> ^(Таблица zTable не существует в базе данных zDb)^, * <li> ^(Таблица zTable представляет собой таблицу WITHOUT ROWID )^, * <li> ^(Столбец zColumn не существует)^, * <li> ^(Строка iRow отсутствует в таблице)^, * <li> ^(Указанный столбец строки iRow содержит значение, которое не является * TEXT или BLOB value)^, * <li> ^(Столбец zColumn является частью index, ограничение PRIMARY KEY or UNIQUE * и большой двоичный объект открывается для доступа на чтение/запись)^, * <li> ^([ограничения внешнего ключа | ограничения внешнего ключа] включены, * столбец zColumn является частью определения [дочернего ключа], и большой двоичный объект * открывается для доступа для чтения/записи)^. * </ul> * * ^Если она не возвращает SQLITE_MISUSE, эта function устанавливает * error code и сообщение [подключение к базе данных], доступные через * [sqlite3_errcode()] и [sqlite3_errmsg()] и связанные function. * * BLOB, на который ссылается sqlite3_blob_open(), можно прочитать с помощью * интерфейса [sqlite3_blob_read()] и изменить с помощью * [sqlite3_blob_write()]. handle [BLOB] можно переместить в * другую строку той же таблицы с помощью интерфейса [sqlite3_blob_reopen()] *. Однако столбец, таблица или база данных [handle BLOB] * не могут быть изменены после открытия [handle BLOB]. * * ^(Если строка, на которую указывает handle BLOB, изменена с помощью * [UPDATE], [DELETE],  или [ON CONFLICT] side-effects *), то handle BLOB помечен как "expired". * Это верно, если изменен любой столбец строки, даже столбец *, отличный от того, в котором открыт handle BLOB.)^ * ^Вызовы [sqlite3_blob_read()] и [sqlite3_blob_write()] для * handle BLOB с истекшим сроком действия завершаются с ошибкой с кодом возврата [SQLITE_ABORT]. * ^(Изменения, записанные в BLOB до истечения срока действия BLOB, не * откатываются по истечении срока действия BLOB. Такие изменения в конечном итоге будут * зафиксированы, если транзакция продолжит завершаться.)^ * * ^Используйте интерфейс [sqlite3_blob_bytes()] для определения размера * открытого BLOB-объекта. ^Размер BLOB-объекта не может быть изменен этим * интерфейсом. Используйте команду [UPDATE] SQL , чтобы изменить размер * blob. * * ^Интерфейсы [sqlite3_bind_zeroblob()] и [sqlite3_result_zeroblob()] * и встроенная function [zeroblob] SQL могут использоваться для создания * заполненного нулями большого двоичного объекта для чтения или записи с использованием интерфейса инкрементных больших двоичных объектов. * * Чтобы избежать утечки ресурсов, каждый открытый [BLOB handle] должен в конечном итоге * быть освобожден вызовом [sqlite3_blob_close()]. * * См. также: [sqlite3_blob_close()], * [sqlite3_blob_reopen()], [sqlite3_blob_read()], * [sqlite3_blob_bytes()], [sqlite3_blob_write()].

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_blob_open`](../db.lm2#L25858):**

```lm2
db\sql\sqlite3\blob_open(input_arg1 input_zDb input_zTable input_zColumn input_iRow input_flags input_ppBlob)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:8137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8137) · [sqlite3.h:8220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8220) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_01a859bea9f72ea4"></a>
## `sqlite3_blob_read`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_blob` | — |
| `Z` | `@` | — |
| `N` | `int` | — |
| `iOffset` | `int` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_blob_read ( sqlite3_blob * , void * Z , int N , int iOffset )
```

* CAPI3REF: инкрементальное чтение данных из A BLOB * METHOD: sqlite3_blob * * ^(Эта function используется для чтения данных из открытого [BLOB handle] в * buffer, предоставленный вызывающей стороной. N byte данных копируются в buffer Z * из открытого BLOB, начиная со offset. iOffset.)^ * * ^Если offset iOffset меньше N byte от конца BLOB, * [SQLITE_ERROR] , возвращается и данные не считываются. ^Если N или iOffset * меньше нуля, возвращается [SQLITE_ERROR] и данные не считываются. * ^Размер большого двоичного объекта (и, следовательно, максимальное значение N+iOffset) * можно определить с помощью интерфейса [sqlite3_blob_bytes()]. * * ^Попытка чтения из [BLOB handle] с истекшим сроком действия завершается неудачно с * error code [SQLITE_ABORT]. * * ^(В случае успеха sqlite3_blob_read() возвращает SQLITE_OK. * В противном случае возвращается [error code] или [расширенный error code].)^ * * Эта процедура работает только с [BLOB handle], который был создан * предыдущим успешным вызовом [sqlite3_blob_open()] и который * не был закрыт [sqlite3_blob_close()]. Передача любого другого pointer в * этой подпрограмме приводит к неопределенному и, возможно, нежелательному поведению. * * См. также: [sqlite3_blob_write()].

* Чтение данных из handle BLOB-объекта.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_blob_read`](../db.lm2#L25330):**

```lm2
db\sql\sqlite3\blob_read(input_arg1 input_Z input_N input_iOffset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:106321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L106321) · [sqlite3.h:8294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8294) · [sqlite3.h:8321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8321)


<a id="method-capi_880ee2c404ece78f"></a>
## `sqlite3_blob_reopen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_blob` | — |
| `arg2` | `sqlite3_int64` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_blob_reopen ( sqlite3_blob * , sqlite3_int64 )
```

* CAPI3REF: перемещение handle BLOB в новую строку * METHOD: sqlite3_blob * * ^Эта function используется для перемещения существующего [handle BLOB] так, чтобы он указывал * на другую строку той же таблицы базы данных. ^Новая строка идентифицируется * по значению rowid, переданному в качестве второго argument. Изменить можно * только строку. ^База данных, таблица и столбец, в которых открыт handle большого двоичного объекта *, остаются прежними. Перемещение существующего handle [BLOB] в новую строку происходит * быстрее, чем закрытие существующего handle и открытие нового. * * ^(Новая строка должна соответствовать тем же критериям, что и для [sqlite3_blob_open()] - * она должна существовать, и в * указанном столбце должно храниться либо BLOB-объект, либо текстовое значение.)^ ^Если новая строка отсутствует в таблице, или если * она не содержит BLOB-объекта или текстового значения, или если происходит другая ошибка, * возвращается error code SQLite, и handle BLOB-объекта считается прерванным. * ^Все последующие вызовы [sqlite3_blob_read()], [sqlite3_blob_write()] or * [sqlite3_blob_reopen()] для прерванного handle большого двоичного объекта немедленно возвращают * SQLITE_ABORT. ^Вызов [sqlite3_blob_bytes()] для прерванного handle BLOB-объекта * всегда возвращает ноль. * * ^Эта function устанавливает error code и сообщение handle базы данных.

* Переместите существующий handle большого двоичного объекта, чтобы он указывал на другую строку того же объекта.
* таблица базы данных.
*
* При возникновении ошибки или если указанная строка не существует или не существует
* содержат большой двоичный объект или текстовое значение, затем возвращается error code и
* error code handle базы данных и набор сообщений. Если это произойдет, то все
* последующие вызовы function sqlite3_blob_xxx() (кроме blob_close())
* немедленно верните SQLITE_ABORT.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_blob_reopen`](../db.lm2#L25346):**

```lm2
db\sql\sqlite3\blob_reopen(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:106346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L106346) · [sqlite3.h:8230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8230) · [sqlite3.h:8253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8253)


<a id="method-capi_415e9e9544fde71e"></a>
## `sqlite3_blob_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_blob` | — |
| `z` | `const_void_ptr` | — |
| `n` | `int` | — |
| `iOffset` | `int` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_blob_write ( sqlite3_blob * , const void * z , int n , int iOffset )
```

* CAPI3REF: запись данных в A BLOB инкрементно * METHOD: sqlite3_blob * * ^(Эта function используется для записи данных в открытый [BLOB handle] из * buffer, предоставленного вызывающей стороной. N byte данных копируются из buffer Z * в открытый BLOB, начиная со offset. iOffset.)^ * * ^(В случае успеха sqlite3_blob_write() возвращает SQLITE_OK. * В противном случае возвращается [error code] или [расширенный error code].)^ * ^Если не возвращается SQLITE_MISUSE, эта function устанавливает * error code [подключение к базе данных] и сообщение, доступное через * [sqlite3_errcode()] и [sqlite3_errmsg()] и связанные function. * * ^Если [BLOB handle], переданный в качестве первого argument, не был открыт для * записи (parameter flags для [sqlite3_blob_open()] был равен нулю), * эта function возвращает [SQLITE_READONLY]. * * Эта function может изменять только содержимое BLOB; * невозможно увеличить размер BLOB с помощью этого API. * ^Если offset iOffset меньше N byte от конца BLOB, * [SQLITE_ERROR] , возвращается и данные не записываются. Размер * BLOB (и, следовательно, максимальное значение N+iOffset) можно определить * с помощью интерфейса [sqlite3_blob_bytes()]. ^Если N или iOffset * меньше нуля, возвращается [SQLITE_ERROR] и данные не записываются. * * ^Попытка записи в истёкший [BLOB handle] завершается с * error code [SQLITE_ABORT]. ^Записи в BLOB, выполненные * до истечения [BLOB handle], не откатываются из-за * истечения handle, хотя эти изменения, конечно, могли * быть перезаписаны statement, из-за которого истёк BLOB handle, * либо другими независимыми statements. * * Эта процедура работает только с handle [BLOB], который был создан * предыдущим успешным вызовом [sqlite3_blob_open()] и который * не был закрыт с помощью [sqlite3_blob_close()]. Передача любого другого pointer в * этой подпрограмме приводит к неопределенному и, возможно, нежелательному поведению. * * См. также: [sqlite3_blob_read()].

* Запись данных в handle BLOB-объекта.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_blob_write`](../db.lm2#L25310):**

```lm2
db\sql\sqlite3\blob_write(input_arg1 input_z input_n input_iOffset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:106328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L106328) · [sqlite3.h:8323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8323) · [sqlite3.h:8363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8363)


<a id="method-capi_fe74d2bb7cd96f4d"></a>
## `sqlite3_busy_handler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |
| `arg2` | `sqlite3_busy_handler_arg2_callback` | — |
| `arg3` | `@` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_busy_handler ( sqlite3 * , int ( * ) ( void * , int ) , void * )
```

* CAPI3REF: зарегистрировать callback для обработки ошибок SQLITE_BUSY * KEYWORDS: {callback обработчика занятости} {обработчик занятости} * METHOD: sqlite3 * * ^Процедура sqlite3_busy_handler(D,X,P) устанавливает callback X *, которая может быть вызвана с argument P всякий раз, * когда предпринимается попытка доступа к таблице базы данных, связанной с * [соединением с базой данных] D, когда другой thread * или процесс блокирует таблицу. * Интерфейс sqlite3_busy_handler() используется для реализации * [sqlite3_busy_timeout()] и [PRAGMA busy_timeout]. * * ^Если callback занятости равен NULL, то [SQLITE_BUSY] * возвращается немедленно при обнаружении lock. ^Если callback занятости * не NULL, то callback может быть вызван с двумя argument. * * ^Первый argument обработчика занятости — это копия pointer void*, который * является третьим argument sqlite3_busy_handler(). ^Второй argument * callback обработчика занятости — это количество раз, которое обработчик занятости * вызывался ранее для одного и того же события lock. ^Если * callback «занято» возвращает 0, то никаких дополнительных попыток * доступа к базе данных не предпринимается и [SQLITE_BUSY] возвращается * в приложение. * ^Если callback возвращает ненулевое значение, то делается еще одна попытка * доступа к базе данных, и цикл повторяется. * * Наличие обработчика занятости не гарантирует, что он будет вызван * при возникновении конфликта блокировок. ^Если SQLite определит, что вызов обработчика занятости * может привести к взаимоблокировке, он продолжит работу и вернет [SQLITE_BUSY] * приложению вместо вызова обработчика * занятости. * Рассмотрим сценарий, в котором один процесс удерживает lock чтения, которую * он пытается повысить до зарезервированной lock, а * второй процесс удерживает зарезервированную lock, которую он пытается * превратить в монопольную lock. Первый процесс не может продолжиться *, потому что он заблокирован вторым, а второй процесс не может * продолжиться, потому что он заблокирован первым. Если оба процесса * вызовут обработчики занятости, ни один из них не достигнет никакого прогресса. Поэтому * SQLite возвращает [SQLITE_BUSY] для первого процесса, надеясь, что это * заставит первый процесс снять lock чтения и позволит * второму процессу продолжить работу. * * ^callback занятости по умолчанию — NULL. * * ^(Для каждого * [соединения с базой данных] может быть определен только один обработчик занятости. Установка нового обработчика занятости очищает * любой ранее установленный обработчик.)^ ^Обратите внимание, что вызов [sqlite3_busy_timeout()] * или оценка [PRAGMA busy_timeout=N] изменит * обработчик занятости и, таким образом, очистит любой ранее установленный обработчик занятости. * * callback занятости не должен предпринимать никаких действий, * изменяющих соединение с базой данных, которое вызвало обработчик занятости. Другими словами, * обработчик занятости не является реентерабельным. Любые такие действия * приводят к неопределенному поведению. * * Обработчик занятости не должен закрывать соединение с базой данных, * или [подготовленный оператор], вызвавший обработчик занятости.

* Эта процедура устанавливает callback занятости для базы данных Sqlite на
* задана callback с заданным argument.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_busy_handler`](../db.lm2#L27475):**

```lm2
db\sql\sqlite3\busy_handler(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:190166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190166) · [sqlite3.h:3009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3009) · [sqlite3.h:3068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3068) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_38df05db6916d7dd"></a>
## `sqlite3_busy_timeout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |
| `ms` | `int` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_busy_timeout ( sqlite3 * , int ms )
```

* CAPI3REF: Установить timeout занятости * METHOD: sqlite3 * * ^Эта процедура устанавливает [sqlite3_busy_handler | обработчик занятости], который спит * в течение указанного периода времени, когда таблица заблокирована. ^Обработчик * перейдет в режим сна несколько раз, пока не накопится хотя бы "ms" миллисекунд сна *. ^После как минимум "ms" миллисекунд сна * обработчик возвращает 0, что заставляет [sqlite3_step()] возвращать * [SQLITE_BUSY]. * * ^Вызов этой процедуры с argument, меньшим или равным нулю, * отключает все занятые обработчики. * * ^(В любой момент времени для конкретного * [соединения с базой данных] может быть только один обработчик занятости. Если другой обработчик занятости * был определен (с помощью [sqlite3_busy_handler()]) до вызова * этой процедуры, другой обработчик занятости очищается.)^ * * См. также: [PRAGMA busy_timeout]

* Эта процедура устанавливает обработчик занятости по умолчанию, который ожидает
* указанное количество миллисекунд перед возвратом 0.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_busy_timeout`](../db.lm2#L26879):**

```lm2
db\sql\sqlite3\busy_timeout(input_arg1 input_ms)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:190223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190223) · [sqlite3.h:3070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3070) · [sqlite3.h:3091](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3091) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_7fdfdaa979aac69c"></a>
## `sqlite3_cancel_auto_extension`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `xEntryPoint` | `sqlite3_cancel_auto_extension_xEntryPoint_callback` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_cancel_auto_extension ( void ( * xEntryPoint ) ( void ) )
```

* CAPI3REF: Отмена автоматической загрузки расширений * * ^Интерфейс [sqlite3_cancel_auto_extension(X)] отменяет регистрацию * процедуры инициализации X, которая была зарегистрирована с помощью предварительного вызова * [sqlite3_auto_extension(X)]. ^Процедура [sqlite3_cancel_auto_extension(X)] * возвращает 1, если процедура инициализации X была * успешно отменена, и возвращает 0, если X не было в списке процедур инициализации *.

* Отмените предыдущий звонок на номер sqlite3_auto_extension.  Удалите xInit из
* набор процедур, который вызывается при каждом новом подключении к базе данных, если оно
* сейчас находится в списке.  Если xInit нет в списке, то это
* процедура не является операцией.
*
* Верните 1, если xInit был найден в списке и удален.  Вернуть 0, если xInit
* не было в списке.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_cancel_auto_extension`](../db.lm2#L29882):**

```lm2
db\sql\sqlite3\cancel_auto_extension(input_xEntryPoint)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:144553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L144553) · [sqlite3.h:7695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7695) · [sqlite3.h:7705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7705)


<a id="method-capi_02e74ddf4bf8b466"></a>
## `sqlite3_carray_bind`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStmt` | `@sqlite3_stmt` | Statement для binding |
| `i` | `int` | Index параметра |
| `aData` | `@` | Pointer на данные array |
| `nData` | `int` | Число элементов данных |
| `mFlags` | `int` | Flags CARRAY |
| `xDel` | `sqlite3_carray_bind_xDel_callback` | Destructor для aData |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_carray_bind ( sqlite3_stmt * pStmt , int i , void * aData , int nData , int mFlags , void ( * xDel ) ( void * ) )
```

* Вызовите этот интерфейс для привязки к версии CARRAY() с одним argument. То же, что sqlite3_carray_bind_v2() с parameter * pDestroy, установленным на NULL.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_carray_bind`](../db.lm2#L28257):**

```lm2
db\sql\sqlite3\carray_bind(input_pStmt input_i input_aData input_nData input_mFlags input_xDel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:235028](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L235028) · [sqlite3.h:11413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11413) · [sqlite3.c:11737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11737) · [sqlite3.c:11736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11736) · [sqlite3.c:11739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11739) · [sqlite3.c:11738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11738) · [sqlite3.c:11735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11735) · [sqlite3.c:11740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11740)


<a id="method-capi_2e2b77e247af4594"></a>
## `sqlite3_carray_bind_v2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStmt` | `@sqlite3_stmt` | Statement для binding |
| `i` | `int` | Index параметра |
| `aData` | `@` | Pointer на данные array |
| `nData` | `int` | Число элементов данных |
| `mFlags` | `int` | Flags CARRAY |
| `xDel` | `sqlite3_carray_bind_v2_xDel_callback` | Destructor для aData |
| `pDel` | `@` | Необязательный аргумент xDel() |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_carray_bind_v2 ( sqlite3_stmt * pStmt , int i , void * aData , int nData , int mFlags , void ( * xDel ) ( void * ) , void * pDel )
```

* CAPI3REF: привязка значений array к табличной function CARRAY * * Интерфейс sqlite3_carray_bind_v2(S,I,P,N,F,X,D) привязывает значение array к * parameter, который является первым argument табличной function [carray()]. * parameter S — это pointer на [подготовленный оператор], который использует function * carray(). I — index parameter, который нужно привязать. I должен быть * index parameter, который является первым argument function carray() * с табличным значением. P — pointer на array, который нужно привязать, а N * — количество элементов в array. argument F является одной из * констант [SQLITE_CARRAY_INT32], [SQLITE_CARRAY_INT64], * [SQLITE_CARRAY_DOUBLE], [SQLITE_CARRAY_TEXT], *  или [SQLITE_CARRAY_BLOB] для указания datatype array P. * * Если argument X не является pointer NULL или одним из специальных * значений [SQLITE_STATIC] или [SQLITE_TRANSIENT], то SQLite * вызовет function X с argument D по завершении работы. используя данные из P. * Вызов X(D) является деструктором array P. Деструктор X(D) * вызывается, даже если вызов sqlite3_carray_bind_v2() завершается неудачей. Если parameter X * является значением особого случая [SQLITE_STATIC], то SQLite предполагает *, что статические данные и деструктор никогда не вызываются. Если parameter X * является значением особого случая [SQLITE_TRANSIENT], то * sqlite3_carray_bind_v2() создает свою собственную копию данных перед * возвратом и никогда не вызывает деструктор X. * * function sqlite3_carray_bind() работает так же, как sqlite3_carray_bind_v2() * с parameter D, установленным в P. Другими словами, * sqlite3_carray_bind(S,I,P,N,F,X) аналогичен * sqlite3_carray_bind_v2(S,I,P,N,F,X,P).

* Вызовите этот интерфейс для привязки к одноаргументному
* версия CARRAY().
*
*    pStmt        Подготовленный оператор, к которому осуществляется привязка
* idx index parameter pStmt, к которому осуществляется привязка.
* aData Данные для привязки.
* nData Число элементов в aData
*    mFlags       Один из SQLITE_CARRAY_xxxx, указывающий datatype aData
*    xDestroy     Destructor для pDestroy или aData, если pDestroy==NULL.
*    pDestroy     Вызовите xDestroy по этому pointer, если нет NULL
*
* Деструктор называется pDestroy, если pDestroy!=NULL или против
* aData, если pDestroy==NULL.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_carray_bind_v2`](../db.lm2#L28235):**

```lm2
db\sql\sqlite3\carray_bind_v2(input_pStmt input_i input_aData input_nData input_mFlags input_xDel input_pDel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:234913](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L234913) · [sqlite3.h:11374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11374) · [sqlite3.h:11404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11404) · [sqlite3.c:11728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11728) · [sqlite3.c:11727](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11727) · [sqlite3.c:11730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11730) · [sqlite3.c:11729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11729) · [sqlite3.c:11732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11732) · [sqlite3.c:11726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11726) · [sqlite3.c:11731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11731)


<a id="method-capi_4665cd5c4b862c8b"></a>
## `sqlite3_changes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_changes ( sqlite3 * )
```

* CAPI3REF: Подсчитать количество измененных строк * METHOD: sqlite3 * * ^Эти function возвращают количество строк, измененных, вставленных или * удаленных последним выполненным оператором INSERT, UPDATE or DELETE * при соединении с базой данных, указанном единственным parameter. * Эти две function идентичны, за исключением type return value * и того, что если количество строк, измененных самым последним INSERT, UPDATE, *  или DELETE, превышает максимальное значение, поддерживаемое type "int", то * return value sqlite3_changes() не определено. ^Выполнение любого другого * type оператора SQL не изменяет значение, возвращаемое этими function. * Для целей этого интерфейса оператор CREATE TABLE AS SELECT  * не считается оператором INSERT, UPDATE  или DELETE и, следовательно, строки, * добавленные в новую таблицу оператором CREATE TABLE AS SELECT , * не учитываются. * * ^Учитываются только изменения, сделанные непосредственно оператором INSERT, UPDATE  или DELETE - вспомогательные изменения, вызванные [CREATE TRIGGER | triggers], * [действиями внешнего ключа] или разрешением ограничения [REPLACE], не учитываются. * * Изменения в представлении, перехваченные * [INSTEAD OF trigger | INSTEAD OF триггеры] не учитываются. ^Значение *, возвращаемое function sqlite3_changes() сразу после выполнения оператора INSERT, UPDATE or * DELETE для представления, всегда равно нулю. Учитываются только изменения, внесенные в реальные * таблицы. * * Ситуация усложняется, если function sqlite3_changes() выполняется * во время работы триггерной программы. Это может произойти, если программа * использует function [changes() SQL] или если какая-либо другая callback * напрямую вызывает sqlite3_changes(). По сути: * * <ul> * <li> ^(Перед входом в программу-триггер сохраняется значение, возвращаемое function * sqlite3_changes(). После завершения программы триггера * восстанавливается исходное значение.)^ * * <li> ^(Внутри программы триггера каждый оператор INSERT, UPDATE  и DELETE * устанавливает значение, возвращаемое sqlite3_changes() * после завершения, как обычно. Конечно, это значение не будет включать * любые изменения, выполненные подтриггерами, поскольку sqlite3_changes() * значение будет сохраняться и восстанавливаться после запуска каждого подтриггера.)^ * </ul> * * ^Это означает, что если function Changes() SQL (или подобная) используется * первым оператором INSERT, UPDATE or DELETE внутри триггера, она * возвращает значение, установленное при запуске вызывающего оператора. выполнение. * ^Если он используется вторым или последующим таким оператором в программе триггера, * return value отражает количество строк, измененных * предыдущим оператором INSERT, UPDATE  или DELETE в том же триггере. * * Если отдельный thread вносит изменения в то же соединение с базой данных * во время работы [sqlite3_changes()], то return value * является непредсказуемым и бессмысленным. * * См. также: * <ul> * <li>  интерфейс [sqlite3_total_changes()] * <li> [прагма count_changes] * <li> function [changes() SQL] * <li> [data_version] прагма] * </ul>

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_changes`](../db.lm2#L28808):**

```lm2
db\sql\sqlite3\changes(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:2807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2807) · [sqlite3.h:2870](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2870) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_1a440178baf1549a"></a>
## `sqlite3_changes64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |

**Тип результата LMX:** `sqlite3_int64`.

```c
SQLITE_API sqlite3_int64 sqlite3_changes64 ( sqlite3 * )
```

* Возвращает количество изменений в последнем выполненном операторе DML *.

**Нативный результат:** `sqlite3_int64`.

**Форма вызова [`sqlite3_changes64`](../db.lm2#L28952):**

```lm2
db\sql\sqlite3\changes64(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:189513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L189513) · [sqlite3.h:2871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2871) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_128f9e8b5fcf0c29"></a>
## `sqlite3_clear_bindings`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_clear_bindings ( sqlite3_stmt * )
```

* CAPI3REF: сброс всех привязок для подготовленного оператора * METHOD: sqlite3_stmt * * ^Вопреки интуиции многих, [sqlite3_reset()] не сбрасывает * [sqlite3_bind_blob | binding] в [подготовленном операторе]. * ^Используйте эту процедуру для сброса всех parameter хоста на NULL.

* Установите для всех parameter в скомпилированном операторе SQL значение NULL.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_clear_bindings`](../db.lm2#L29347):**

```lm2
db\sql\sqlite3\clear_bindings(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:93396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93396) · [sqlite3.h:5141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5141) · [sqlite3.h:5149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5149) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_cb59b44b1ad13b08"></a>
## `sqlite3_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_close ( sqlite3 * )
```

* CAPI3REF: Закрытие соединения с базой данных * DESTRUCTOR: sqlite3 * * ^Процедуры sqlite3_close() и sqlite3_close_v2() являются деструкторами * для object [sqlite3]. * ^Вызовы sqlite3_close() и sqlite3_close_v2() возвращают [SQLITE_OK], если * object [sqlite3] успешно уничтожен и все связанные * ресурсы освобождены. * * В идеале приложения должны [sqlite3_finalize | завершить] все * [подготовленные заявления], [sqlite3_blob_close | close] все [handle BLOB] и * [sqlite3_backup_finish | Finish] все object [sqlite3_backup], связанные * с object [sqlite3], перед попыткой закрытия object. * ^Если соединение с базой данных связано с незавершенными подготовленными * операторами, обработчиками BLOB и/или незавершенными object sqlite3_backup, то * sqlite3_close() оставит соединение с базой данных открытым и вернет * [SQLITE_BUSY]. ^Если sqlite3_close_v2() вызывается с незавершенными подготовленными * операторами, незакрытыми обработчиками BLOB и/или незавершенным sqlite3_backups, * он возвращает [SQLITE_OK] независимо, но вместо немедленного освобождения * соединения с базой данных он помечает соединение с базой данных как непригодное * "zombie" и принимает меры для автоматически освобождать соединение с базой данных * после завершения всех подготовленных операторов, закрытия всех handle BLOB и завершения всех резервных копий. Интерфейс sqlite3_close_v2() * предназначен для использования с основными языками, в которых используется сборщик мусора, и * где порядок вызова деструкторов является произвольным. * * ^Если object [sqlite3] уничтожается во время открытой транзакции, * транзакция автоматически откатывается. * * parameter C для [sqlite3_close(C)] и [sqlite3_close_v2(C)] * должен быть либо pointer NULL *, либо pointer object [sqlite3], полученным * из [sqlite3_open()], [sqlite3_open16()], or * [sqlite3_open_v2()] и ранее не закрытым. * ^Вызов sqlite3_close() или sqlite3_close_v2() с argument pointer NULL * является безобидным бездействием.

* Два варианта публичного интерфейса закрытия базы данных.
* соединение. Версия sqlite3_close() возвращает SQLITE_BUSY и
* оставляет соединение открытым, если есть незавершенные подготовленные
* заявления или незаконченный sqlite3_backups.  sqlite3_close_v2()
* версия заставляет соединение становиться зомби, если есть
* незакрытые ресурсы и организует их освобождение при последнем
* подготовить заявление или sqlite3_backup закроется.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_close`](../db.lm2#L28818):**

```lm2
db\sql\sqlite3\close(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:189726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L189726) · [sqlite3.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L318) · [sqlite3.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L356) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_f934fefe31fd494d"></a>
## `sqlite3_close_v2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_close_v2 ( sqlite3 * )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_close_v2`](../db.lm2#L28824):**

```lm2
db\sql\sqlite3\close_v2(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L357) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_9424d673e14467f2"></a>
## `sqlite3_collation_needed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |
| `arg2` | `@` | — |
| `arg3` | `sqlite3_collation_needed_arg3_callback` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_collation_needed ( sqlite3 * , void * , void ( * ) ( void * , sqlite3 * , int eTextRep , const char * ) )
```

* CAPI3REF: callback, необходимые для сопоставления * METHOD: sqlite3 * * ^Чтобы избежать необходимости регистрировать все последовательности сопоставления перед использованием * базы данных, можно зарегистрировать одну callback с * [соединением с базой данных], которая будет вызываться каждый раз, когда требуется неопределенная последовательность сопоставления *. * * ^Если function зарегистрирована с использованием sqlite3_collation_needed() API, * , то ей передаются имена неопределенных последовательностей сопоставления в виде string, * закодированных в UTF-8. ^Если используется sqlite3_collation_needed16(), * имена передаются как UTF-16  в машинном машинном byte order. * ^Вызов любой function заменяет существующий callback, необходимый для сопоставления. * * ^(При вызове callback первый передаваемый argument является копией * второго argument для sqlite3_collation_needed() или * sqlite3_collation_needed16(). Второй argument - это * соединение с базой данных. Третий argument - один из [SQLITE_UTF8], [SQLITE_UTF16BE], * or [SQLITE_UTF16LE], указывающий наиболее желательную форму требуемой function сортировки *. Четвертый parameter - имя * требуемая последовательность сопоставления.)^ * * callback должна зарегистрировать желаемое сопоставление, используя * [sqlite3_create_collation()], [sqlite3_create_collation16()], or * [sqlite3_create_collation_v2()].

* Зарегистрируйте callback фабрики последовательности сопоставления с handle базы данных.
* дб. Замените любую ранее установленную фабрику последовательности сортировки.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_collation_needed`](../db.lm2#L27254):**

```lm2
db\sql\sqlite3\collation_needed(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:192227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192227) · [sqlite3.h:6792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6792) · [sqlite3.h:6819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6819) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_d044925e89887ca6"></a>
## `sqlite3_collation_needed16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |
| `arg2` | `@` | — |
| `arg3` | `sqlite3_collation_needed16_arg3_callback` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_collation_needed16 ( sqlite3 * , void * , void ( * ) ( void * , sqlite3 * , int eTextRep , const void * ) )
```

* Зарегистрируйте callback фабрики последовательности сопоставления с handle базы данных * db. Замените любую ранее установленную фабрику последовательности сортировки.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_collation_needed16`](../db.lm2#L27235):**

```lm2
db\sql\sqlite3\collation_needed16(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:192248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192248) · [sqlite3.h:6824](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6824) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_72d4037724e2cd70"></a>
## `sqlite3_column_blob`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |
| `iCol` | `int` | — |

**Тип результата LMX:** `const_void_ptr`.

```c
SQLITE_API const void * sqlite3_column_blob ( sqlite3_stmt * , int iCol )
```

* CAPI3REF: значения результатов запроса * KEYWORDS: {function доступа к столбцам} * METHOD: sqlite3_stmt * * Сводка: * <table border=0 cellpadding=0 cellspacing=0> * <tr><td> sqlite3_column_blob <td>→<td>BLOB result * <tr><td> sqlite3_column_double <td>→<td>REAL result * <tr><td> sqlite3_column_int <td>→<td>32-bit INTEGER результат * <tr><td> sqlite3_column_int64 <td>→<td>64-bit INTEGER результат * <tr><td> sqlite3_column_text <td>→<td>UTF-8 TEXT результат * <tr><td> sqlite3_column_text16 <td>→<td>UTF-16 TEXT result * <tr><td> sqlite3_column_value <td>→<td>Результат в виде * [sqlite3_value|незащищенного sqlite3_value] object. * <tr><td> <td> <td> * <tr><td> sqlite3_column_bytes <td>→<td>Размер BLOB * или UTF-8 TEXT результат в byte * <tr><td> sqlite3_column_bytes16 * <td>→ <td>Размер UTF-16 * TEXT в byte * <tr><td> sqlite3_column_type <td>→<td>Default * datatype результата * </table> * * Подробности: * * ^Эти процедуры возвращают информацию об одном столбце * текущей строки результата запроса. ^В каждом случае первый argument — это pointer * на [подготовленный оператор], который оценивается ([sqlite3_stmt*] *, который был возвращен из [sqlite3_prepare_v2()] или одного из его вариантов) *, а второй argument — это index столбца, для которого * должна быть возвращена информация. ^Крайний левый столбец набора результатов имеет index 0. * ^Количество столбцов в результате можно определить с помощью * [sqlite3_column_count()]. * * Если оператор SQL в данный момент не указывает на допустимую строку или если * index столбца выходит за пределы допустимого диапазона, результат не определен. * Эти подпрограммы могут быть вызваны только тогда, когда последний вызов * [sqlite3_step()] вернул [SQLITE_ROW] и ни * [sqlite3_reset()], ни [sqlite3_finalize()] впоследствии не вызывались. * Если какая-либо из этих подпрограмм вызывается после [sqlite3_reset()] или * [sqlite3_finalize()] или после того, как [sqlite3_step()] вернула * что-то отличное от [SQLITE_ROW], результаты не определены. * Если [sqlite3_step()] или [sqlite3_reset()] или [sqlite3_finalize()] * вызываются из другого thread, пока любая из этих подпрограмм * находится в состоянии ожидания, то результаты не определены. * * Первые шесть интерфейсов (_blob, _double, _int, _int64, _text и _text16) * каждый возвращают значение столбца результата в определенном format данных. Если * столбец результата изначально не соответствует запрошенному format (например, * если запрос возвращает integer, но для извлечения значения используется * интерфейс sqlite3_column_text()), то выполняется автоматическое преобразование type. * * ^Процедура sqlite3_column_type() возвращает * [SQLITE_INTEGER | код datatype] для исходного datatype * столбца результата. ^return value — одно из [SQLITE_INTEGER], * [SQLITE_FLOAT], [SQLITE_TEXT], [SQLITE_BLOB], или [SQLITE_NULL]. * return value sqlite3_column_type() может использоваться для решения, * какой из первых шести интерфейсов следует использовать для извлечения значения столбца. * Значение, возвращаемое function sqlite3_column_type(), имеет смысл только в том случае, если * для рассматриваемого значения не произошло никаких автоматических преобразований type. * После преобразования type результат вызова sqlite3_column_type() * не определен, хотя и безвреден. Будущие * версии SQLite могут изменить поведение sqlite3_column_type() * после преобразования type. * * Если результатом является строка BLOB или TEXT, то интерфейсы sqlite3_column_bytes() * или sqlite3_column_bytes16() могут использоваться для определения размера * этого BLOB или строки. * * ^Если результатом является строка BLOB или UTF-8 , то процедура sqlite3_column_bytes() * возвращает количество byte в этом BLOB или строке. * ^Если результатом является строка UTF-16 , то sqlite3_column_bytes() преобразует * строку в UTF-8  и затем возвращает количество byte. * ^Если результатом является числовое значение, то sqlite3_column_bytes() использует * [sqlite3_snprintf()] для преобразования этого значения в строку UTF-8  и возвращает * количество byte в этой строке. * ^Если результатом является NULL, то sqlite3_column_bytes() возвращает ноль. * * ^Если результатом является строка BLOB или UTF-16 , то процедура sqlite3_column_bytes16() * возвращает количество byte в этом BLOB или строке. * ^Если результатом является строка UTF-8 , то sqlite3_column_bytes16() преобразует * строку в UTF-16  и затем возвращает количество byte. * ^Если результатом является числовое значение, то sqlite3_column_bytes16() использует * [sqlite3_snprintf()] для преобразования этого значения в строку UTF-16  и возвращает * количество byte в этой строке. * ^Если результатом является NULL, то sqlite3_column_bytes16() возвращает ноль. * * ^Значения, возвращаемые function [sqlite3_column_bytes()] и * [sqlite3_column_bytes16()], не включают нулевые терминаторы в конце * строки. ^Для ясности: значения, возвращаемые * [sqlite3_column_bytes()] и [sqlite3_column_bytes16()] — это количество * byte в строке, а не количество символов. * * ^Строки, возвращаемые function sqlite3_column_text() и sqlite3_column_text16(), * даже пустые строки, всегда заканчиваются нулем. ^ Возвращаемое * значение из sqlite3_column_blob() для BLOB нулевой длины представляет собой pointer NULL. * * ^Строки, возвращаемые sqlite3_column_text16(), всегда имеют byte order *, который является родным для платформы, независимо от установленной * кодировки текста для базы данных. * * Внимание: ^object, возвращаемый function [sqlite3_column_value()], является * [незащищенным sqlite3_value]. В многопоточной среде * незащищенный object sqlite3_value можно безопасно использовать только с * [sqlite3_bind_value()] и [sqlite3_result_value()]. * Если object [незащищенный sqlite3_value], возвращаемый * [sqlite3_column_value()], используется каким-либо другим способом, включая вызовы * таких подпрограмм, как [sqlite3_value_int()], [sqlite3_value_text()], * or [sqlite3_value_bytes()], поведение не является потокобезопасным. * Следовательно, интерфейс sqlite3_column_value() * обычно полезен только в реализации * [определяемых приложением function SQL] или [виртуальных таблиц], а не в * коде приложения верхнего уровня. * * Эти процедуры могут пытаться преобразовать datatype результата. * ^Например, если внутреннее представление — FLOAT и запрашивается текстовый результат *, то [sqlite3_snprintf()] используется внутри для автоматического * преобразования. ^(В следующей таблице подробно описаны * применяемые преобразования: * * * <table border="1"> * <tr><th> Internal Type <th> Запрошенный type <th> Conversion * * <tr><td> NULL <td> INTEGER <td> Result — 0 * <tr><td> NULL <td> FLOAT <td> Result — 0.0 * <tr><td> NULL <td> TEXT <td> Result — pointer NULL * <tr><td> NULL <td> BLOB <td> Result — это pointer NULL * <tr><td> INTEGER <td> FLOAT <td> Преобразование integer в float * <tr><td> INTEGER <td> TEXT <td> ASCII Визуализация integer * <tr><td> INTEGER <td> BLOB <td> То же, что и INTEGER->TEXT * <tr><td> FLOAT <td> INTEGER <td> [CAST] to INTEGER * <tr><td> FLOAT <td> TEXT <td> ASCII Визуализация float * <tr><td> FLOAT <td> BLOB <td> [CAST] to BLOB * <tr><td> TEXT <td> INTEGER <td> [CAST] to INTEGER * <tr><td> TEXT <td> FLOAT <td> [CAST] to REAL * <tr><td> TEXT <td> BLOB <td> Без изменений * <tr><td> BLOB <td> INTEGER <td> [CAST] to INTEGER * <tr><td> BLOB <td> FLOAT <td> [CAST] to REAL * <tr><td> BLOB <td> TEXT <td> [CAST] to TEXT, убедитесь, что нулевой терминатор * </table> * )^ * * Обратите внимание, что при преобразовании type pointer, возвращенные предыдущими * вызовами sqlite3_column_blob(), sqlite3_column_text(),  и/или * sqlite3_column_text16(), могут быть признаны недействительными. * Преобразования type и недействительность pointer могут произойти * в следующих случаях: * * <ul> * <li> . Исходным содержимым является BLOB и вызывается sqlite3_column_text() или * sqlite3_column_text16(). Возможно, * к строке потребуется добавить нулевой терминатор. </li> * <li> Первоначальное содержимое — UTF-8 text и вызывается sqlite3_column_bytes16() или * sqlite3_column_text16(). Содержимое должно быть преобразовано * в UTF-16.</li> * <li> . Исходное содержимое — UTF-16 text и вызывается sqlite3_column_bytes() или * sqlite3_column_text(). Содержимое должно быть преобразовано * в UTF-8.</li> * </ul> * * ^Преобразования между UTF-16be и UTF-16le всегда выполняются на месте и * не делают недействительным предыдущий pointer, хотя, конечно, содержимое buffer, * на который ссылаются предыдущие pointer, будет изменено. Другие виды преобразования * выполняются на месте, когда это возможно, но иногда они * невозможны, и в таких случаях предыдущие pointer становятся недействительными. * * Самая безопасная политика — вызывать эти подпрограммы * одним из следующих способов: * * <ul> * <li>sqlite3_column_text() , за которым следует sqlite3_column_bytes()</li> * <li>sqlite3_column_blob() , за которым следует sqlite3_column_bytes()</li> * <li>sqlite3_column_text16() , за которым следует sqlite3_column_bytes16()</li> * </ul> * * . Другими словами, вам следует сначала вызвать sqlite3_column_text(), * sqlite3_column_blob(),  или sqlite3_column_text16(), чтобы принудительно получить результат. * в нужный format, затем вызовите sqlite3_column_bytes() или * sqlite3_column_bytes16(), чтобы узнать размер результата. Не смешивайте вызовы * sqlite3_column_text() или sqlite3_column_blob() с вызовами * sqlite3_column_bytes16() и не смешивайте вызовы sqlite3_column_text16() * с вызовами sqlite3_column_bytes(). * * ^Возвращенные pointer действительны до тех пор, пока не произойдет преобразование type, * описанное выше, или пока не будет вызвано [sqlite3_step()] или [sqlite3_reset()] или * [sqlite3_finalize()]. ^Область memory, используемая для хранения строк * и BLOB-object, освобождается автоматически. Не передавайте pointer, возвращенные * из [sqlite3_column_blob()], [sqlite3_column_text()], etc. в * [sqlite3_free()]. * * Пока входные parameter верны, эти процедуры * завершатся ошибкой только в том случае, если во время преобразования format возникает ошибка нехватки memory. * Только следующий подмножество интерфейсов подвержено ошибкам нехватки memory: * * <ul> * <li> sqlite3_column_blob() * <li> sqlite3_column_text() * <li> sqlite3_column_text16() * <li> sqlite3_column_bytes() * <li> sqlite3_column_bytes16() * </ul> * * Если возникает ошибка нехватки memory, то return value этих * процедур такое же, как если бы столбец содержал значение SQL NULL . * Действительные возвраты SQL NULL  можно отличить от ошибок нехватки memory * путем вызова [sqlite3_errcode()] сразу после получения подозрительного * return value и перед вызовом любого * другого интерфейса SQLite в том же [подключении к базе данных].

************************* sqlite3_column_ *******************************
* Следующие процедуры используются для доступа к элементам текущей строки
* в наборе результатов.

**Нативный результат:** `const void *`.

**Форма вызова [`sqlite3_column_blob`](../db.lm2#L27898):**

```lm2
db\sql\sqlite3\column_blob(input_arg1 input_iCol)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:94688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94688) · [sqlite3.h:5416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5416) · [sqlite3.h:5629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5629) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_47549e91edd3301f"></a>
## `sqlite3_column_bytes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |
| `iCol` | `int` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_column_bytes ( sqlite3_stmt * , int iCol )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_column_bytes`](../db.lm2#L27929):**

```lm2
db\sql\sqlite3\column_bytes(input_arg1 input_iCol)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:5636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5636) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_3ca2f579b2a1b6dd"></a>
## `sqlite3_column_bytes16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |
| `iCol` | `int` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_column_bytes16 ( sqlite3_stmt * , int iCol )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_column_bytes16`](../db.lm2#L27936):**

```lm2
db\sql\sqlite3\column_bytes16(input_arg1 input_iCol)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:5637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5637) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_ffb29a2550f6ac79"></a>
## `sqlite3_column_count`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStmt` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_column_count ( sqlite3_stmt * pStmt )
```

* CAPI3REF: количество столбцов в наборе результатов * METHOD: sqlite3_stmt * * ^Возвращает количество столбцов в наборе результатов, возвращенном * [подготовленным оператором]. ^Если эта подпрограмма возвращает 0, это означает, что * [подготовленный оператор] не возвращает никаких данных (например, [UPDATE]). * ^Однако тот факт, что эта процедура возвращает положительное число, * не означает, что будет возвращена одна или несколько строк данных. ^ Оператор SELECT * всегда будет иметь положительный результат sqlite3_column_count(), но в зависимости от * ограничений предложения WHERE и содержимого таблицы он может не возвращать строк. * * См. также: [sqlite3_data_count()]

* Возвращает количество столбцов в наборе результатов для оператора pStmt.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_column_count`](../db.lm2#L29438):**

```lm2
db\sql\sqlite3\column_count(input_pStmt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:94574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94574) · [sqlite3.h:5151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5151) · [sqlite3.h:5165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5165) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_80834bdae9546cd0"></a>
## `sqlite3_column_database_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |
| `arg2` | `int` | — |

**Тип результата LMX:** `const_char_ptr`.

```c
SQLITE_API const char * sqlite3_column_database_name ( sqlite3_stmt * , int )
```

* CAPI3REF: источник данных в результате запроса * METHOD: sqlite3_stmt * * ^Эти процедуры предоставляют средства для определения базы данных, таблицы и * столбца таблицы, которые являются источником определенного столбца результата в * [SELECT] операторе. * ^Имя базы данных, таблицы или столбца может быть возвращено в виде * string UTF-8  или UTF-16 . ^Процедуры _database_ возвращают * имя базы данных, процедуры _table_ возвращают имя таблицы и * процедуры origin_ возвращают имя столбца. * ^Возвращённая string действительна до тех пор, пока [подготовленный оператор] не будет уничтожен * с помощью [sqlite3_finalize()] или пока оператор не будет автоматически * повторно подготовлен при первом вызове [sqlite3_step()] для конкретного запуска * или пока та же информация не будет запрошена * снова в другой кодировке. * * ^Возвращаемые имена являются исходными именами без псевдонимов * базы данных, таблицы и столбца. * * ^Первым argument этих интерфейсов является [подготовленный оператор]. * ^Эти function возвращают информацию о N-м столбце результата, * возвращенном оператором, где N — второй argument function. * ^Самый левый столбец для этих процедур — это столбец 0. * * ^Если N-й столбец, возвращаемый оператором, является выражением или * подзапросом и не является значением столбца, то все эти function возвращают * NULL. ^Эти процедуры могут также возвращать NULL, если возникает ошибка распределения memory *. ^В противном случае они возвращают имя подключенной базы данных, таблицы или столбца, из которого был извлечен столбец результатов запроса. * * ^Как и все другие API SQLite, те, чьи имена заканчиваются на "16", возвращают * UTF-16 кодированные string, а другие function возвращают UTF-8. * * ^Эти API доступны только в том случае, если библиотека была скомпилирована с * [SQLITE_ENABLE_COLUMN_METADATA] символом C-препроцессора. * * Если два или более thread вызывают один или несколько * [sqlite3_column_database_name | интерфейсы метаданных столбца] * для одного и того же [подготовленного оператора] и столбца результатов * одновременно, тогда результаты не определены.

* Возвращает имя базы данных, из которой извлекается столбец результатов.
* NULL возвращается, если столбец результата является выражением, константой или
* все остальное, что не является однозначной ссылкой на столбец базы данных.

**Нативный результат:** `const char *`.

**Форма вызова [`sqlite3_column_database_name`](../db.lm2#L27797):**

```lm2
db\sql\sqlite3\column_database_name(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:94895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94895) · [sqlite3.h:5197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5197) · [sqlite3.h:5239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5239) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_f46bbc5c8435d8e3"></a>
## `sqlite3_column_database_name16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |
| `arg2` | `int` | — |

**Тип результата LMX:** `const_void_ptr`.

```c
SQLITE_API const void * sqlite3_column_database_name16 ( sqlite3_stmt * , int )
```

**Нативный результат:** `const void *`.

**Форма вызова [`sqlite3_column_database_name16`](../db.lm2#L27838):**

```lm2
db\sql\sqlite3\column_database_name16(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:5240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5240) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_cc85dc3763be6b5b"></a>
## `sqlite3_column_decltype`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |
| `arg2` | `int` | — |

**Тип результата LMX:** `const_char_ptr`.

```c
SQLITE_API const char * sqlite3_column_decltype ( sqlite3_stmt * , int )
```

* CAPI3REF: Объявленный datatype результата запроса * METHOD: sqlite3_stmt * * ^(Первый parameter — [подготовленный оператор]. * Если этот оператор является оператором [SELECT] и N-й столбец * возвращаемого набора результатов этого [SELECT] является столбцом таблицы (а не * выражением или подзапросом), то объявленный type таблицы * возвращается столбец.)^ ^Если N-й столбец набора результатов является * выражением или подзапросом, то возвращается pointer NULL. * ^Возвращаемая string всегда имеет кодировку UTF-8 encoded. * * ^(Например, дана схема базы данных: * * CREATE TABLE t1(c1 VARIANT); * * и следующий оператор, который необходимо скомпилировать: * * SELECT c1 + 1, c1 FROM t1; * * эта подпрограмма вернет string "VARIANT" для второй столбец результата * (i==1) и pointer NULL для первого столбца результата (i==0).)^ * * ^SQLite использует динамическую типизацию во время выполнения. ^Поэтому тот факт, что столбец * объявлен как содержащий определенный type, не означает, что * данные, хранящиеся в этом столбце, имеют объявленный type. SQLite * строго типизирован, но типизация является динамической, а не статической. ^type * связан с отдельными значениями, а не с контейнерами, * используемыми для хранения этих значений.

* Возвращает type объявления столбца (если применимо) столбца 'i'th.
* набора результатов оператора SQL pStmt.

**Нативный результат:** `const char *`.

**Форма вызова [`sqlite3_column_decltype`](../db.lm2#L27807):**

```lm2
db\sql\sqlite3\column_decltype(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:94880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94880) · [sqlite3.h:5246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5246) · [sqlite3.h:5276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5276) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_636d869264849513"></a>
## `sqlite3_column_decltype16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |
| `arg2` | `int` | — |

**Тип результата LMX:** `const_void_ptr`.

```c
SQLITE_API const void * sqlite3_column_decltype16 ( sqlite3_stmt * , int )
```

**Нативный результат:** `const void *`.

**Форма вызова [`sqlite3_column_decltype16`](../db.lm2#L27845):**

```lm2
db\sql\sqlite3\column_decltype16(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:5277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5277) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_57cbf18afd047b90"></a>
## `sqlite3_column_double`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |
| `iCol` | `int` | — |

**Тип результата LMX:** `double`.

```c
SQLITE_API double sqlite3_column_double ( sqlite3_stmt * , int iCol )
```

**Нативный результат:** `double`.

**Форма вызова [`sqlite3_column_double`](../db.lm2#L27917):**

```lm2
db\sql\sqlite3\column_double(input_arg1 input_iCol)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:5630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5630) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_61418369c7dc0b0e"></a>
## `sqlite3_column_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |
| `iCol` | `int` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_column_int ( sqlite3_stmt * , int iCol )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_column_int`](../db.lm2#L27943):**

```lm2
db\sql\sqlite3\column_int(input_arg1 input_iCol)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:5631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5631) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_e0efa67849c4d3f5"></a>
## `sqlite3_column_int64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |
| `iCol` | `int` | — |

**Тип результата LMX:** `sqlite3_int64`.

```c
SQLITE_API sqlite3_int64 sqlite3_column_int64 ( sqlite3_stmt * , int iCol )
```

**Нативный результат:** `sqlite3_int64`.

**Форма вызова [`sqlite3_column_int64`](../db.lm2#L27974):**

```lm2
db\sql\sqlite3\column_int64(input_arg1 input_iCol)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:5632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5632) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_b7a814dfb32052f7"></a>
## `sqlite3_column_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |
| `N` | `int` | — |

**Тип результата LMX:** `const_char_ptr`.

```c
SQLITE_API const char * sqlite3_column_name ( sqlite3_stmt * , int N )
```

* CAPI3REF: Имена столбцов в наборе результатов * METHOD: sqlite3_stmt * * ^Эти подпрограммы возвращают имя, присвоенное определенному столбцу * в наборе результатов оператора [SELECT]. ^Интерфейс sqlite3_column_name() * возвращает pointer на string UTF-8 , заканчивающуюся нулем *, а sqlite3_column_name16() возвращает pointer на string, заканчивающуюся нулем * UTF-16 . ^Первый parameter — это [подготовленный оператор] *, реализующий оператор [SELECT]. ^Второй parameter — * номер столбца. ^ Крайний левый столбец — номер 0. * * ^Возвращенный строковый pointer действителен до тех пор, пока [подготовленный оператор] * не будет уничтожен с помощью [sqlite3_finalize()] или пока оператор не будет автоматически * повторно подготовлен при первом вызове [sqlite3_step()] для конкретного запуска * или до следующего вызова * sqlite3_column_name() или sqlite3_column_name16() в том же столбце. * * ^Если sqlite3_malloc() завершается с ошибкой во время обработки любой процедуры * (например, во время преобразования из UTF-8  в UTF-16) , то возвращается pointer * NULL. * * ^Имя результирующего столбца является значением предложения "AS" для * этого столбца, если существует Предложение AS Если предложение AS * отсутствует, имя столбца не указано и может меняться от * одной версии SQLite к другой.

* Возвращает имя N-го столбца набора результатов, возвращаемого SQL.
* заявление pStmt.

**Нативный результат:** `const char *`.

**Форма вызова [`sqlite3_column_name`](../db.lm2#L27759):**

```lm2
db\sql\sqlite3\column_name(input_arg1 input_N)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:94857](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94857) · [sqlite3.h:5167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5167) · [sqlite3.h:5194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5194) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_0990cd1c1bfae190"></a>
## `sqlite3_column_name16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |
| `N` | `int` | — |

**Тип результата LMX:** `const_void_ptr`.

```c
SQLITE_API const void * sqlite3_column_name16 ( sqlite3_stmt * , int N )
```

**Нативный результат:** `const void *`.

**Форма вызова [`sqlite3_column_name16`](../db.lm2#L27771):**

```lm2
db\sql\sqlite3\column_name16(input_arg1 input_N)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:5195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5195) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_6b89285cac853d1b"></a>
## `sqlite3_column_origin_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |
| `arg2` | `int` | — |

**Тип результата LMX:** `const_char_ptr`.

```c
SQLITE_API const char * sqlite3_column_origin_name ( sqlite3_stmt * , int )
```

* Возвращает имя столбца таблицы, из которого получается столбец результата. * NULL возвращается, если столбец результата является выражением, константой или * чем-то еще, что не является однозначной ссылкой на столбец базы данных.

**Нативный результат:** `const char *`.

**Форма вызова [`sqlite3_column_origin_name`](../db.lm2#L27817):**

```lm2
db\sql\sqlite3\column_origin_name(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:94923](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94923) · [sqlite3.h:5243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5243) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_3b6eb13f739f0b31"></a>
## `sqlite3_column_origin_name16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |
| `arg2` | `int` | — |

**Тип результата LMX:** `const_void_ptr`.

```c
SQLITE_API const void * sqlite3_column_origin_name16 ( sqlite3_stmt * , int )
```

**Нативный результат:** `const void *`.

**Форма вызова [`sqlite3_column_origin_name16`](../db.lm2#L27852):**

```lm2
db\sql\sqlite3\column_origin_name16(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:5244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5244) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_0c950e0eba145f54"></a>
## `sqlite3_column_table_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |
| `arg2` | `int` | — |

**Тип результата LMX:** `const_char_ptr`.

```c
SQLITE_API const char * sqlite3_column_table_name ( sqlite3_stmt * , int )
```

* Возвращает имя таблицы, из которой получается столбец результатов. * NULL возвращается, если столбец результата является выражением, константой или * чем-то еще, что не является однозначной ссылкой на столбец базы данных.

**Нативный результат:** `const char *`.

**Форма вызова [`sqlite3_column_table_name`](../db.lm2#L27826):**

```lm2
db\sql\sqlite3\column_table_name(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:94909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94909) · [sqlite3.h:5241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5241) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_06d442d90f15b0a0"></a>
## `sqlite3_column_table_name16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |
| `arg2` | `int` | — |

**Тип результата LMX:** `const_void_ptr`.

```c
SQLITE_API const void * sqlite3_column_table_name16 ( sqlite3_stmt * , int )
```

**Нативный результат:** `const void *`.

**Форма вызова [`sqlite3_column_table_name16`](../db.lm2#L27859):**

```lm2
db\sql\sqlite3\column_table_name16(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:5242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5242) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_e7c2168a0941e6f9"></a>
## `sqlite3_column_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |
| `iCol` | `int` | — |

**Тип результата LMX:** `const_uchar_ptr`.

```c
SQLITE_API const unsigned char * sqlite3_column_text ( sqlite3_stmt * , int iCol )
```

**Нативный результат:** `const unsigned char *`.

**Форма вызова [`sqlite3_column_text`](../db.lm2#L27883):**

```lm2
db\sql\sqlite3\column_text(input_arg1 input_iCol)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:5633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5633) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_84d4fe72f863306f"></a>
## `sqlite3_column_text16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |
| `iCol` | `int` | — |

**Тип результата LMX:** `const_void_ptr`.

```c
SQLITE_API const void * sqlite3_column_text16 ( sqlite3_stmt * , int iCol )
```

**Нативный результат:** `const void *`.

**Форма вызова [`sqlite3_column_text16`](../db.lm2#L27905):**

```lm2
db\sql\sqlite3\column_text16(input_arg1 input_iCol)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:5634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5634) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_752d4f8105100099"></a>
## `sqlite3_column_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |
| `iCol` | `int` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_column_type ( sqlite3_stmt * , int iCol )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_column_type`](../db.lm2#L27950):**

```lm2
db\sql\sqlite3\column_type(input_arg1 input_iCol)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:5638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5638) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_d7c6ba696860c3e9"></a>
## `sqlite3_column_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |
| `iCol` | `int` | — |

**Тип результата LMX:** `@sqlite3_value`.

```c
SQLITE_API sqlite3_value * sqlite3_column_value ( sqlite3_stmt * , int iCol )
```

**Нативный результат:** `sqlite3_value *`.

**Форма вызова [`sqlite3_column_value`](../db.lm2#L27962):**

```lm2
db\sql\sqlite3\column_value(input_arg1 input_iCol)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:5635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5635) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_18b9c5930973fb5a"></a>
## `sqlite3_commit_hook`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Присоединить hook к этой database |
| `arg2` | `sqlite3_commit_hook_arg2_callback` | Функция, вызываемая при каждом commit |
| `arg3` | `@` | Аргумент функции |

**Тип результата LMX:** `@`.

```c
SQLITE_API void * sqlite3_commit_hook ( sqlite3 * , int ( * ) ( void * ) , void * )
```

* CAPI3REF: callback уведомлений о фиксации и откате * METHOD: sqlite3 * * ^Интерфейс sqlite3_commit_hook() регистрирует callback *, которая будет вызываться всякий раз, когда транзакция [COMMIT | совершено]. * ^Любой callback, установленный предыдущим вызовом sqlite3_commit_hook() * для того же соединения с базой данных, переопределяется. * ^Интерфейс sqlite3_rollback_hook() регистрирует callback, * которая будет вызываться всякий раз, когда транзакция [ROLLBACK | откатился назад]. * ^Любой callback, установленный предыдущим вызовом sqlite3_rollback_hook() * для того же соединения с базой данных, переопределяется. * ^argument pArg передается callback. * ^Если callback function фиксации фиксации возвращает ненулевое значение, * тогда фиксация преобразуется в откат. * * ^function sqlite3_commit_hook(D,C,P) и sqlite3_rollback_hook(D,C,P) * возвращают argument P из предыдущего вызова той же function * в том же [подключении к базе данных] D, или NULL для * первого вызова каждой function в D. * * callback фиксации и отката не являются реентерабельными. * Реализация callback не должна делать ничего, что могло бы изменить * соединение с базой данных, вызвавшее callback. Любые действия * по изменению соединения с базой данных должны быть отложены до тех пор, пока * не завершится вызов [sqlite3_step()], который в первую очередь инициировал фиксацию * или откат. * Обратите внимание, что выполнение любых других операторов SQL, включая операторы SELECT, * или простой вызов [sqlite3_prepare_v2()] и [sqlite3_step()] изменит * соединения с базой данных по смыслу "modify" в этом параграфе. * * ^Регистрация function NULL отключает callback. * * ^Когда процедура callback перехватчика фиксации возвращает ноль, операция [COMMIT] * может продолжаться в обычном режиме. ^Если хук фиксации * возвращает ненулевое значение, то [COMMIT] преобразуется в [ROLLBACK]. * ^Хук отката вызывается при откате, который является результатом * хука фиксации, возвращающего ненулевое значение, как и при любом другом откате. * * ^Для целей настоящего API считается, что транзакция была * откатана, если выполняется явный оператор "ROLLBACK" или * ошибка или ограничение вызывают неявный откат. * ^callback отката не вызывается, если транзакция * автоматически откатывается из-за закрытия соединения с базой данных. * * См. также интерфейс [sqlite3_update_hook()].

**Нативный результат:** `void *`.

**Форма вызова [`sqlite3_commit_hook`](../db.lm2#L27493):**

```lm2
db\sql\sqlite3\commit_hook(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:7164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7164) · [sqlite3.h:7211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7211) · [sqlite3.c:190724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190724) · [sqlite3.c:190725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190725) · [sqlite3.c:190726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190726)


<a id="method-capi_5ef40bfcfae99a6b"></a>
## `sqlite3_compileoption_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `N` | `int` | — |

**Тип результата LMX:** `const_char_ptr`.

```c
SQLITE_API const char * sqlite3_compileoption_get ( int N )
```

* Возвращает N-ю string параметра времени компиляции. Если N выходит за пределы диапазона, * верните pointer NULL.

**Нативный результат:** `const char *`.

**Форма вызова [`sqlite3_compileoption_get`](../db.lm2#L24832):**

```lm2
db\sql\sqlite3\compileoption_get(input_N)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:193611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L193611) · [sqlite3.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L217)


<a id="method-capi_741f8af29f4db37b"></a>
## `sqlite3_compileoption_used`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zOptName` | `const_char_ptr` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_compileoption_used ( const char * zOptName )
```

* CAPI3REF: Диагностика параметров компиляции библиотеки времени выполнения * * ^function sqlite3_compileoption_used() возвращает 0 или 1 *, указывая, была ли указанная опция определена * во время компиляции. ^Префикс SQLITE_ может быть опущен в имени опции *, передаваемой в sqlite3_compileoption_used(). * * ^function sqlite3_compileoption_get() позволяет перебирать * список параметров, которые были определены во время компиляции, * возвращая N-ю string параметров времени компиляции. ^Если N выходит за пределы диапазона, * sqlite3_compileoption_get() возвращает pointer NULL. ^Префикс SQLITE_ * опускается во всех string, возвращаемых function * sqlite3_compileoption_get(). * * ^Поддержка диагностических function sqlite3_compileoption_used() * и sqlite3_compileoption_get() может быть опущена путем указания опции * [SQLITE_OMIT_COMPILEOPTION_DIAGS] во время компиляции. * * См. также: function SQL [sqlite_compileoption_used()] и * [sqlite_compileoption_get()] и прагма [compile_options].

* Учитывая имя параметра времени компиляции, верните true, если этот параметр
* использовалось, а в противном случае — false.
*
* Имя может опционально начинаться с "SQLITE_", но с префиксом "SQLITE_".
* не требуется для совпадения.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_compileoption_used`](../db.lm2#L24767):**

```lm2
db\sql\sqlite3\compileoption_used(input_zOptName)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:193575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L193575) · [sqlite3.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L193) · [sqlite3.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L216)


<a id="method-capi_a5057cd117b3f1fc"></a>
## `sqlite3_complete`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sql` | `const_char_ptr` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_complete ( const char * sql )
```

* CAPI3REF: определить, является ли оператор SQL полным * * Эти процедуры полезны во время ввода командной строки, чтобы определить, * является ли введенный в данный момент текст полным оператором SQL или * требуется ли дополнительный ввод перед отправкой текста в * SQLite для синтаксического анализа. ^Процедуры sqlite3_complete(X) и sqlite3_complete16(X) * возвращают 1, если входная строка X представляет собой полный оператор SQL *. ^ Оператор считается * полным, если он заканчивается точкой с запятой и не является префиксом * правильно сформированного оператора CREATE TRIGGER . ^Точки с запятой, встроенные в * строковые литералы, имена идентификаторов в кавычках или комментарии, не являются * независимыми token (они являются частью token, в который они * встроены) и поэтому не считаются признаком завершения оператора. ^Пробелы * и комментарии, следующие за последней точкой с запятой, игнорируются. * * ^Процедуры sqlite3_complete(X) и sqlite3_complete16(X) возвращают 0 *, если оператор неполный. ^Если memory allocation не удалось, возвращается * SQLITE_NOMEM. * * Процедура [sqlite3_incomplete(X)] аналогична [sqlite3_complete(X)] * за исключением того, что sqlite3_incomplete(X) возвращает SQLITE_OK, если входные данные * завершены, SQLITE_EMPTY, если входные данные X полностью состоят из пробелов и/или * комментариев, SQLITE_MISUSE, если X является pointer NULL и другое ненулевое значение *, если X неполный. Ненулевой возврат из * sqlite3_incomplete(X) содержит дополнительную информацию о том, что * необходимо для завершения ввода X. См. комментарий к заголовку * реализации процедуры sqlite3_incomplete() для полного описания * ее ненулевых return value. Интерфейс sqlite3_incomplete(X)* доступен только для UTF-8 text. * * ^Ни одна из этих процедур не выполняет полный анализ операторов SQL и, таким образом, * не обнаружит синтаксически неверный SQL. Они только определяют, * правильно ли * входной текст завершает комментарии, строковые литералы и * идентификаторы в кавычках, и заканчивается ли оператор точкой с запятой. * * ^(Если SQLite не был инициализирован с помощью [sqlite3_initialize()] до * вызова sqlite3_complete16(), то sqlite3_initialize() вызывается * автоматически с помощью sqlite3_complete16(). Если эта инициализация не удалась, * тогда return value из sqlite3_complete16() будет ненулевым * независимо от того, был ли введен входной сигнал или нет. SQL завершен.)^ * * Входной сигнал X для [sqlite3_complete(X)] и [sqlite3_incomplete(X)] * должен быть строкой UTF-8  с нулевым завершением. * * Входные данные для [sqlite3_complete16()] должны быть строкой с нулевым завершением * UTF-16  в собственном byte order.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_complete`](../db.lm2#L24729):**

```lm2
db\sql\sqlite3\complete(input_sql)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:2957](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2957) · [sqlite3.h:3005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3005)


<a id="method-capi_45f24887f6ed43a0"></a>
## `sqlite3_complete16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sql` | `const_void_ptr` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_complete16 ( const void * sql )
```

* Эта процедура аналогична процедуре sqlite3_complete(), описанной * выше, за исключением того, что parameter должен иметь кодировку UTF-16 , а не * UTF-8..

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_complete16`](../db.lm2#L24821):**

```lm2
db\sql\sqlite3\complete16(input_sql)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:188228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L188228) · [sqlite3.h:3006](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3006)


<a id="method-capi_ef68998fd2592423"></a>
## `sqlite3_config`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | — |
| `varargs` | `[]lmx` | — |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_config ( int , ... )
```

* CAPI3REF: Настройка библиотеки SQLite * * Интерфейс sqlite3_config() используется для внесения * глобальных конфигурационных изменений в SQLite с целью настройки SQLite в соответствии с * конкретными потребностями приложения. Для большинства * приложений рекомендуется использовать конфигурацию по умолчанию, поэтому в этой процедуре обычно нет необходимости. Это * предусмотрено для поддержки редких приложений с необычными потребностями. * * Интерфейс sqlite3_config() не является потокобезопасным. Приложение * должно гарантировать, что никакие другие интерфейсы SQLite не будут вызываться другими * thread во время работы sqlite3_config(). * * Первый argument sqlite3_config() — это integer, * [параметр конфигурации], которое определяет * какое свойство SQLite должно быть настроено. Последующие argument * различаются в зависимости от [опции конфигурации] * в первом argument. * * Для большинства вариантов конфигурации интерфейс sqlite3_config() * может быть вызван только перед инициализацией библиотеки с помощью * [sqlite3_initialize()] или после завершения работы с помощью [sqlite3_shutdown()]. * Исключительные параметры конфигурации, которые можно вызвать в любое время *, называются "anytime configuration options". * ^Если sqlite3_config() вызывается после [sqlite3_initialize()] и перед * [sqlite3_shutdown()] с первым argument, который не является параметром конфигурации в любое время *, то вызов sqlite3_config() * вернет SQLITE_MISUSE. * Однако обратите внимание, что ^sqlite3_config() может быть вызван как часть * реализации определяемой приложением [sqlite3_os_init()]. * * ^Если установлен параметр конфигурации, sqlite3_config() возвращает [SQLITE_OK]. * ^Если параметр неизвестен или SQLite не может установить его, * тогда эта процедура возвращает ненулевой [error code].

**Нативный результат:** `int`.

**Форма вызова `sqlite3_config`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [sqlite3.h:1694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L1694) · [sqlite3.h:1729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L1729)


<a id="method-capi_4e030dfc1904c4ae"></a>
## `sqlite3_context_db_handle`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_context` | Контекст выполнения SQL-функции приложения, используемый для её результата, состояния агрегирования и связанных пользовательских данных. |

**Тип результата LMX:** `@sqlite3`.

```c
SQLITE_API sqlite3 * sqlite3_context_db_handle ( sqlite3_context * )
```

* CAPI3REF: Соединение с базой данных для function * METHOD: sqlite3_context * * ^Интерфейс sqlite3_context_db_handle() возвращает копию * pointer на [соединение с базой данных] (первый parameter) * подпрограмм [sqlite3_create_function()] * и [sqlite3_create_function16()], которые изначально * зарегистрировали function, определенную приложением.

* Извлеките пользовательские данные из structure sqlite3_context и верните
* pointer на него.
*
* реализация-OF: R-46798-50301 Интерфейс sqlite3_context_db_handle()
* возвращает копию pointer на соединение с базой данных (первый
* parameter) sqlite3_create_function() и
* Подпрограммы sqlite3_create_function16(), которые изначально зарегистрировали
* function, определяемая приложением.

**Нативный результат:** `sqlite3 *`.

**Форма вызова [`sqlite3_context_db_handle`](../db.lm2#L29138):**

```lm2
db\sql\sqlite3\context_db_handle(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:94286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94286) · [sqlite3.h:6320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6320) · [sqlite3.h:6330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6330) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_f6c428424784cdee"></a>
## `sqlite3_create_collation`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |
| `zName` | `const_char_ptr` | — |
| `eTextRep` | `int` | — |
| `pArg` | `@` | — |
| `xCompare` | `sqlite3_create_collation_xCompare_callback` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_create_collation ( sqlite3 * , const char * zName , int eTextRep , void * pArg , int ( * xCompare ) ( void * , int , const void * , int , const void * ) )
```

* CAPI3REF: определение новых последовательностей сортировки * METHOD: sqlite3 * * ^Эти function добавляют, удаляют или изменяют [сортировку], связанную * с [соединением с базой данных], указанным в качестве первого argument. * * ^Имя сопоставления — это string UTF-8  * для sqlite3_create_collation() и sqlite3_create_collation_v2() * и string UTF-16  в собственном byte order для sqlite3_create_collation16(). * ^Имена parameter сортировки, которые сравниваются равными согласно [sqlite3_strnicmp()], * считаются одним и тем же именем. * * ^(Третий argument (eTextRep) должен быть одной из констант: * <ul> * <li> [SQLITE_UTF8], * <li> [SQLITE_UTF16LE], * <li> [SQLITE_UTF16BE], * <li> [SQLITE_UTF16], or * <li> [SQLITE_UTF16_ALIGNED]. * </ul>)^ * ^argument eTextRep определяет кодировку string, передаваемых * в callback function сортировки, xCompare. * ^[SQLITE_UTF16] и значения [SQLITE_UTF16_ALIGNED] для eTextRep * заставляют string быть UTF16 с собственным byte order * ^Значение [SQLITE_UTF16_ALIGNED] для eTextRep заставляет string начинаться * с четного адреса byte. * * ^Четвертый argument, pArg, представляет собой pointer данных приложения, который передается * в качестве первого argument callback function сортировки. * * ^Пятый argument, xCompare, является pointer на function сортировки. * ^Несколько function сортировки могут быть зарегистрированы с одним и тем же именем, * с разными parameter eTextRep, и SQLite будет использовать ту * function, которая требует наименьшего объема преобразования данных. * ^Если argument xCompare равен NULL, то function сортировки * удаляется. ^Когда все function сортировки с одинаковым именем будут удалены, * эта сортировка больше не будет использоваться. * * ^callback function сортировки вызывается с копией pointer данных приложения pArg * и с двумя string в кодировке, указанной * argument eTextRep. Два integer parameter callback function сортировки * представляют собой длину двух string в byte. function сортировки * должна возвращать integer, которое является отрицательным, нулевым или положительным *, если первая string меньше, равна или больше второй * соответственно. function сопоставления должна всегда возвращать один и тот же ответ * при одних и тех же входных данных. Если две или более function сортировки зарегистрированы * с одним и тем же именем сортировки (с использованием разных значений eTextRep), то все * должны давать эквивалентный ответ при вызове с эквивалентными string. * function сортировки должна подчиняться следующим свойствам для всех * string A, B и C: * * <ol> * <li> If A==B then B==A. * <li> Если A==B и B==C, то A==C. * <li> Если A<B THEN B>A. * <li> Если A<B and B<C then A<C. * </ol> * * Если function сортировки не соответствует любому из вышеуказанных ограничений и эта * function сортировки зарегистрирована и используется, то поведение SQLite * не определено. * * ^sqlite3_create_collation_v2() работает аналогично sqlite3_create_collation() * с тем дополнением, что callback xDestroy вызывается для pArg, * когда function сортировки удаляется. * ^function сортировки удаляются, когда они переопределяются последующими * вызовами function создания сортировки или когда * [соединение с базой данных] закрывается с помощью [sqlite3_close()]. * * ^callback xDestroy — это <u>not</u>, вызываемый в случае сбоя function * sqlite3_create_collation_v2(). Приложения, которые вызывают * sqlite3_create_collation_v2() с argument, отличным от NULL xDestroy Zargument, должны * проверять код возврата и удалять pointer данных приложения * самостоятельно, а не ожидать, что SQLite справится с этим за них. * Он отличается от любого другого интерфейса SQLite. Несогласованность * досадна, но ее нельзя изменить, не нарушив * обратную совместимость. * * См. также: [sqlite3_collation_needed()] и [sqlite3_collation_needed16()].

* Зарегистрируйте новую последовательность сопоставления с handle базы данных db.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_create_collation`](../db.lm2#L26048):**

```lm2
db\sql\sqlite3\create_collation(input_arg1 input_zName input_eTextRep input_pArg input_xCompare)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:192160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192160) · [sqlite3.h:6688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6688) · [sqlite3.h:6769](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6769) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_3a8d729435fd0530"></a>
## `sqlite3_create_collation16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |
| `zName` | `const_void_ptr` | — |
| `eTextRep` | `int` | — |
| `pArg` | `@` | — |
| `xCompare` | `sqlite3_create_collation16_xCompare_callback` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_create_collation16 ( sqlite3 * , const void * zName , int eTextRep , void * pArg , int ( * xCompare ) ( void * , int , const void * , int , const void * ) )
```

* Зарегистрируйте новую последовательность сопоставления с handle базы данных db.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_create_collation16`](../db.lm2#L26438):**

```lm2
db\sql\sqlite3\create_collation16(input_arg1 input_zName input_eTextRep input_pArg input_xCompare)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:192198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192198) · [sqlite3.h:6784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6784) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_5682692c21a93532"></a>
## `sqlite3_create_collation_v2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |
| `zName` | `const_char_ptr` | — |
| `eTextRep` | `int` | — |
| `pArg` | `@` | — |
| `xCompare` | `sqlite3_create_collation_v2_xCompare_callback` | — |
| `xDestroy` | `sqlite3_create_collation_v2_xDestroy_callback` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_create_collation_v2 ( sqlite3 * , const char * zName , int eTextRep , void * pArg , int ( * xCompare ) ( void * , int , const void * , int , const void * ) , void ( * xDestroy ) ( void * ) )
```

* Зарегистрируйте новую последовательность сопоставления с handle базы данных db.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_create_collation_v2`](../db.lm2#L26025):**

```lm2
db\sql\sqlite3\create_collation_v2(input_arg1 input_zName input_eTextRep input_pArg input_xCompare input_xDestroy)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:192173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192173) · [sqlite3.h:6776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6776) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_b0e2c4b8eee4cad2"></a>
## `sqlite3_create_filename`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zDatabase` | `const_char_ptr` | — |
| `zJournal` | `const_char_ptr` | — |
| `zWal` | `const_char_ptr` | — |
| `nParam` | `int` | — |
| `azParam` | `const_char_ptr_ptr` | — |

**Тип результата LMX:** `sqlite3_filename`.

```c
SQLITE_API sqlite3_filename sqlite3_create_filename ( const char * zDatabase , const char * zJournal , const char * zWal , int nParam , const char * * azParam )
```

* CAPI3REF: Создание и удаление имен файлов VFS * * Эти интерфейсы предоставляются для использования реализациями [VFS shim] и * бесполезны вне этого context. * * sqlite3_create_filename(D,J,W,N,P) выделяет memory для хранения версии * имени файла базы данных D с соответствующим файлом журнала J и файла WAL W и * array P из N URI пар ключ/значение. Результатом * sqlite3_create_filename(D,J,W,N,P) является pointer на имя файла базы данных, который * можно безопасно передать таким процедурам, как: * <ul> * <li> [sqlite3_uri_parameter()], * <li> [sqlite3_uri_boolean()], * <li> [sqlite3_uri_int64()], * <li> [sqlite3_uri_key()], * <li> [sqlite3_filename_database()], * <li> [sqlite3_filename_journal()], or * <li> [sqlite3_filename_wal()]. * </ul> * . Если происходит ошибка распределения memory, sqlite3_create_filename() может * вернуть pointer NULL. memory, полученная из sqlite3_create_filename(X) *, должна быть освобождена соответствующим вызовом sqlite3_free_filename(Y). * * parameter P в sqlite3_create_filename(D,J,W,N,P) должен быть array * pointer 2*N на string. Каждая пара pointer в этом array * соответствует ключу и значению parameter запроса. parameter P может быть pointer NULL *, если N равно нулю. Ни один из pointer 2*N в array P не может быть * pointer NULL, а pointer ключей не должны быть пустыми string. * Ни один из parameter D, J или W для sqlite3_create_filename(D,J,W,N,P) не может * быть pointer NULL, хотя они могут быть пустыми string. * * Подпрограмма sqlite3_free_filename(Y) освобождает memory allocation, * ранее полученное из sqlite3_create_filename(). Вызов * sqlite3_free_filename(Y), где Y — pointer NULL, является безобидным бездействием. * * Если parameter Y для sqlite3_free_filename(Y) отличается от * pointer NULL или pointer, полученного ранее из * sqlite3_create_filename(), то могут произойти такие плохие вещи, как * повреждение heap или сбои сегментов. Значение Y не следует * использовать снова после вызова sqlite3_free_filename(Y). Это означает, * что если [sqlite3_vfs.xOpen()] method VFS был вызван с использованием Y, * то соответствующий [sqlite3_module.xClose() method также должен быть * вызван до вызова sqlite3_free_filename(Y).

* Выделите memory для хранения имен базы данных, файла журнала, файла WAL,
* и parameter запроса.  Возвращенный pointer действителен для использования
* sqlite3_filename_database() и sqlite3_uri_parameter() и связанные с ними
* function.
*
* Расположение memory должно быть совместимо с тем, которое генерирует пейджер.
* и ожидается sqlite3_uri_parameter() и databaseName().

**Нативный результат:** `sqlite3_filename`.

**Форма вызова [`sqlite3_create_filename`](../db.lm2#L24944):**

```lm2
db\sql\sqlite3\create_filename(input_zDatabase input_zJournal input_zWal input_nParam input_azParam)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:193234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L193234) · [sqlite3.h:4163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4163) · [sqlite3.h:4208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4208)


<a id="method-capi_d132d1088f54f0e9"></a>
## `sqlite3_create_function`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |
| `zFunctionName` | `const_char_ptr` | — |
| `nArg` | `int` | — |
| `eTextRep` | `int` | — |
| `pApp` | `@` | — |
| `xFunc` | `sqlite3_create_function_xFunc_callback` | — |
| `xStep` | `sqlite3_create_function_xStep_callback` | — |
| `xFinal` | `sqlite3_create_function_xFinal_callback` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_create_function ( sqlite3 * db , const char * zFunctionName , int nArg , int eTextRep , void * pApp , void ( * xFunc ) ( sqlite3_context * , int , sqlite3_value * * ) , void ( * xStep ) ( sqlite3_context * , int , sqlite3_value * * ) , void ( * xFinal ) ( sqlite3_context * ) )
```

* CAPI3REF: Создать или переопределить function SQL * KEYWORDS: {процедуры создания function} * METHOD: sqlite3 * * ^Эти function (совместно известные как "function creation routines") * используются для добавления SQL function или агрегатов или для переопределения поведения * существующих function или агрегатов SQL. Единственными различиями между * тремя подпрограммами "sqlite3_create_function*" являются кодировка текста, * ожидаемая для второго parameter (имя создаваемой function), а также наличие или отсутствие callback деструктора для * pointer данных приложения. function sqlite3_create_window_function() * аналогична, но позволяет пользователю предоставлять дополнительные callback, * необходимые для [агрегированных оконных function]. * * ^Первый parameter — это [соединение с базой данных], к которому необходимо добавить function SQL *. ^Если приложение использует более одного * соединения с базой данных, то определяемые приложением function SQL необходимо * добавить к каждому соединению с базой данных отдельно. * * ^Второй parameter — это имя function SQL, которую необходимо создать или * переопределить. ^Длина имени ограничена byte 255 в представлении UTF-8 * , за исключением нулевого терминатора. ^Обратите внимание, что предельная длина имени * указана в UTF-8 byte, а не в символах или UTF-16 byte. * ^Любая попытка создать function с более длинным именем * приведет к возврату [SQLITE_MISUSE]. * * ^Третий parameter (nArg) * — это количество argument, которые принимает function SQL или * агрегат. ^Если этот parameter равен -1, то function SQL или * агрегат может принимать любое количество argument между 0 и пределом, * установленным [sqlite3_limit]([SQLITE_LIMIT_FUNCTION_ARG]). . Если третий * parameter меньше -1 или больше 127, тогда поведение * не определено. * * ^Четвертый parameter, eTextRep, определяет, что * [SQLITE_UTF8 | кодировка текста] эта function SQL предпочитает * свои parameter. Приложение должно установить для этого parameter значение * [SQLITE_UTF16LE], если реализация function вызывает * [sqlite3_value_text16le()] на входе, или [SQLITE_UTF16BE], если * реализация вызывает [sqlite3_value_text16be()] на входе, или * [SQLITE_UTF16], если используется [sqlite3_value_text16()], или [SQLITE_UTF8] * иначе. ^Одну и ту же function SQL можно зарегистрировать несколько раз, используя * разные предпочтительные кодировки текста, с разными реализациями * для каждой кодировки. * ^Если доступно несколько реализаций одной и той же function, SQLite * выберет ту, которая требует наименьшего объема преобразования данных. * * ^Четвертый parameter может быть дополнительно объединён побитовой операцией OR с [SQLITE_DETERMINISTIC] *, чтобы указать, что function всегда будет возвращать один и тот же результат при * одних и тех же входных данных в одном операторе SQL. Большинство function SQL * являются детерминированными. Встроенная function [random()] SQL является примером * function, которая не является детерминированной. Планировщик запросов SQLite может * выполнять дополнительную оптимизацию детерминированных function, поэтому использование * flag [SQLITE_DETERMINISTIC] рекомендуется там, где это возможно. * * ^Четвертый parameter также может дополнительно включать flag [SQLITE_DIRECTONLY] *, который, если он присутствует, предотвращает вызов function из * внутри VIEW, TRIGGER, ограничений CHECK, сгенерированных выражений столбцов, * индексных выражений или предложения WHERE частичных index. * * Для обеспечения максимальной безопасности flag [SQLITE_DIRECTONLY] рекомендуется * для всех определяемых приложением function SQL, которые не нужно * использовать внутри триггеров, представлений, ограничений CHECK или других элементов * схемы базы данных. Этот flag особенно рекомендуется для function SQL *, которые имеют побочные эффекты или раскрывают внутреннее состояние приложения. * Без этого flag злоумышленник может изменить схему * файла базы данных, включив в нее вызовы function с parameter, * выбранными злоумышленником, которые приложение затем выполнит, * когда файл базы данных будет открыт и прочитан. * * ^(Пятый parameter представляет собой произвольный pointer. Реализация function * может получить доступ к этому pointer с помощью [sqlite3_user_data()].)^ * * ^Шестой, седьмой и восьмой parameter, передаваемые трем * function "sqlite3_create_function*", xFunc, xStep  и xFinal, являются * pointer на function языка C, которые реализуют SQL function или * агрегат. ^ Скалярная function SQL требует реализации только callback xFunc *; pointer NULL должны передаваться как parameter xStep и xFinal *. ^Агрегатная function SQL требует реализации xStep *, а для xFunc должен быть передан pointer xFinal и NULL. ^Чтобы удалить существующую * function или агрегат SQL, передайте pointer NULL для всех трех callback * function. * * ^Шестой, седьмой, восьмой и девятый parameter (xStep, xFinal, xValue *  и xInverse), передаваемые в sqlite3_create_window_function, являются pointer на * callback языка C, реализующие новую function. xStep и xFinal * оба должны быть отличными от NULL. xValue , а xInverse могут быть либо NULL, * в этом случае создается обычная агрегатная function, либо обе должны быть * отличными от NULL, и в этом случае новая function может использоваться либо как агрегатная *, либо как агрегатная оконная function. Более подробную информацию о реализации * агрегатных оконных function можно найти * в [пользовательских оконных function|доступно здесь]. * * ^(Если последний parameter sqlite3_create_function_v2() или * sqlite3_create_window_function() не NULL, то это деструктор для * pointer данных приложения. Деструктор вызывается, когда function * удаляется, либо при перегрузке, либо при закрытии соединения с базой данных *.)^ ^Деструктор также вызывается, если вызывается * sqlite3_create_function_v2() завершается с ошибкой. ^При вызове callback деструктора * ему передается единственный argument, который является копией pointer данных приложения, * который был пятым parameter для sqlite3_create_function_v2(). * * ^Допускается зарегистрировать несколько реализаций одних и тех же * function с одним и тем же именем, но либо с разным количеством * argument, либо с разными предпочтительными кодировками текста. ^SQLite будет использовать * реализацию, которая наиболее точно соответствует способу использования * function SQL. ^Реализация function с неотрицательным * parameter nArg лучше подходит, чем реализация function с * отрицательным nArg. ^function, в которой предпочтительная кодировка текста * соответствует кодировке базы данных, * лучше соответствует, чем function, в которой кодировка отличается. * ^function, в которой разница в кодировке * находится между UTF16le и UTF16be *, является более близким соответствием, чем function, в которой разница в кодировке * находится между UTF8 и UTF16. * * ^Встроенные function могут быть перегружены новыми function, определяемыми приложением. * * ^function, определяемая приложением, может вызывать другие * интерфейсы SQLite. Однако такие вызовы не должны * закрывать соединение с базой данных, а также завершать или сбрасывать подготовленный * оператор, в котором выполняется function.

* Создание новых пользовательских function.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_create_function`](../db.lm2#L25953):**

```lm2
db\sql\sqlite3\create_function(input_db input_zFunctionName input_nArg input_eTextRep input_pApp input_xFunc input_xStep input_xFinal)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:190500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190500) · [sqlite3.h:5708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5708) · [sqlite3.h:5831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5831) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_cb1c3cb3c8181415"></a>
## `sqlite3_create_function16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |
| `zFunctionName` | `const_void_ptr` | — |
| `nArg` | `int` | — |
| `eTextRep` | `int` | — |
| `pApp` | `@` | — |
| `xFunc` | `sqlite3_create_function16_xFunc_callback` | — |
| `xStep` | `sqlite3_create_function16_xStep_callback` | — |
| `xFinal` | `sqlite3_create_function16_xFinal_callback` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_create_function16 ( sqlite3 * db , const void * zFunctionName , int nArg , int eTextRep , void * pApp , void ( * xFunc ) ( sqlite3_context * , int , sqlite3_value * * ) , void ( * xStep ) ( sqlite3_context * , int , sqlite3_value * * ) , void ( * xFinal ) ( sqlite3_context * ) )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_create_function16`](../db.lm2#L26418):**

```lm2
db\sql\sqlite3\create_function16(input_db input_zFunctionName input_nArg input_eTextRep input_pApp input_xFunc input_xStep input_xFinal)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:5841](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5841) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_a454d992d93140a2"></a>
## `sqlite3_create_function_v2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |
| `zFunctionName` | `const_char_ptr` | — |
| `nArg` | `int` | — |
| `eTextRep` | `int` | — |
| `pApp` | `@` | — |
| `xFunc` | `sqlite3_create_function_v2_xFunc_callback` | — |
| `xStep` | `sqlite3_create_function_v2_xStep_callback` | — |
| `xFinal` | `sqlite3_create_function_v2_xFinal_callback` | — |
| `xDestroy` | `sqlite3_create_function_v2_xDestroy_callback` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_create_function_v2 ( sqlite3 * db , const char * zFunctionName , int nArg , int eTextRep , void * pApp , void ( * xFunc ) ( sqlite3_context * , int , sqlite3_value * * ) , void ( * xStep ) ( sqlite3_context * , int , sqlite3_value * * ) , void ( * xFinal ) ( sqlite3_context * ) , void ( * xDestroy ) ( void * ) )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_create_function_v2`](../db.lm2#L25924):**

```lm2
db\sql\sqlite3\create_function_v2(input_db input_zFunctionName input_nArg input_eTextRep input_pApp input_xFunc input_xStep input_xFinal input_xDestroy)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:5851](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5851) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_33f58545b6168db9"></a>
## `sqlite3_create_module`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | SQLite connection для регистрации module |
| `zName` | `const_char_ptr` | Имя module |
| `p` | `@const_sqlite3_module` | Методы module |
| `pClientData` | `@` | Client data для xCreate/xConnect |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_create_module ( sqlite3 * db , const char * zName , const sqlite3_module * p , void * pClientData )
```

* CAPI3REF: Регистрация реализации виртуальной таблицы * METHOD: sqlite3 * * ^Эти процедуры используются для регистрации нового имени [модуля виртуальной таблицы]. * ^Имена модулей должны быть зарегистрированы перед * созданием новой [виртуальной таблицы] с использованием модуля и перед использованием * уже существующей [виртуальной таблицы] для модуля. * * ^Имя модуля регистрируется в [подключении к базе данных], указанном * первым parameter. ^Имя модуля задается вторым parameter *. ^Третий parameter — это pointer на * реализацию [модуля виртуальной таблицы]. ^Четвертый * parameter — это произвольный pointer данных клиента, который передается * в method [xCreate] и [xConnect] модуля виртуальной таблицы * при создании или повторной инициализации новой виртуальной таблицы. * * ^Интерфейс sqlite3_create_module_v2() имеет пятый parameter, который * является pointer на деструктор для pClientData. ^SQLite * вызовет function деструктора (если это не NULL), когда SQLite * больше не нуждается в pointer pClientData. ^Деструктор также будет * вызван в случае сбоя вызова sqlite3_create_module_v2(). * ^Интерфейс sqlite3_create_module() * эквивалентен sqlite3_create_module_v2() с деструктором NULL *. * * ^Если третий parameter (pointer на object sqlite3_module) равен * NULL, то новый модуль не создается, а все существующие модули с * таким же именем удаляются. * * См. также: [sqlite3_drop_modules()]

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_create_module`](../db.lm2#L26172):**

```lm2
db\sql\sqlite3\create_module(input_db input_zName input_p input_pClientData)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:7984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7984) · [sqlite3.h:8016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8016) · [sqlite3.c:8338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L8338) · [sqlite3.c:8340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L8340) · [sqlite3.c:8341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L8341) · [sqlite3.c:8339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L8339)


<a id="method-capi_9eb114e65b7ef038"></a>
## `sqlite3_create_module_v2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | SQLite connection для регистрации module |
| `zName` | `const_char_ptr` | Имя module |
| `p` | `@const_sqlite3_module` | Методы module |
| `pClientData` | `@` | Client data для xCreate/xConnect |
| `xDestroy` | `sqlite3_create_module_v2_xDestroy_callback` | Функция destructor для module |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_create_module_v2 ( sqlite3 * db , const char * zName , const sqlite3_module * p , void * pClientData , void ( * xDestroy ) ( void * ) )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_create_module_v2`](../db.lm2#L26190):**

```lm2
db\sql\sqlite3\create_module_v2(input_db input_zName input_p input_pClientData input_xDestroy)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:8022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8022) · [sqlite3.c:8344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L8344) · [sqlite3.c:8346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L8346) · [sqlite3.c:8347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L8347) · [sqlite3.c:8348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L8348) · [sqlite3.c:8345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L8345)


<a id="method-capi_4b7674e6e82f4ae7"></a>
## `sqlite3_create_window_function`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |
| `zFunctionName` | `const_char_ptr` | — |
| `nArg` | `int` | — |
| `eTextRep` | `int` | — |
| `pApp` | `@` | — |
| `xStep` | `sqlite3_create_window_function_xStep_callback` | — |
| `xFinal` | `sqlite3_create_window_function_xFinal_callback` | — |
| `xValue` | `sqlite3_create_window_function_xValue_callback` | — |
| `xInverse` | `sqlite3_create_window_function_xInverse_callback` | — |
| `xDestroy` | `sqlite3_create_window_function_xDestroy_callback` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_create_window_function ( sqlite3 * db , const char * zFunctionName , int nArg , int eTextRep , void * pApp , void ( * xStep ) ( sqlite3_context * , int , sqlite3_value * * ) , void ( * xFinal ) ( sqlite3_context * ) , void ( * xValue ) ( sqlite3_context * ) , void ( * xInverse ) ( sqlite3_context * , int , sqlite3_value * * ) , void ( * xDestroy ) ( void * ) )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_create_window_function`](../db.lm2#L25982):**

```lm2
db\sql\sqlite3\create_window_function(input_db input_zFunctionName input_nArg input_eTextRep input_pApp input_xStep input_xFinal input_xValue input_xInverse input_xDestroy)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:5862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5862) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_a92a59cf42644af1"></a>
## `sqlite3_data_count`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStmt` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_data_count ( sqlite3_stmt * pStmt )
```

* CAPI3REF: Количество столбцов в наборе результатов * METHOD: sqlite3_stmt * * ^Интерфейс sqlite3_data_count(P) возвращает количество столбцов в * текущей строке набора результатов [подготовленного оператора] P. * ^Если подготовленный оператор P не имеет результатов, готовых к возврату * (через вызовы [sqlite3_column_int | sqlite3_column()] семейства * интерфейсов), тогда sqlite3_data_count(P) возвращает 0. * ^Процедура sqlite3_data_count(P) также возвращает 0, если P является pointer NULL. * ^Подпрограмма sqlite3_data_count(P) возвращает 0, если предыдущий вызов * [sqlite3_step](P) вернул [SQLITE_DONE]. ^ sqlite3_data_count(P) * вернет ненулевое значение, если предыдущий вызов [sqlite3_step](P) вернул * [SQLITE_ROW], за исключением случая [PRAGMA incremental_vacuum] * , где он всегда возвращает ноль, поскольку каждый шаг этой многошаговой * прагмы возвращает 0 столбцов данных. * * См. также: [sqlite3_column_count()]

* Возвращает количество значений, доступных в текущей строке
* в данный момент выполняется оператор pStmt.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_data_count`](../db.lm2#L29447):**

```lm2
db\sql\sqlite3\data_count(input_pStmt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:94583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94583) · [sqlite3.h:5363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5363) · [sqlite3.h:5382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5382) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_3b728c6261415403"></a>
## `sqlite3_database_file_object`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const_char_ptr` | — |

**Тип результата LMX:** `@sqlite3_file`.

```c
SQLITE_API sqlite3_file * sqlite3_database_file_object ( const char * )
```

* CAPI3REF: файл базы данных, соответствующий журналу * * ^Если X — имя файла журнала отката или режима WAL, который * передается в method xOpen [sqlite3_vfs], то * sqlite3_database_file_object(X) возвращает pointer на [sqlite3_file] * object, представляющий основной файл базы данных. * * Эта процедура предназначена для использования только в пользовательских реализациях * [VFS]. Это не универсальный интерфейс. * argument sqlite3_file_object(X) должен быть pointer имени файла, * который был передан в [sqlite3_vfs].xOpen method, где parameter flags для xOpen содержит один из bit * [SQLITE_OPEN_MAIN_JOURNAL] или [SQLITE_OPEN_WAL]. Любое другое использование * этой процедуры приводит к неопределенному и, возможно, нежелательному * поведению.

* Возвращает sqlite3_file для основной базы данных с учетом имени.
* соответствующего WAL или имени журнала, переданного в
* xOpen.

**Нативный результат:** `sqlite3_file *`.

**Форма вызова [`sqlite3_database_file_object`](../db.lm2#L24716):**

```lm2
db\sql\sqlite3\database_file_object(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:64106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L64106) · [sqlite3.h:4144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4144) · [sqlite3.h:4161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4161)


<a id="method-capi_ff01cf500b14c235"></a>
## `sqlite3_db_cacheflush`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_db_cacheflush ( sqlite3 * )
```

* CAPI3REF: Сбрасывать cache на диск в середине транзакции * METHOD: sqlite3 * * ^Если транзакция записи открыта в [подключении к базе данных] D, когда вызывается интерфейс * [sqlite3_db_cacheflush(D)], все грязные * страницы в пейджерном cache, которые в данный момент не используются, записываются * на диск. Грязная страница может использоваться, если курсор базы данных, созданный * активным оператором SQL, читает ее, или если это страница 1 файла базы данных * (страница 1 всегда равна "in use"). ^Интерфейс [sqlite3_db_cacheflush(D)] * очищает cache для всех схем - "main", "temp",  и * любых [присоединённых] баз данных. * * ^Если этой function необходимо получить дополнительные lock базы данных, прежде чем грязные страницы * могут быть сброшены на диск, она так и делает. ^Если эти lock невозможно получить * немедленно и настроен callback обработчика занятости, он вызывается * обычным способом. ^Если требуемая lock по-прежнему не может быть получена, то * база данных пропускается и предпринимается попытка очистить все грязные страницы, * принадлежащие следующей (если есть) базе данных. ^Если какие-либо базы данных пропускаются * из-за невозможности получения блокировок, но при этом не возникает никакой другой ошибки, эта * function возвращает SQLITE_BUSY. * * ^Если при сбросе грязных страниц на диск возникает какая-либо другая ошибка (например, * ошибка IO или нехватка memory), то обработка * прекращается и вызывающему объекту немедленно возвращается SQLite [error code]. * * ^Иначе, если ошибок не возникает, [sqlite3_db_cacheflush()] возвращает SQLITE_OK. * * ^Эта function не устанавливает error code handle базы данных или сообщение, * возвращаемое function [sqlite3_errcode()] и [sqlite3_errmsg()].

* Очистите все грязные страницы в cache пейджера для любой подключенной базы данных.
* на диск.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_db_cacheflush`](../db.lm2#L28834):**

```lm2
db\sql\sqlite3\db_cacheflush(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:189285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L189285) · [sqlite3.h:10857](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10857) · [sqlite3.h:10888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10888) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_807cf0845ec7fe13"></a>
## `sqlite3_db_config`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |
| `op` | `int` | — |
| `varargs` | `[]lmx` | — |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_db_config ( sqlite3 * , int op , ... )
```

* CAPI3REF: Настройка подключений к базе данных * METHOD: sqlite3 * * Интерфейс sqlite3_db_config() используется для внесения * изменений конфигурации в [соединение с базой данных]. Интерфейс аналогичен * [sqlite3_config()] за исключением того, что изменения применяются к одному * [подключению к базе данных] (указанному в первом argument). * * Вторым argument sqlite3_db_config(D,V,...) является * [SQLITE_DBCONFIG_LOOKASIDE | глагол конфигурации] — integer код *, указывающий, какой аспект [соединения с базой данных] настраивается. * Последующие argument различаются в зависимости от глагола конфигурации. * * ^Вызовы sqlite3_db_config() возвращают SQLITE_OK тогда и только тогда, * если вызов считается успешным.

**Нативный результат:** `int`.

**Форма вызова `sqlite3_db_config`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [sqlite3.h:1731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L1731) · [sqlite3.h:1748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L1748) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_8fbf4fc0ef0a09ef"></a>
## `sqlite3_db_filename`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |
| `zDbName` | `const_char_ptr` | — |

**Тип результата LMX:** `sqlite3_filename`.

```c
SQLITE_API sqlite3_filename sqlite3_db_filename ( sqlite3 * db , const char * zDbName )
```

* CAPI3REF: Возвращает имя файла для подключения к базе данных * METHOD: sqlite3 * * ^Интерфейс sqlite3_db_filename(D,N) возвращает pointer на имя файла, * связанное с базой данных N соединения D. * ^Если к базе данных * соединения D нет присоединенной базы данных N, или если база данных N является временной базой данных или базой данных в memory, то * эта function вернет либо a pointer NULL или пустая string. * * ^Строковое значение, возвращаемое этой подпрограммой, принадлежит и управляется * соединением с базой данных. ^Значение будет действительным до тех пор, пока база данных N * не будет обновлена ​​[DETACH] или пока не закроется соединение с базой данных. * * ^Имя файла, возвращаемое этой function, является результатом * xFullPathname method [VFS]. ^Другими словами, имя файла * будет абсолютным путем, даже если имя файла, * использованное для открытия базы данных, изначально было URI или относительным путем. * * Если pointer имени файла, возвращаемый этой подпрограммой, не NULL, то его * можно использовать в качестве входного parameter имени файла для следующих подпрограмм: * <ul> * <li> [sqlite3_uri_parameter()] * <li> [sqlite3_uri_boolean()] * <li> [sqlite3_uri_int64()] * <li> [sqlite3_filename_database()] * <li> [sqlite3_filename_journal()] * <li> [sqlite3_filename_wal()] * </ul>

* Возвращает имя файла базы данных, связанного с базой данных.
* соединение.

**Нативный результат:** `sqlite3_filename`.

**Форма вызова [`sqlite3_db_filename`](../db.lm2#L25774):**

```lm2
db\sql\sqlite3\db_filename(input_db input_zDbName)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:193405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L193405) · [sqlite3.h:7055](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7055) · [sqlite3.h:7085](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7085) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_ee27609a8233fe47"></a>
## `sqlite3_db_handle`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |

**Тип результата LMX:** `@sqlite3`.

```c
SQLITE_API sqlite3 * sqlite3_db_handle ( sqlite3_stmt * )
```

* CAPI3REF: Найдите handle базы данных подготовленного оператора * METHOD: sqlite3_stmt * * ^Интерфейс sqlite3_db_handle возвращает handle [подключения к базе данных], * которому принадлежит [подготовленный оператор]. ^[Соединение с базой данных] *, возвращаемое sqlite3_db_handle, - это то же самое [соединение с базой данных] *, которое было первым argument * для вызова [sqlite3_prepare_v2()] (или его вариантов), который использовался для * создания оператора в первую очередь.

* Возвращает handle базы данных sqlite3*, которому передан подготовленный оператор.
* в argument принадлежит.  Это тот же handle базы данных, который был
* первый argument функции sqlite3_prepare(), который использовался для создания
* утверждение на первом месте.

**Нативный результат:** `sqlite3 *`.

**Форма вызова [`sqlite3_db_handle`](../db.lm2#L29391):**

```lm2
db\sql\sqlite3\db_handle(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:95362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95362) · [sqlite3.h:7020](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7020) · [sqlite3.h:7031](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7031) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_8467ada5f9df7b03"></a>
## `sqlite3_db_mutex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |

**Тип результата LMX:** `@sqlite3_mutex`.

```c
SQLITE_API sqlite3_mutex * sqlite3_db_mutex ( sqlite3 * )
```

* CAPI3REF: Получить mutex для соединения с базой данных * METHOD: sqlite3 * * ^Этот интерфейс возвращает pointer на object [sqlite3_mutex], который * сериализует доступ к [подключению к базе данных], указанному в argument, * когда [режим потоковой передачи] является сериализованным. * ^Если [режим thread] — «Однопоточный» или «Многопоточный», то эта * процедура возвращает pointer NULL.

* Возвращает mutex, связанный с подключением к базе данных.

**Нативный результат:** `sqlite3_mutex *`.

**Форма вызова [`sqlite3_db_mutex`](../db.lm2#L28927):**

```lm2
db\sql\sqlite3\db_mutex(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:189248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L189248) · [sqlite3.h:8656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8656) · [sqlite3.h:8666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8666) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_053651a828523ed2"></a>
## `sqlite3_db_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |
| `N` | `int` | — |

**Тип результата LMX:** `const_char_ptr`.

```c
SQLITE_API const char * sqlite3_db_name ( sqlite3 * db , int N )
```

* CAPI3REF: возврат имени схемы для подключения к базе данных * METHOD: sqlite3 * * ^Интерфейс sqlite3_db_name(D,N) возвращает pointer на имя схемы * для N-й базы данных при подключении к базе данных D или pointer NULL, если N * находится вне диапазона. Значение N 0 означает основной файл базы данных. N в 1 — это * схема "temp". Большие значения N соответствуют различным базам данных ATTACH-ed*. * * Пространство для хранения string, возвращаемой sqlite3_db_name(), управляется * самим SQLite. string может быть освобождена любой операцией, * изменяющей схему, включая [ATTACH] или [DETACH] или вызовами * [sqlite3_serialize()] или [sqlite3_deserialize()], даже операциями, которые * происходят в другом thread. Приложения, которым необходимо * запоминать string в течение длительного времени, должны создать собственную копию. Приложения, которые * обращаются к одному и тому же соединению с базой данных одновременно в нескольких * thread, должны защищать вызовы этого API mutex и создавать собственную * частную копию результата перед освобождением mutex.

* Возвращает имя N-й схемы базы данных.  Верните NULL, если N отсутствует.
* дальности.

**Нативный результат:** `const char *`.

**Форма вызова [`sqlite3_db_name`](../db.lm2#L26910):**

```lm2
db\sql\sqlite3\db_name(input_db input_N)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:193385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L193385) · [sqlite3.h:7033](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7033) · [sqlite3.h:7053](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7053) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_cd46868aab6f2840"></a>
## `sqlite3_db_readonly`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |
| `zDbName` | `const_char_ptr` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_db_readonly ( sqlite3 * db , const char * zDbName )
```

* CAPI3REF: определяет, доступна ли база данных read-only * METHOD: sqlite3 * * ^Интерфейс sqlite3_db_readonly(D,N) возвращает 1, если база данных N * соединения D доступна read-only, 0, если она доступна для чтения/записи, или -1, если N не является * именем базы данных в соединении D.

* Возвращайте 1, если база данных доступна read-only, или 0, если чтение/запись.  Верните -1, если
* такой базы данных не существует.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_db_readonly`](../db.lm2#L25758):**

```lm2
db\sql\sqlite3\db_readonly(input_db input_zDbName)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:193421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L193421) · [sqlite3.h:7087](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7087) · [sqlite3.h:7095](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7095) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_b467eea7e8963018"></a>
## `sqlite3_db_release_memory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_db_release_memory ( sqlite3 * )
```

* CAPI3REF: Свободная memory, используемая подключением к базе данных * METHOD: sqlite3 * * ^Интерфейс sqlite3_db_release_memory(D) пытается освободить как можно больше heap * memory от подключения к базе данных D. В отличие от * интерфейса [sqlite3_release_memory()], этот интерфейс действует даже * во время компиляции [SQLITE_ENABLE_MEMORY_MANAGEMENT] опция * опущена. * * См. также: [sqlite3_release_memory()]

* Освободите как можно больше memory из данной базы данных.
* соединение.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_db_release_memory`](../db.lm2#L28844):**

```lm2
db\sql\sqlite3\db_release_memory(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:189261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L189261) · [sqlite3.h:7405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7405) · [sqlite3.h:7417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7417) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_3a057499e65c4bea"></a>
## `sqlite3_db_status`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Database connection, status которого запрашивается |
| `op` | `int` | Команда запроса status |
| `pCur` | `@int` | Здесь записывается текущее значение |
| `pHiwtr` | `@int` | Здесь записывается high-water mark |
| `resetFlg` | `int` | Сбросить high-water mark, если true |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_db_status ( sqlite3 * , int op , int * pCur , int * pHiwtr , int resetFlg )
```

* CAPI3REF: Статус подключения к базе данных * METHOD: sqlite3 * * ^Этот интерфейс используется для получения информации о состоянии выполнения * об одном [подключении к базе данных]. ^Первый argument * — это object подключения к базе данных, который будет запрошен. ^Второй argument * представляет собой integer константу, взятую из набора * [опций SQLITE_DBSTATUS], которая * определяет запрашиваемый parameter. Набор * [опций SQLITE_DBSTATUS], вероятно, * будет расширяться в будущих выпусках SQLite. * * ^Текущее значение запрошенного parameter записывается в *pCur *, а максимальное мгновенное значение записывается в *pHiwtr. ^ Если * resetFlg истинно, то максимальное мгновенное значение * сбрасывается до текущего значения. * * ^Программа sqlite3_db_status() возвращает SQLITE_OK в случае успеха и * ненулевой [error code] в случае неудачи. * * ^Подпрограмма sqlite3_db_status64(D,O,C,H,R) работает точно так же *, как и подпрограмма sqlite3_db_status(D,O,C,H,R), за исключением того, что parameter C и H * являются pointer на битовые integer 64 (type: sqlite3_int64) вместо * pointer на 32-битные integer, которые позволяют * возвращать большие значения состояния. Если значение статуса превышает 2,147,483,647 , то * sqlite3_db_status() усекает значение, тогда как sqlite3_db_status64() * возвращает полное значение. * * См. также: [sqlite3_status()] и [sqlite3_stmt_status()].

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_db_status`](../db.lm2#L27093):**

```lm2
db\sql\sqlite3\db_status(input_arg1 input_op input_pCur input_pHiwtr input_resetFlg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:9120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9120) · [sqlite3.h:9151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9151) · [sqlite3.c:25735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L25735) · [sqlite3.c:25736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L25736) · [sqlite3.c:25737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L25737) · [sqlite3.c:25738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L25738) · [sqlite3.c:25739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L25739)


<a id="method-capi_0c0ccfdab8d73ac1"></a>
## `sqlite3_db_status64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Database connection, status которого запрашивается |
| `arg2` | `int` | Команда запроса status |
| `arg3` | `@sqlite3_int64` | Здесь записывается текущее значение |
| `arg4` | `@sqlite3_int64` | Здесь записывается high-water mark |
| `arg5` | `int` | Сбросить high-water mark, если true |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_db_status64 ( sqlite3 * , int , sqlite3_int64 * , sqlite3_int64 * , int )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_db_status64`](../db.lm2#L27140):**

```lm2
db\sql\sqlite3\db_status64(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:9152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9152) · [sqlite3.c:25512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L25512) · [sqlite3.c:25513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L25513) · [sqlite3.c:25514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L25514) · [sqlite3.c:25515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L25515) · [sqlite3.c:25516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L25516)


<a id="method-capi_9bec26b758685e98"></a>
## `sqlite3_declare_vtab`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |
| `zSQL` | `const_char_ptr` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_declare_vtab ( sqlite3 * , const char * zSQL )
```

* CAPI3REF: Объявление схемы виртуальной таблицы * * ^method [xCreate] и [xConnect] * [модуля виртуальной таблицы] вызывают этот интерфейс * для объявления format (имен и datatype столбцов) * виртуальных таблиц, которые они реализуют.

* Эта function используется для установки схемы виртуальной таблицы.  Это всего лишь
* допустимо вызывать эту function из xCreate() или xConnect()
* модуль виртуальной таблицы.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_declare_vtab`](../db.lm2#L25727):**

```lm2
db\sql\sqlite3\declare_vtab(input_arg1 input_zSQL)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:163414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L163414) · [sqlite3.h:8094](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8094) · [sqlite3.h:8102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8102) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_255be25652faa9ad"></a>
## `sqlite3_deserialize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | Database connection |
| `zSchema` | `const_char_ptr` | Какую DB открыть заново с результатом deserialization |
| `pData` | `@uchar` | Сериализованное содержимое database |
| `szDb` | `sqlite3_int64` | Число bytes в deserialization |
| `szBuf` | `sqlite3_int64` | Общий размер buffer pData[] |
| `mFlags` | `uint` | Zero или больше flags SQLITE_DESERIALIZE_* |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_deserialize ( sqlite3 * db , const char * zSchema , unsigned char * pData , sqlite3_int64 szDb , sqlite3_int64 szBuf , unsigned mFlags )
```

* CAPI3REF: Десериализация базы данных * * Интерфейс sqlite3_deserialize(D,S,P,N,M,F) заставляет * [соединение с базой данных] D отключиться от базы данных S, а затем * повторно открыть S как базу данных в memory на основе сериализации, * содержащейся в P. Если S является pointer NULL, * используется основная база данных. Сериализованная база данных P имеет размер N byte. M — это размер * buffer P, который может быть больше N. Если M больше * N и bit SQLITE_DESERIALIZE_READONLY не установлен в F, то * SQLite разрешено добавлять содержимое в базу данных в memory * частями размером со страницу, если общий размер не превышает M byte. * * parameter M должен быть больше или равен N. В идеале M * должен иметь значение N+(512×K)+20, где K определяет, как * должно быть доступно дополнительное пространство для хранения нового контента по мере роста * базы данных. K может быть 0, если база данных доступна read-only. * * Если содержимое базы данных в P искажено вредоносным образом, * возможно, что SQLite может попытаться прочитать несколько больше, чем N byte * из P. Если достоверность содержимого базы данных P сомнительна, * тогда приложениям рекомендуется выделить около 20 дополнительных byte в * конце buffer P, чтобы избежать ошибки memory. * * Если bit SQLITE_DESERIALIZE_FREEONCLOSE установлен в F, то SQLite * вызовет sqlite3_free() в buffer сериализации, когда соединение с базой данных * закроется. Если bit SQLITE_DESERIALIZE_RESIZEABLE установлен, то * SQLite попытается увеличить размер buffer с помощью sqlite3_realloc64() * если записи в базу данных приводят к увеличению размера buffer более чем на M byte. * * Приложения не должны изменять buffer P или делать его недействительным до * закрытия соединения с базой данных D. * * Интерфейс sqlite3_deserialize() завершится сбоем с SQLITE_BUSY, если * база данных в данный момент находится в транзакции чтения или участвует в операции резервного * резервного копирования. * * Десериализация в базу данных TEMP невозможна. Если argument * S для sqlite3_deserialize(D,S,P,N,M,F) равен "temp", то function * возвращает SQLITE_ERROR. * * Десериализованная база данных не должна находиться в [режиме WAL]. Если база данных * находится в режиме WAL, то любая попытка использовать файл базы данных приведет * к ошибке [SQLITE_CANTOPEN]. Приложение может установить * [номера версий format файла] (byte 18 и 19) входной базы данных P * на 0x01 перед вызовом sqlite3_deserialize(D,S,P,N,M,F), чтобы принудительно перевести * файл базы данных в режим отката и обойти это ограничение. * * Если sqlite3_deserialize(D,S,P,N,M,F) по какой-либо причине завершается сбоем и если bit * SQLITE_DESERIALIZE_FREEONCLOSE установлен в argument F, то * [sqlite3_free()] вызывается для argument P перед возвратом. * * Этот интерфейс опускается, если SQLite скомпилирован с опцией * [SQLITE_OMIT_DESERIALIZE].

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_deserialize`](../db.lm2#L26332):**

```lm2
db\sql\sqlite3\deserialize(input_db input_zSchema input_pData input_szDb input_szBuf input_mFlags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:11285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11285) · [sqlite3.h:11340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11340) · [sqlite3.c:11662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11662) · [sqlite3.c:11667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11667) · [sqlite3.c:11664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11664) · [sqlite3.c:11666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11666) · [sqlite3.c:11665](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11665) · [sqlite3.c:11663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11663)


<a id="method-capi_72642a09848bf6db"></a>
## `sqlite3_drop_modules`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | Удалить modules из этого connection |
| `azKeep` | `const_char_ptr_ptr` | За исключением перечисленных здесь: они не удаляются |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_drop_modules ( sqlite3 * db , const char * * azKeep )
```

* CAPI3REF: удаление ненужных реализаций виртуальных таблиц * METHOD: sqlite3 * * ^Интерфейс sqlite3_drop_modules(D,L) удаляет все модули виртуальных * таблиц из соединения с базой данных D, за исключением тех, которые указаны в списке L. * parameter L должен быть либо NULL, либо pointer на array pointer * на string, в которых указан array. завершается одним pointer NULL. * ^Если parameter L равен NULL, то все модули виртуальных таблиц удаляются. * * См. также: [sqlite3_create_module()]

* Внешний API для удаления всех модулей виртуальных таблиц, кроме названных
* в списке azNames.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_drop_modules`](../db.lm2#L26137):**

```lm2
db\sql\sqlite3\drop_modules(input_db input_azKeep)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:162740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L162740) · [sqlite3.h:8030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8030) · [sqlite3.h:8042](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8042) · [sqlite3.c:8365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L8365) · [sqlite3.c:8364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L8364)


<a id="method-capi_765210a3574f3ad4"></a>
## `sqlite3_enable_load_extension`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |
| `onoff` | `int` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_enable_load_extension ( sqlite3 * db , int onoff )
```

* CAPI3REF: включить или отключить загрузку расширений * METHOD: sqlite3 * * ^ Чтобы не открывать бреши в безопасности в старых приложениях, которые * не готовы к работе с [загрузкой расширений], а также в качестве средства отключения * [загрузки расширений] при оценке введенного пользователем SQL, для включения предусмотрен следующий API * механизм [sqlite3_load_extension()] включается и выключается. * * ^По умолчанию загрузка расширений отключена. * ^Вызовите процедуру sqlite3_enable_load_extension() с onoff==1 *, чтобы включить загрузку расширения, и вызовите ее с onoff==0, чтобы * снова выключить ее. * * ^Этот интерфейс включает или отключает function C-API * [sqlite3_load_extension()]  и SQL [load_extension()]. * ^(Используйте [sqlite3_db_config](db,[SQLITE_DBCONFIG_ENABLE_LOAD_EXTENSION],..) * для включения или отключения только C-API.)^ * * Предупреждение системы безопасности: рекомендуется, чтобы загрузка расширения * была включена с использованием method [SQLITE_DBCONFIG_ENABLE_LOAD_EXTENSION] *, а не этого интерфейса, поэтому function [load_extension()] SQL * остается отключенной. Это не позволит внедрениям SQL предоставить злоумышленникам * доступ к возможностям загрузки расширений.

* Включить или отключить загрузку расширений.  Загрузка расширений отключена
* по умолчанию, чтобы не открывать дыры в безопасности в старых приложениях.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_enable_load_extension`](../db.lm2#L26941):**

```lm2
db\sql\sqlite3\enable_load_extension(input_db input_onoff)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:144459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L144459) · [sqlite3.h:7630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7630) · [sqlite3.h:7655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7655) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_a5f8e0423f9f73ca"></a>
## `sqlite3_enable_shared_cache`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_enable_shared_cache ( int )
```

* CAPI3REF: включить или отключить общий пейджерный cache * * ^(Эта процедура включает или отключает совместное использование cache базы данных * и structure данных схемы между [соединением с базой данных | соединения] * с одной и той же базой данных. Совместное использование включено, если argument имеет значение true *, и отключено, если argument является ложным.)^ * * Этот интерфейс опускается, если SQLite скомпилирован с * [-DSQLITE_OMIT_SHARED_CACHE]. Параметр времени компиляции [-DSQLITE_OMIT_SHARED_CACHE] * рекомендуется, поскольку * [использование режима общего cache не рекомендуется]. * * ^Общий доступ к cache включается и отключается для всего процесса. * Это изменение по сравнению с SQLite [версия 3.5.0] ([dateof:3.5.0]). * . В предыдущих версиях SQLite * общий доступ включался или отключался для каждого thread отдельно. * * ^(Режим совместного использования cache, установленный этим интерфейсом, влияет на все последующие * вызовы [sqlite3_open()], [sqlite3_open_v2()],  и [sqlite3_open16()]. * Существующие подключения к базе данных продолжают использовать режим совместного использования *, который действовал на момент их открытия.)^ * * ^(Эта подпрограмма возвращает [SQLITE_OK], если общий cache был включен или отключен * успешно. В противном случае возвращается [error code].)^ * * ^По умолчанию общий cache отключен. Рекомендуется оставить * таким. Другими словами, не используйте эту процедуру. Этот интерфейс * по-прежнему предоставляется для исторической совместимости, но его использование * не рекомендуется. Любое использование общего cache не рекомендуется. Если необходимо использовать общий cache *, рекомендуется включать общий cache только для * отдельных подключений к базе данных с использованием интерфейса [sqlite3_open_v2()] * с flag [SQLITE_OPEN_SHAREDCACHE]. * * Примечание. Этот method отключен в MacOS X 10.7 и iOS версии 5.0 * и всегда возвращает SQLITE_MISUSE. В этих системах * режим общего cache должен быть включен для каждого подключения к базе данных через * [sqlite3_open_v2()] с помощью [SQLITE_OPEN_SHAREDCACHE]. * * Этот интерфейс является потокобезопасным на процессорах, где запись * 32-битного integer является atomic. * * См. также: [Режим общего cache SQLite]

* Включите или отключите функции общего пейджера и схемы.
*
* Эта процедура не влияет на существующие соединения с базой данных.
* Настройка общего cache влияет только на будущие вызовы
* sqlite3_open(), sqlite3_open16(), или sqlite3_open_v2().

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_enable_shared_cache`](../db.lm2#L24856):**

```lm2
db\sql\sqlite3\enable_shared_cache(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:72819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L72819) · [sqlite3.h:7343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7343) · [sqlite3.h:7387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7387)


<a id="method-capi_3a41c2c7a2bb8ef4"></a>
## `sqlite3_errcode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_errcode ( sqlite3 * db )
```

* CAPI3REF: error code и сообщения * METHOD: sqlite3 * * ^Если последний вызов sqlite3_* API , связанный с * [соединением с базой данных] D, завершился неудачно, то интерфейс sqlite3_errcode(D) * возвращает числовой [код результата] или [расширенный код результата] для этого * API звонок. * ^Интерфейс sqlite3_extended_errcode() * тот же, за исключением того, что он всегда возвращает * [расширенный код результата], даже если расширенные коды результата * отключены. * * Значения, возвращаемые function sqlite3_errcode() и/или * sqlite3_extended_errcode(), могут меняться при каждом вызове API. * За исключением некоторых интерфейсов, которые гарантированно никогда * не изменят значение error code. К интерфейсам, * сохраняющим error code, относятся следующие: * * <ul> * <li> sqlite3_errcode() * <li> sqlite3_extended_errcode() * <li> sqlite3_errmsg() * <li> sqlite3_errmsg16() * <li> sqlite3_error_offset() * <li> sqlite3_db_handle() * </ul> * * ^sqlite3_errmsg() и sqlite3_errmsg16() возвращают * текст на английском языке, описывающий ошибку, в виде UTF-8  или UTF-16  соответственно, * или NULL, если сообщение об ошибке отсутствует. * (Смотрите, как SQLite обрабатывает [invalid UTF] для исключений из этого правила.) * ^(memory для хранения string сообщения об ошибке управляется внутри. * Приложению не нужно беспокоиться об освобождении результата. * Однако string ошибки может быть перезаписана или освобождена * при последующих вызовах других function интерфейса SQLite.)^ * * ^Интерфейс sqlite3_errstr(E) возвращает Текст на английском языке *, описывающий [результирующий код] E, как UTF-8,  или NULL, если E не является * кодом результата, для которого доступно текстовое сообщение об ошибке. * ^(memory для хранения string сообщения об ошибке управляется внутри * и не должна освобождаться приложением)^. * * ^Если самая последняя ошибка ссылается на определенный token во входных данных * SQL, интерфейс sqlite3_error_offset() возвращает offset в byte * начала этого token. ^offset byte, возвращаемое * sqlite3_error_offset(), предполагает, что входной SQL равен UTF-8. * ^Если самая последняя ошибка не ссылается на конкретный token во входном * SQL, то function sqlite3_error_offset() возвращает -1. * * Когда используется сериализованный [режим потоковой обработки], может * случиться так, что вторая ошибка произойдет в отдельном thread между * временем первой ошибки и вызовом этих интерфейсов. * Когда это произойдет, будет сообщено о второй ошибке, поскольку эти * интерфейсы всегда сообщают самый последний результат. Чтобы избежать * этого, каждый thread может получить эксклюзивное использование [соединения с базой данных] D *, вызвав [sqlite3_mutex_enter]([sqlite3_db_mutex](D)) перед тем, как начать * использовать D, и вызвав [sqlite3_mutex_leave]([sqlite3_db_mutex](D)) после * того, как все вызовы перечисленных здесь интерфейсов будут завершены. * * Если интерфейс выходит из строя с помощью SQLITE_MISUSE, это означает, что интерфейс * был неправильно вызван приложением. В этом случае error code и сообщение * могут быть установлены или не установлены.

* Возвращает самый последний error code, сгенерированный процедурой SQLite. Если NULL
* передано этой function, мы предполагаем, что во время sqlite3_open() произошел сбой malloc().

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_errcode`](../db.lm2#L28995):**

```lm2
db\sql\sqlite3\errcode(input_db)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:191201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L191201) · [sqlite3.h:4217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4217) · [sqlite3.h:4281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4281) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_47f0e635e097b535"></a>
## `sqlite3_errmsg`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |

**Тип результата LMX:** `const_char_ptr`.

```c
SQLITE_API const char * sqlite3_errmsg ( sqlite3 * )
```

* Вернуть UTF-8 encoded объяснение самой последней * ошибки на английском языке.

**Нативный результат:** `const char *`.

**Форма вызова [`sqlite3_errmsg`](../db.lm2#L28783):**

```lm2
db\sql\sqlite3\errmsg(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:191093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L191093) · [sqlite3.h:4283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4283) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_d3234185f038b2b5"></a>
## `sqlite3_errmsg16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |

**Тип результата LMX:** `const_void_ptr`.

```c
SQLITE_API const void * sqlite3_errmsg16 ( sqlite3 * )
```

* Вернуть UTF-16 encoded объяснение самой последней * ошибки на английском языке.

**Нативный результат:** `const void *`.

**Форма вызова [`sqlite3_errmsg16`](../db.lm2#L28794):**

```lm2
db\sql\sqlite3\errmsg16(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:191159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L191159) · [sqlite3.h:4284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4284) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_f81c9edd8e5ea845"></a>
## `sqlite3_error_offset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_error_offset ( sqlite3 * db )
```

* Возвращает offset в byte последней ошибки.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_error_offset`](../db.lm2#L29002):**

```lm2
db\sql\sqlite3\error_offset(input_db)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:191143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L191143) · [sqlite3.h:4286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4286) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_bc0dd4055d49cc95"></a>
## `sqlite3_errstr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | — |

**Тип результата LMX:** `const_char_ptr`.

```c
SQLITE_API const char * sqlite3_errstr ( int )
```

* Возвращает string, описывающую тип ошибки, указанный в argument *. На данный момент это просто вызывает внутреннюю function sqlite3ErrStr() *.

**Нативный результат:** `const char *`.

**Форма вызова [`sqlite3_errstr`](../db.lm2#L24885):**

```lm2
db\sql\sqlite3\errstr(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:191245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L191245) · [sqlite3.h:4285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4285)


<a id="method-capi_d4598a6a337d4a98"></a>
## `sqlite3_exec`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Открытая database |
| `sql` | `const_char_ptr` | SQL для выполнения |
| `callback` | `sqlite3_exec_callback_callback` | Callback function |
| `arg4` | `@` | 1-й аргумент callback |
| `errmsg` | `@@char` | Здесь записывается error msg |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_exec ( sqlite3 * , const char * sql , int ( * callback ) ( void * , int , char * * , char * * ) , void * , char * * errmsg )
```

* CAPI3REF: интерфейс одноэтапного выполнения запроса * METHOD: sqlite3 * * Интерфейс sqlite3_exec() представляет собой удобную оболочку * [sqlite3_prepare_v2()], [sqlite3_step()], and [sqlite3_finalize()], * которая позволяет приложению запускать несколько операторов SQL * без необходимости использования большого количества Код С. * * ^Интерфейс sqlite3_exec() запускает ноль или более UTF-8 encoded, * операторы SQL, разделенные точкой с запятой, передаваемые во второй argument, * в context [соединения с базой данных], передаваемого в качестве первого * argument. ^Если callback третьего argument * sqlite3_exec() не равна NULL, то она вызывается для каждой строки результата *, выходящей из оцененных операторов SQL. ^Четвертый argument * sqlite3_exec() передается в первый argument каждого * вызова callback. ^Если pointer callback на sqlite3_exec() * равен NULL, то callback никогда не вызывается, а строки результатов * игнорируются. * * ^Если при оценке операторов SQL, переданных в * sqlite3_exec(), возникает ошибка, то выполнение текущего оператора останавливается, а * последующие операторы пропускаются. ^Если 5-й parameter sqlite3_exec() * не равен NULL, то любое сообщение об ошибке записывается в memory, полученную * из [sqlite3_malloc()] и передаваемую обратно через 5-й parameter. * Чтобы избежать утечек memory, приложение должно вызывать [sqlite3_free()] * для строк сообщения об ошибке, возвращаемых через 5-й parameter * sqlite3_exec() после того, как строка сообщения об ошибке больше не нужна. * ^Если 5-й parameter sqlite3_exec() не равен NULL и ошибок * не возникает, то sqlite3_exec() перед возвратом устанавливает pointer в своем 5-м parameter на * NULL. * * ^Если callback sqlite3_exec() возвращает ненулевое значение, подпрограмма sqlite3_exec() * возвращает SQLITE_ABORT без повторного вызова callback и * без выполнения каких-либо последующих операторов SQL. * * ^Второй argument callback sqlite3_exec() — это * количество столбцов в результате. ^Третий argument callback sqlite3_exec() * представляет собой array pointer на строки, полученные как бы из * [sqlite3_column_text()], по одному на каждый столбец. ^Если элементом * строки результата является NULL, то соответствующим строковым pointer для callback * sqlite3_exec() является pointer NULL. ^Четвертый argument callback * sqlite3_exec() представляет собой array pointer на строки, где каждая запись * представляет имя соответствующего столбца результата, полученное * из [sqlite3_column_name()]. * * ^Если второй parameter sqlite3_exec() является pointer NULL, pointer * на пустую строку или pointer, содержащим только пробелы и/или комментарии * SQL, то операторы SQL не оцениваются и база данных * не изменяется. * * Ограничения: * * <ul> * <li> Приложение должно гарантировать, что первый parameter sqlite3_exec() * является действительным и открытым [соединение с базой данных]. * <li> Приложение не должно закрывать [соединение с базой данных], * указанное в первом parameter sqlite3_exec(), во время работы sqlite3_exec(). * <li> Приложение не должно изменять текст оператора SQL, * переданный во второй parameter sqlite3_exec(), во время работы sqlite3_exec(). * <li> Приложение не должно разыменовывать array или pointer на строки, * переданные в качестве третьего и четвертого parameter callback после возврата. * </ul>

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_exec`](../db.lm2#L26354):**

```lm2
db\sql\sqlite3\exec(input_arg1 input_sql input_callback input_arg4 input_errmsg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L366) · [sqlite3.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L430) · [sqlite3.c:752](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L752) · [sqlite3.c:755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L755) · [sqlite3.c:754](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L754) · [sqlite3.c:756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L756) · [sqlite3.c:753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L753)


<a id="method-capi_feeaf216fc5af292"></a>
## `sqlite3_expanded_sql`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStmt` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |

**Тип результата LMX:** `@char`.

```c
SQLITE_API char * sqlite3_expanded_sql ( sqlite3_stmt * pStmt )
```

* Возвращает SQL, связанный с подготовленным оператором * с расширенными связанными parameter. Пространство для хранения возвращаемой string * получается из sqlite3_malloc(). Вызывающая сторона отвечает за * освобождение возвращаемой string, передав ее в sqlite3_free(). * * SQLITE_TRACE_SIZE_LIMIT устанавливает верхнюю границу размера расширенных * parameter.

**Нативный результат:** `char *`.

**Форма вызова [`sqlite3_expanded_sql`](../db.lm2#L29501):**

```lm2
db\sql\sqlite3\expanded_sql(input_pStmt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:95496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95496) · [sqlite3.h:4731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4731) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_9ef8928b7940590f"></a>
## `sqlite3_expired`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |

**Тип результата LMX:** `int`.

```c
SQLITE_API SQLITE_DEPRECATED int sqlite3_expired ( sqlite3_stmt * )
```

* Возврат TRUE (не ноль) оператора, предоставленного в качестве argument, * необходимо перекомпилировать. Оператор необходимо перекомпилировать всякий раз, * когда среда выполнения изменяется таким образом, что может изменить программу, * генерируемую sqlite3_prepare(). Например, если зарегистрированы новые function или * последовательности сортировки, или если * добавлена ​​или изменена function авторизации.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_expired`](../db.lm2#L29357):**

```lm2
db\sql\sqlite3\expired(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:93265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93265) · [sqlite3.h:6053](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6053) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_185486f46934c531"></a>
## `sqlite3_extended_errcode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_extended_errcode ( sqlite3 * db )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_extended_errcode`](../db.lm2#L29008):**

```lm2
db\sql\sqlite3\extended_errcode(input_db)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:4282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4282) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_42322fc334fe8ea4"></a>
## `sqlite3_extended_result_codes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |
| `onoff` | `int` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_extended_result_codes ( sqlite3 * , int onoff )
```

* CAPI3REF: включение или отключение расширенных кодов результатов * METHOD: sqlite3 * * ^Процедура sqlite3_extended_result_codes() включает или отключает функцию * [расширенные коды результатов] SQLite. ^Расширенные коды результатов * по умолчанию отключены в целях исторической совместимости.

* Включите или отключите расширенные коды результатов.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_extended_result_codes`](../db.lm2#L26894):**

```lm2
db\sql\sqlite3\extended_result_codes(input_arg1 input_onoff)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:192559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192559) · [sqlite3.h:2725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2725) · [sqlite3.h:2733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2733) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_7a475eb64559b47d"></a>
## `sqlite3_file_control`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |
| `zDbName` | `const_char_ptr` | — |
| `op` | `int` | — |
| `arg4` | `@` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_file_control ( sqlite3 * , const char * zDbName , int op , void * )
```

* CAPI3REF: низкоуровневый контроль файлов базы данных * METHOD: sqlite3 * KEYWORDS: {управление файлами} * * ^Интерфейс [sqlite3_file_control()] осуществляет прямой вызов * method xFileControl для object [sqlite3_io_methods], связанного * с конкретной идентифицированной базой данных по второму argument. ^Имя * базы данных — "main" для основной базы данных или "temp" для базы данных * TEMP или имя, которое появляется после ключевого слова AS для * баз данных, которые добавляются с помощью команды [ATTACH] SQL command. * ^pointer NULL может использоваться вместо "main" для ссылки на * основной файл базы данных. * ^Третий и четвертый parameter этой процедуры * передаются непосредственно во второй и третий parameter * method xFileControl. ^return value method xFileControl * становится return value этой процедуры. * * Некоторые коды операций для [sqlite3_file_control()] обрабатываются непосредственно * ядром SQLite и никогда не вызывают * method sqlite3_io_methods.xFileControl . * ^Значение [SQLITE_FCNTL_FILE_POINTER] для parameter op приводит к тому, что * pointer на базовый object [sqlite3_file] записывается в * пространство, на которое указывает 4-й parameter. * [SQLITE_FCNTL_JOURNAL_POINTER] работает аналогично, за исключением того, что он возвращает * object [sqlite3_file], связанный с файлом журнала, * вместо основной базы данных. Код операции [SQLITE_FCNTL_VFS_POINTER] * возвращает pointer на базовый object [sqlite3_vfs] для файла. * [SQLITE_FCNTL_DATA_VERSION] возвращает счетчик версии данных * из пейджера. * * ^Если второй parameter (zDbName) не соответствует имени ни одного * открытого файла базы данных, то возвращается SQLITE_ERROR. ^Этот код ошибки * не запоминается и не будет вызван с помощью [sqlite3_errcode()] * или [sqlite3_errmsg()]. Базовый method xFileControl * также может возвращать SQLITE_ERROR. Невозможно отличить * неправильный zDbName от SQLITE_ERROR, возвращаемого базовым * method xFileControl. * * См. также: [коды операций управления файлами]

* Вызовите method xFileControl для конкретной базы данных.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_file_control`](../db.lm2#L26003):**

```lm2
db\sql\sqlite3\file_control(input_arg1 input_zDbName input_op input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:192572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192572) · [sqlite3.h:8668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8668) · [sqlite3.h:8709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8709) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_3105247726da05c6"></a>
## `sqlite3_filename_database`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `sqlite3_filename` | — |

**Тип результата LMX:** `const_char_ptr`.

```c
SQLITE_API const char * sqlite3_filename_database ( sqlite3_filename )
```

* CAPI3REF: Перевод имен файлов * * Эти процедуры доступны для [VFS|пользовательских реализаций VFS] для * перевода имен файлов между основным файлом базы данных, файлом журнала * и файлом WAL. * * Если F — это имя файла базы данных sqlite, файла журнала или файла WAL,* передаваемого ядром SQLite в VFS, то sqlite3_filename_database(F) * возвращает имя соответствующего файла базы данных. * * Если F — имя файла базы данных sqlite, файла журнала или файла WAL *, передаваемого ядром SQLite в VFS, или если F — имя файла базы данных, * полученное из [sqlite3_db_filename()], то sqlite3_filename_journal(F) * возвращает имя соответствующего файла журнала отката. * * Если F — имя файла базы данных sqlite, файла журнала или файла WAL, * которое было передано ядром SQLite в VFS, или если F — имя файла базы данных, * полученное из [sqlite3_db_filename()], то * sqlite3_filename_wal(F) возвращает имя соответствующего * WAL файла. * * Во всем вышеперечисленном, если F не является именем базы данных, журнала или имени файла WAL *, переданного в VFS из ядра SQLite, и F не является * return value из [sqlite3_db_filename()], то результат * не определен и, вероятно, является нарушением доступа к memory.

**Нативный результат:** `const char *`.

**Форма вызова [`sqlite3_filename_database`](../db.lm2#L30205):**

```lm2
db\sql\sqlite3\filename_database(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:4113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4113) · [sqlite3.h:4140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4140)


<a id="method-capi_7a44ff40296cf362"></a>
## `sqlite3_filename_journal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `sqlite3_filename` | — |

**Тип результата LMX:** `const_char_ptr`.

```c
SQLITE_API const char * sqlite3_filename_journal ( sqlite3_filename )
```

**Нативный результат:** `const char *`.

**Форма вызова [`sqlite3_filename_journal`](../db.lm2#L30210):**

```lm2
db\sql\sqlite3\filename_journal(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:4141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4141)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_81d7b9ac367ec0c9"></a>
## `sqlite3_filename_wal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `sqlite3_filename` | — |

**Тип результата LMX:** `const_char_ptr`.

```c
SQLITE_API const char * sqlite3_filename_wal ( sqlite3_filename )
```

**Нативный результат:** `const char *`.

**Форма вызова [`sqlite3_filename_wal`](../db.lm2#L30215):**

```lm2
db\sql\sqlite3\filename_wal(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:4142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4142)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8067b64f25a36e2b"></a>
## `sqlite3_finalize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStmt` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_finalize ( sqlite3_stmt * pStmt )
```

* CAPI3REF: Уничтожить object подготовленного оператора * DESTRUCTOR: sqlite3_stmt * * ^function sqlite3_finalize() вызывается для удаления [подготовленного оператора]. * ^Если последняя оценка оператора не выявила ошибок * или если оператор никогда не вычислялся, то sqlite3_finalize() возвращает * SQLITE_OK. ^Если последняя оценка оператора S не удалась, то * sqlite3_finalize(S) возвращает соответствующий [error code] или * [расширенный error code]. * * ^Процедуру sqlite3_finalize(S) можно вызвать в любой момент * жизненного цикла [подготовленного оператора] S: * до того, как оператор S когда-либо будет вычислен, после * одного или нескольких вызовов [sqlite3_reset()] или после любого вызова * [sqlite3_step()] независимо от того, * завершилось ли выполнение оператора. * * ^Вызов sqlite3_finalize() для pointer NULL является безобидным бездействием. * * Приложение должно финализировать каждый [подготовленный оператор], чтобы избежать * утечек ресурсов. Серьезной ошибкой является попытка приложения использовать * подготовленный оператор после его завершения. Любое использование подготовленного * оператора после его финализации может привести к неопределенному и * нежелательному поведению, такому как сбои сегментов и повреждение heap.

* Следующая процедура уничтожает виртуальную машину, созданную
* процедура sqlite3_compile(). Возвращаемое integer — SQLITE_.
* код успеха/неудачи, описывающий результат выполнения виртуального
* машина.
*
* Эта процедура устанавливает error code и string, возвращаемую
* sqlite3_errcode(), sqlite3_errmsg()  и sqlite3_errmsg16().

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_finalize`](../db.lm2#L29457):**

```lm2
db\sql\sqlite3\finalize(input_pStmt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:93340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93340) · [sqlite3.h:5640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5640) · [sqlite3.h:5666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5666) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_5fa4c9e1cc5ba41b"></a>
## `sqlite3_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@` | — |

```c
SQLITE_API void sqlite3_free ( void * )
```

* Свободная memory, ранее полученная с помощью sqlite3Malloc().

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_free`](../db.lm2#L28720):**

```lm2
db\sql\sqlite3\free(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:32214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L32214) · [sqlite3.h:3338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3338)


<a id="method-capi_1ec15449ce437cb1"></a>
## `sqlite3_free_filename`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `sqlite3_filename` | — |

```c
SQLITE_API void sqlite3_free_filename ( sqlite3_filename )
```

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_free_filename`](../db.lm2#L30223):**

```lm2
db\sql\sqlite3\free_filename(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:4215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4215)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0008331f4a3a97e8"></a>
## `sqlite3_free_table`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@@char` | Результат, возвращённый sqlite3_get_table() |

```c
SQLITE_API void sqlite3_free_table ( char * * result )
```

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_free_table`](../db.lm2#L28744):**

```lm2
db\sql\sqlite3\free_table(input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:3212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3212) · [sqlite3.c:158863](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L158863)


<a id="method-capi_1c39635259c472c1"></a>
## `sqlite3_get_autocommit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_get_autocommit ( sqlite3 * )
```

* CAPI3REF: проверка режима автоматической фиксации * KEYWORDS: {режим автоматической фиксации} * METHOD: sqlite3 * * ^Интерфейс sqlite3_get_autocommit() возвращает ненулевое значение или * ноль, если данное соединение с базой данных находится или не находится в режиме автоматической фиксации * соответственно. ^Режим автофиксации включен по умолчанию. * ^Режим автофиксации отключается оператором [BEGIN]. * ^Режим автофиксации повторно включается с помощью [COMMIT] или [ROLLBACK]. * * Если в операторе в транзакции, состоящей из нескольких операторов, * возникают определенные виды ошибок (ошибки, включая [SQLITE_FULL], [SQLITE_IOERR], * [SQLITE_NOMEM], [SQLITE_BUSY],  и [SQLITE_INTERRUPT]), * транзакция может быть автоматически отменена. Единственный способ * узнать, автоматически ли SQLite откатил транзакцию после * ошибки, — это использовать эту function. * * Если другой thread изменит статус автофиксации соединения с базой данных * во время работы этой процедуры, то return value * будет неопределенным.

* Проверьте, находится ли соединение с базой данных в режиме автофиксации.
* режим.  Верните TRUE, если это так, и FALSE, если нет.  Режим автофиксации включен
* по умолчанию.  Autocommit отключен оператором BEGIN и снова включен.
* следующим COMMIT или ROLLBACK.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_get_autocommit`](../db.lm2#L28854):**

```lm2
db\sql\sqlite3\get_autocommit(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:192348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192348) · [sqlite3.h:6996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6996) · [sqlite3.h:7018](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7018) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_c787e9bf28572eb1"></a>
## `sqlite3_get_auxdata`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_context` | Контекст выполнения SQL-функции приложения, используемый для её результата, состояния агрегирования и связанных пользовательских данных. |
| `N` | `int` | — |

**Тип результата LMX:** `@`.

```c
SQLITE_API void * sqlite3_get_auxdata ( sqlite3_context * , int N )
```

* CAPI3REF: Вспомогательные данные function. * METHOD: sqlite3_context * * Эти function могут использоваться (неагрегированными) function SQL для * связывания вспомогательных данных со значениями argument. Если одно и то же значение argument * передается при многократном вызове одной и той же function SQL во время * выполнения запроса, при некоторых обстоятельствах связанные вспомогательные данные * могут быть сохранены. Примером того, где это может быть полезно, является * function сопоставления регулярных выражений. Скомпилированная версия регулярного * выражения может храниться как вспомогательные данные, связанные со string * шаблона. Тогда, пока string шаблона остается той же, * скомпилированное регулярное выражение можно будет повторно использовать * при нескольких вызовах одной и той же function. * * ^Интерфейс sqlite3_get_auxdata(C,N) возвращает pointer на вспомогательные * данные, связанные с function sqlite3_set_auxdata(C,N,P,X) со значением * N-го argument function, определяемой приложением. ^N равно нулю * для крайнего левого argument function. ^Если нет вспомогательных данных, * связанных с argument function, интерфейс sqlite3_get_auxdata(C,N) * возвращает pointer NULL. * * ^Интерфейс sqlite3_set_auxdata(C,N,P,X) сохраняет P в качестве вспомогательных данных для * N-го argument определяемой приложением function. ^Последующие * вызовы sqlite3_get_auxdata(C,N) возвращают P из самого последнего * sqlite3_set_auxdata(C,N,P,X) вызова, если вспомогательные данные все еще действительны, или * NULL, если вспомогательные данные были удалены. * ^После каждого вызова sqlite3_set_auxdata(C,N,P,X), где X не является NULL, * SQLite будет вызывать function-деструктор X с parameter P ровно * один раз, когда вспомогательные данные будут отброшены. * SQLite может удалить вспомогательные данные в любое время, включая: <ul> * <li> ^(при изменении соответствующего parameter function)^, или * <li> ^ (когда [sqlite3_reset()] или [sqlite3_finalize()] вызывается для оператора * SQL)^, или * <li> ^(когда sqlite3_set_auxdata() снова вызывается с тем же * parameter)^ или * <li> ^(во время исходного вызова sqlite3_set_auxdata(), когда возникает ошибка распределения memory *.)^ * <li> ^(во время исходного вызова sqlite3_set_auxdata(), если function * оценивается во время планирования запроса, а не во время его выполнения, * как иногда случается с [SQLITE_ENABLE_STAT4].)^ </ul> * * Обратите особое внимание на два последних пункта. Деструктор X в * sqlite3_set_auxdata(C,N,P,X) может быть вызван немедленно, еще до того, как интерфейс * sqlite3_set_auxdata() вернется. Следовательно, sqlite3_set_auxdata() * следует вызывать ближе к концу реализации function, а реализация * function не должна использовать P после * вызова sqlite3_set_auxdata(). Кроме того, вызов * sqlite3_get_auxdata(), который происходит сразу после соответствующего вызова * sqlite3_set_auxdata(), может по-прежнему возвращать NULL, если во время вызова sqlite3_set_auxdata() возникло состояние нехватки memory * или если function * оценивается во время планирования запроса, а не во время * выполнения запроса. * * ^(На практике вспомогательные данные сохраняются между вызовами function для * parameter function, которые являются константами времени компиляции, включая литеральные * значения и [parameter] и выражения, составленные из них.)^ * * Значение parameter N для этих интерфейсов должно быть неотрицательным. * Будущие усовершенствования могут использовать отрицательные значения N для определения новых * видов поведения кэширования function. * * Эти процедуры должны вызываться из того же thread, * в котором выполняется function SQL. * * См. также: [sqlite3_get_clientdata()] и [sqlite3_set_clientdata()].

* Возвращает pointer вспомогательных данных, если таковой имеется, для argument iArg в
* пользовательская function, определенная pCtx.
*
* Крайний левый argument — 0.
*
* Недокументированное поведение: если iArg отрицательный, то осуществляется доступ к cache
* pointer вспомогательных данных, доступные для всех function внутри
* отдельное подготовленное заявление.  Значения iArg должны совпадать.

**Нативный результат:** `void *`.

**Форма вызова [`sqlite3_get_auxdata`](../db.lm2#L26660):**

```lm2
db\sql\sqlite3\get_auxdata(input_arg1 input_N)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:94470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94470) · [sqlite3.h:6332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6332) · [sqlite3.h:6399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6399) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_bee6be10fc6ea36e"></a>
## `sqlite3_get_clientdata`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |
| `arg2` | `const_char_ptr` | — |

**Тип результата LMX:** `@`.

```c
SQLITE_API void * sqlite3_get_clientdata ( sqlite3 * , const char * )
```

* CAPI3REF: Данные клиента подключения к базе данных * METHOD: sqlite3 * * Эти function используются для связывания одного или нескольких именованных pointer * с [соединением с базой данных]. * Вызов sqlite3_set_clientdata(D,N,P,X) приводит к присоединению pointer P * к [подключению к базе данных] D с использованием имени N. Последующие * вызовы sqlite3_get_clientdata(D,N) вернут копию pointer P * или pointer NULL, если ранее не было вызовов * sqlite3_set_clientdata() с теми же значениями D и N. * Имена сравниваются с использованием strcmp() и поэтому чувствительны к регистру. * Он возвращает 0 в случае успеха и SQLITE_NOMEM в случае неудачи выделения. * * Если P и X оба не NULL, то деструктор X вызывается с * argument P в первом из следующих случаев: * <ul> * <li>  Во время вызова * sqlite3_set_clientdata() возникает ошибка нехватки memory. * <li> Последующий вызов sqlite3_set_clientdata(D,N,P,X) создается * с одинаковыми parameter D и N. * <li> Соединение с базой данных закрывается. SQLite не дает никаких гарантий * относительно порядка вызова деструкторов, а только то, что все * деструкторы будут вызваны ровно один раз в определенный момент * процесса закрытия соединения с базой данных. * </ul> * * SQLite не делает ничего с данными клиента, кроме вызова * деструкторов данных клиента в соответствующее время. Предполагаемое * использование клиентских данных — предоставить механизм для библиотек-оболочек * для хранения дополнительной информации о соединении с базой данных SQLite. * * Не существует ограничений (кроме доступной memory) на количество различных * pointer данных клиента (с разными именами), которые могут быть присоединены к * одному соединению с базой данных. Однако текущая реализация * хранит содержимое в связанном списке. Производительность вставки и извлечения * будет пропорциональна количеству записей. Вариант использования при проектировании и * вариант использования, для которого оптимизирована реализация, заключается в том, * что приложение будет хранить только небольшое количество имен клиентских данных, * обычно только одно или два. Этот интерфейс * не предназначен для использования в качестве обобщенного хранилища ключей/значений для тысяч или миллионов ключей. Это * подойдет для этого, но производительность может разочаровать. * * Невозможно перечислить pointer данных клиента, * связанные с соединением с базой данных. parameter N можно рассматривать * как secret key, так что только код, знающий secret key, может * получить доступ к связанным данным. * * Предупреждение безопасности: эти интерфейсы не должны быть доступны в скриптовых * языках или в других обстоятельствах, когда злоумышленник * может их вызвать. Любой агент, который может вызывать эти интерфейсы *, вероятно, также может взять на себя управление процессом. * * Данные клиента подключения к базе данных доступны только для SQLite * версии 3.44.0 ([dateof:3.44.0])  и более поздних версий. * * См. также: [sqlite3_set_auxdata()] и [sqlite3_get_auxdata()].

* Найдите существующие данные о клиентах.

**Нативный результат:** `void *`.

**Форма вызова [`sqlite3_get_clientdata`](../db.lm2#L25712):**

```lm2
db\sql\sqlite3\get_clientdata(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:192269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192269) · [sqlite3.h:6402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6402) · [sqlite3.h:6460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6460) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_5e720f9210298225"></a>
## `sqlite3_get_table`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | Открытая database |
| `zSql` | `const_char_ptr` | SQL для выполнения |
| `pazResult` | `@@@char` | Результаты query |
| `pnRow` | `@int` | Здесь записывается число result rows |
| `pnColumn` | `@int` | Здесь записывается число result columns |
| `pzErrmsg` | `@@char` | Здесь записывается error msg |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_get_table ( sqlite3 * db , const char * zSql , char * * * pazResult , int * pnRow , int * pnColumn , char * * pzErrmsg )
```

* CAPI3REF: Удобные процедуры для выполнения запросов * METHOD: sqlite3 * * Это устаревший интерфейс, сохраненный для обратной совместимости. * Использование этого интерфейса не рекомендуется. * * Определение: Таблица результатов — это structure данных в memory, созданная интерфейсом * [sqlite3_get_table()]. В таблице результатов * записаны полные результаты одного или нескольких запросов. * * Таблица концептуально состоит из ряда строк и столбцов. Но * эти числа не являются частью самой таблицы результатов. Эти * числа получаются отдельно. Пусть N — количество строк *, а M — количество столбцов. * * Таблица результатов представляет собой array pointer на строки UTF-8  с нулевым завершением. * В array (N+1)*M элементов. Первые pointer M указывают * на строки с нулевым завершением, содержащие имена столбцов. * Остальные record указывают на результаты запроса. Значения NULL * приводят к pointer NULL. Все остальные значения находятся в строковом представлении UTF-8 , завершающемся нулем *, возвращаемом function [sqlite3_column_text()]. * * Таблица результатов может состоять из одного или нескольких выделений memory. * Небезопасно передавать таблицу результатов непосредственно в [sqlite3_free()]. * Таблица результатов должна быть освобождена с помощью [sqlite3_free_table()]. * * ^(В качестве примера format таблицы результатов предположим, что результат запроса * выглядит следующим образом: * * * Имя | Возраст * ----------------------- * Алиса | 43 * Боб | 28 * Синди | 21 * * * Имеется два столбца (M==2) и три строки (N==3). Таким образом, * таблица результатов содержит record 8. Предположим, что таблица результатов хранится * в array с именем azResult. Затем azResult содержит следующее содержимое: * * * azResult[0] = "Name"; * azResult[1] = "Age"; * azResult[2] = "Alice"; * azResult[3] = "43"; * azResult[4] = "Bob"; * azResult[5] = "28"; * azResult[6] = "Cindy"; * azResult[7] = "21"; * )^ * * ^function sqlite3_get_table() оценивает один или несколько * операторов SQL, разделенных точкой с запятой, в завершающейся нулем строке UTF-8 *  своего 2-го parameter и возвращает таблицу результатов в pointer *, указанный в ее 3-м parameter. * * После того, как приложение завершило работу с результатом sqlite3_get_table(), * оно должно передать pointer таблицы результатов в sqlite3_free_table(), чтобы * освободить выделенную memory. Из-за того, что * [sqlite3_malloc()] происходит внутри sqlite3_get_table(), вызывающая * function не должна пытаться вызвать [sqlite3_free()] напрямую. Только * [sqlite3_free_table()] может правильно и безопасно освободить memory. * * Интерфейс sqlite3_get_table() реализован как оболочка вокруг * [sqlite3_exec()]. Подпрограмма sqlite3_get_table() не имеет доступа * к каким-либо внутренним structure данных SQLite. Он использует только общедоступный * интерфейс, определенный здесь. Как следствие, ошибки, * возникающие на уровне-оболочке * вне внутреннего вызова [sqlite3_exec()], не * отражаются в последующих вызовах [sqlite3_errcode()] или * [sqlite3_errmsg()].

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_get_table`](../db.lm2#L26214):**

```lm2
db\sql\sqlite3\get_table(input_db input_zSql input_pazResult input_pnRow input_pnColumn input_pzErrmsg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:3131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3131) · [sqlite3.h:3204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3204) · [sqlite3.c:3526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L3526) · [sqlite3.c:3528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L3528) · [sqlite3.c:3530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L3530) · [sqlite3.c:3529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L3529) · [sqlite3.c:3531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L3531) · [sqlite3.c:3527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L3527)


<a id="method-capi_185bb9f6d8abe17a"></a>
## `sqlite3_global_recover`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
SQLITE_API SQLITE_DEPRECATED int sqlite3_global_recover ( void )
```

* Эта function сейчас является анахронизмом. Раньше он использовался для восстановления после сбоя * malloc(), но теперь SQLite делает это автоматически.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_global_recover`](../db.lm2#L28618):**

```lm2
db\sql\sqlite3\global_recover()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sqlite3.c:192339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192339) · [sqlite3.h:6055](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6055)


<a id="method-capi_96addae727b9c47b"></a>
## `sqlite3_hard_heap_limit64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `N` | `sqlite3_int64` | — |

**Тип результата LMX:** `sqlite3_int64`.

```c
SQLITE_API sqlite3_int64 sqlite3_hard_heap_limit64 ( sqlite3_int64 N )
```

* Установите жесткий предел размера heap для библиотеки. argument, равный нулю *, отключает ограничение жесткой heap. Отрицательный argument — это бездействующий argument, используемый * для получения return value, не затрагивая предел жесткой heap. * * return value — это значение предела жесткой heap непосредственно перед * вызовом этого интерфейса. * * Установка ограничения жесткой heap также активирует ограничение мягкой heap * и ограничивает предел мягкой heap, чтобы он не превышал * предел жесткой heap.

**Нативный результат:** `sqlite3_int64`.

**Форма вызова [`sqlite3_hard_heap_limit64`](../db.lm2#L30257):**

```lm2
db\sql\sqlite3\hard_heap_limit64(input_N)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:31951](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L31951) · [sqlite3.h:7484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7484)


<a id="method-capi_bf38139f7645ccb5"></a>
## `sqlite3_incomplete`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sql` | `const_char_ptr` | — |

**Тип результата LMX:** `sqlite3_int64`.

```c
SQLITE_API sqlite3_int64 sqlite3_incomplete ( const char * sql )
```

* Возвращает ноль, если заданная string SQL завершена - если все комментарии, * строковые и BLOB-литералы, а также идентификаторы в кавычках закрыты, и * если вся string заканчивается на ";" и, возможно, на ";END;", если * string является оператором CREATE TRIGGER . Ненулевой возврат указывает * на то, что string пуста или неполная. bit return value * указывают, чего не хватает и что необходимо для закрытия оператора. * * Для операторов CREATE TRIGGER  требуется специальная обработка. * Всякий раз, когда встречаются ключевые слова CREATE TRIGGER , оператор * должен заканчиваться на ";END;". * * Пусть код возврата будет значением R. R разбит на различные * подполя по границам byte: * * R = 0xwwwww00xxyyzz * * Другими словами, zz — это младший byte, yy — следующий * самый значимый byte, xx — третий byte, wwwwwwww — старшие * четыре byte return value. * * zz == SQLITE_OK Ввод завершен * zz == SQLITE_ERROR Ввод неполный * zz == SQLITE_EMPTY Ввод содержит только пробелы * zz == SQLITE_MISUSE Ввод представляет собой pointer NULL * zz != 0 Могут быть новые значения для zz добавлено в будущем * * yy == 0x01 Требуется точка с запятой в конце * yy == 0x02 Требуется "END" и точка с запятой * yy == 0x03 Требуется точка с запятой, "END" и точка с запятой * yy != 0 В будущем могут быть добавлены новые значения для yy * * xx == '\'' Неполная string или литерал blob * xx == '"' Неполный идентификатор в кавычках * xx == '`' Неполный идентификатор в кавычках в стиле MySQL * xx == ']' Неполный идентификатор в кавычках в стиле SQLServer * xx == '-' Неполный комментарий в стиле SQL * xx == '/' Неполный комментарий в стиле C * xx != 0 В будущем могут быть добавлены новые значения xx * * wwwwwwww Интерпретировать как integer со знаком, число * несовпадающих "(". Отрицательное значение означает, что * больше ")" и "(". * * ((R>>24)&0xff)!=0 Могут быть добавлены новые варианты использования 4-го byte * в будущем * * Эта реализация использует конечный автомат с состояниями 8: * * (0) NOTHING Мы еще не видели символа без пробелов. * * (1) START At начало или конец оператора SQL Эта подпрограмма * возвращает 1, если она заканчивается в состоянии START, и 0, если она заканчивается в любом другом состоянии. * * (2) NORMAL Мы находимся в середине оператора, который заканчивается одной точкой с запятой *. * * (3) EXPLAIN Ключевое слово EXPLAIN встречается в начале * оператора. * * (4) CREATE Ключевое слово CREATE встречается в начале оператора *, возможно, перед ним стоит EXPLAIN и/или за которым следует * TEMP или TEMPORARY * * (5) TRIGGER . Мы находимся в середине определения триггера, которое должно * заканчиваться точкой с запятой, ключевым словом END и еще одной точкой с запятой. * * (6) SEMI Мы видели первую точку с запятой в ";END;", которая встречается * в конце определения триггера. * * (7) END Мы видели ";END" в ";END;", которая появляется в конце * определения триггера. * * Переходы между состояниями выше определяются извлеченными token * из ввода значимы следующие token: * * (0) tkSEMI A точка с запятой. * (1) tkWS Whitespace. * (2) tkOTHER Любой другой token SQL. * (3) tkEXPLAIN Ключевое слово "explain". * (4) tkCREATE Ключевое слово "create". * (5) tkTEMP Ключевое слово "temp" или "temporary". * (6) tkTRIGGER Ключевое слово "trigger". * (7) tkEND The Ключевое слово "end" * * Пробелы никогда не вызывают смену состояний и всегда игнорируются * Это означает, что string SQL, содержащая все пробелы, недействительна. * * Если мы компилируем с SQLITE_OMIT_TRIGGER, все вычисления, необходимые * для распознавания конца триггера, могут быть опущены. Все, что нам нужно *, это найти точку с запятой, которая не является частью string или комментария.

**Нативный результат:** `sqlite3_int64`.

**Форма вызова [`sqlite3_incomplete`](../db.lm2#L24742):**

```lm2
db\sql\sqlite3\incomplete(input_sql)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:187932](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L187932) · [sqlite3.h:3007](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3007)


<a id="method-capi_48d7b0e6e0f41b55"></a>
## `sqlite3_initialize`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_initialize ( void )
```

* CAPI3REF: Инициализация библиотеки SQLite * * ^Процедура sqlite3_initialize() инициализирует * библиотеку SQLite. ^Процедура sqlite3_shutdown() * освобождает все ресурсы, выделенные sqlite3_initialize(). * Эти процедуры предназначены для облегчения инициализации и * завершения процессов во встроенных системах. Приложениям для рабочих станций, использующим * SQLite, обычно не требуется вызывать ни одну из этих процедур. * * Вызов sqlite3_initialize() является вызовом "effective", если это * первый раз, когда sqlite3_initialize() вызывается в течение жизни * процесса, или если это первый раз, когда sqlite3_initialize() вызывается * после вызова sqlite3_shutdown(). ^(Только эффективный вызов * sqlite3_initialize() выполняет какую-либо инициализацию. Все остальные вызовы * безвредны и не выполняют никаких операций.)^ * * Вызов sqlite3_shutdown() является вызовом "effective", если это первый * вызов sqlite3_shutdown() с момента последнего вызова sqlite3_initialize(). ^(Только * эффективный вызов sqlite3_shutdown() производит деинициализацию. * Все остальные допустимые вызовы sqlite3_shutdown() являются безвредными и не выполняют никаких операций.)^ * * Интерфейс sqlite3_initialize() является потокобезопасным, а sqlite3_shutdown() * - нет. Интерфейс sqlite3_shutdown() должен вызываться * только из одного thread. Все открытые [соединения с базой данных] должны быть закрыты, а все * другие ресурсы SQLite должны быть освобождены перед вызовом * sqlite3_shutdown(). * * Помимо прочего, ^sqlite3_initialize() вызовет * sqlite3_os_init(). Аналогично, ^sqlite3_shutdown() * вызовет sqlite3_os_end(). * * ^Подпрограмма sqlite3_initialize() возвращает [SQLITE_OK] в случае успеха. * ^Если по какой-то причине sqlite3_initialize() не может инициализировать * библиотеку (возможно, она не может выделить необходимый ресурс, * например, mutex), она возвращает [error code], отличный от [SQLITE_OK]. * * ^Процедура sqlite3_initialize() вызывается внутри многих других * интерфейсов SQLite, поэтому приложению обычно не требуется * напрямую вызывать sqlite3_initialize(). Например, [sqlite3_open()] * вызывает sqlite3_initialize(), поэтому библиотека SQLite будет автоматически * инициализирована при вызове [sqlite3_open()], если она еще не была инициализирована *. ^Однако, если SQLite скомпилирован с опцией времени компиляции [SQLITE_OMIT_AUTOINIT] *, то автоматические вызовы sqlite3_initialize() * опускаются, и приложение должно напрямую вызывать sqlite3_initialize() перед использованием любого другого интерфейса SQLite. Для максимальной переносимости * рекомендуется, чтобы приложения всегда вызывали sqlite3_initialize() * непосредственно перед использованием любого другого интерфейса SQLite. Это может потребоваться в будущих выпусках * SQLite. Другими словами, поведение, * проявляемое при компиляции SQLite с [SQLITE_OMIT_AUTOINIT], может стать * поведением по умолчанию в некоторых будущих выпусках SQLite. * * Процедура sqlite3_os_init() выполняет * инициализацию библиотеки SQLite, специфичную для операционной системы. Процедура sqlite3_os_end() * отменяет эффект sqlite3_os_init(). Типичные задачи, * выполняемые этими процедурами, включают выделение или освобождение * статических ресурсов, инициализацию глобальных переменных, * настройку модуля по умолчанию [sqlite3_vfs] или настройку * конфигурации по умолчанию с помощью [sqlite3_config()]. * * Приложение никогда не должно вызывать sqlite3_os_init() * или sqlite3_os_end() напрямую. Приложение должно вызывать только * sqlite3_initialize() и sqlite3_shutdown(). Интерфейс sqlite3_os_init() * автоматически вызывается sqlite3_initialize(), а * sqlite3_os_end() вызывается sqlite3_shutdown(). Соответствующие * реализации для sqlite3_os_init() и sqlite3_os_end() * встроены в SQLite, когда он компилируется для Unix, Windows или OS/2. * Когда [пользовательские сборки | создано для других платформ] * (с использованием опции [SQLITE_OS_OTHER=1] compile-time *) приложение должно предоставить подходящую реализацию для * sqlite3_os_init() и sqlite3_os_end(). Предоставленная приложением * реализация sqlite3_os_init() или sqlite3_os_end() * должна возвращать [SQLITE_OK] в случае успеха и некоторый другой [error code] в случае * неудачи.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_initialize`](../db.lm2#L28627):**

```lm2
db\sql\sqlite3\initialize()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sqlite3.h:1614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L1614) · [sqlite3.h:1689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L1689)


<a id="method-capi_e23d23fe7429275d"></a>
## `sqlite3_interrupt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |

```c
SQLITE_API void sqlite3_interrupt ( sqlite3 * )
```

* CAPI3REF: Прерывание длительного запроса * METHOD: sqlite3 * * ^Эта function вызывает прерывание любой ожидающей операции с базой данных и * возврат ее при первой же возможности. Эта процедура обычно * вызывается в ответ на действие пользователя, например нажатие "Cancel" * или Ctrl-C, когда пользователь хочет немедленно остановить * длинную операцию запроса. * * ^Эту процедуру можно безопасно вызывать из thread, отличного от * thread, в котором в данный момент выполняется операция с базой данных. Но * небезопасно вызывать эту подпрограмму с [соединением с базой данных], которое * закрыто или может закрыться до возврата sqlite3_interrupt(). * * ^Если операция SQL почти завершена в момент вызова * sqlite3_interrupt(), то у нее может не быть возможности * быть прерванной и она может продолжать завершаться. * * ^Прерванная операция SQL вернет [SQLITE_INTERRUPT]. * ^Если прерванная операция SQL является INSERT, UPDATE,  или DELETE *, которая находится внутри явной транзакции, то вся транзакция * будет автоматически отменена. * * ^Вызов sqlite3_interrupt(D) действует до тех пор, пока не будут завершены все текущие * SQL операторы для [соединения с базой данных] D. ^Любые новые операторы SQL, * которые запускаются после вызова sqlite3_interrupt() и до того, как * счетчик выполняемых операторов достигнет нуля, прерываются, как если бы они * выполнялись до вызова sqlite3_interrupt(). ^Новые операторы SQL, * которые запускаются после того, как счетчик выполняемых операторов достигает нуля, * не затрагиваются sqlite3_interrupt(). * ^Вызов sqlite3_interrupt(D), который происходит, когда нет выполняемых * операторов SQL, является пустым и не влияет на операторы SQL, * которые запускаются после возврата вызова sqlite3_interrupt(). * * ^Интерфейс [sqlite3_is_interrupted(D)] можно использовать для определения того, * действует ли в настоящий момент прерывание для [соединения с базой данных] D. * Он возвращает 1, если в данный момент действует прерывание, или 0 в противном случае.

* Заставить любую ожидающую операцию остановить при первой же возможности.

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_interrupt`](../db.lm2#L28981):**

```lm2
db\sql\sqlite3\interrupt(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:190280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190280) · [sqlite3.h:2915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2915) · [sqlite3.h:2954](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2954) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_f89fc10dad26500b"></a>
## `sqlite3_is_interrupted`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_is_interrupted ( sqlite3 * )
```

* Возвращает true или false в зависимости от того, ожидает ли прерывание * соединение с базой данных.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_is_interrupted`](../db.lm2#L28861):**

```lm2
db\sql\sqlite3\is_interrupted(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:190295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190295) · [sqlite3.h:2955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2955) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_64d03244817062dc"></a>
## `sqlite3_keyword_check`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const_char_ptr` | — |
| `arg2` | `int` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_keyword_check ( const char * , int )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_keyword_check`](../db.lm2#L24985):**

```lm2
db\sql\sqlite3\keyword_check(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:8829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8829)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7ade3f57c6a7b376"></a>
## `sqlite3_keyword_count`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_keyword_count ( void )
```

* Проверка ключевых слов CAPI3REF: SQL  * * Эти процедуры обеспечивают доступ к набору ключевых слов языка SQL *, распознаваемых SQLite. Приложения могут использовать эти процедуры, чтобы определить * необходимость экранирования определенного идентификатора (например, * путем заключения в кавычки double), чтобы не запутать анализатор. * * Интерфейс sqlite3_keyword_count() возвращает количество различных * ключевых слов, понятных SQLite. * * Интерфейс sqlite3_keyword_name(N,Z,L) находит N-е ключевое слово на основе 0 и * делает *Z pointer на это ключевое слово, выраженное как UTF8, и записывает количество * byte в ключевом слове в *L. string, на которую указывает *Z, не заканчивается * нулем. Подпрограмма sqlite3_keyword_name(N,Z,L) возвращает * SQLITE_OK, если N находится в заданных пределах, и SQLITE_ERROR, если нет. Если Z * или L являются NULL или недопустимыми pointer, то вызовы * sqlite3_keyword_name(N,Z,L) приводят к неопределенному поведению. * * Интерфейс sqlite3_keyword_check(Z,L) проверяет, является ли * L-байтовый идентификатор UTF8, на который указывает Z, ключевым словом, возвращая ненулевое *, если оно есть, и ноль, если нет. * * parser, используемый SQLite, прощает ошибки. Часто можно использовать * ключевое слово в качестве идентификатора, если такое использование * не приводит к неоднозначности синтаксического анализа. Например, оператор * "CREATE TABLE BEGIN(REPLACE,PRAGMA,END);" принимается SQLite и * создает новую таблицу с именем "BEGIN" с тремя столбцами с именами * "REPLACE", "PRAGMA",  и "END". Тем не менее, рекомендуется * избегать использования ключевых слов в качестве идентификаторов. Общие методы, используемые для предотвращения конфликтов имен ключевых слов, включают: * <ul> * <li>  Поместите все имена идентификаторов в кавычки double. Это официальный * SQL способ экранирования имен идентификаторов. * <li> Поместите имена идентификаторов внутри [...]. Это не стандартный SQL, * но это то, что делает сервер SQL, и поэтому многие программисты * используют этот метод. * <li> Начинайте каждый идентификатор с буквы "Z", поскольку никакие ключевые слова SQL не начинаются * с "Z". * <li> . Включите цифру где-нибудь в каждом имени идентификатора. * </ul> * * Обратите внимание, что количество ключевых слов, распознаваемых SQLite, может зависеть * от параметров времени компиляции. Например, "VACUUM" не является ключевым словом, если * SQLite скомпилирован с опцией [-DSQLITE_OMIT_VACUUM]. Кроме того, * в будущие выпуски SQLite могут быть добавлены новые ключевые слова.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_keyword_count`](../db.lm2#L28635):**

```lm2
db\sql\sqlite3\keyword_count()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sqlite3.h:8780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8780) · [sqlite3.h:8827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8827)


<a id="method-capi_b196f5b13addebd0"></a>
## `sqlite3_keyword_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | — |
| `arg2` | `const_char_ptr_ptr` | — |
| `arg3` | `@int` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_keyword_name ( int , const char * * , int * )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_keyword_name`](../db.lm2#L25058):**

```lm2
db\sql\sqlite3\keyword_name(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:8828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8828)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_02f9f96f8b777502"></a>
## `sqlite3_last_insert_rowid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |

**Тип результата LMX:** `sqlite3_int64`.

```c
SQLITE_API sqlite3_int64 sqlite3_last_insert_rowid ( sqlite3 * )
```

* CAPI3REF: идентификатор последней вставки * METHOD: sqlite3 * * ^Каждая запись в большинстве таблиц SQLite (за исключением [WITHOUT ROWID] tables) * имеет уникальный подписанный bit 64 * integer ключ, называемый [ROWID | "rowid"]. ^Идентификатор строки всегда доступен * как необъявленный столбец с именем ROWID, OID, или _ROWID_, если эти * имена также не используются явно объявленными столбцами. ^Если * в таблице есть столбец type [INTEGER PRIMARY KEY] , то этот столбец * является другим псевдонимом для идентификатора строки. * * ^Интерфейс sqlite3_last_insert_rowid(D) обычно возвращает [rowid] * самого последнего успешного [INSERT] в таблицу rowid или [виртуальную таблицу] * при подключении к базе данных D. ^Вставки в [WITHOUT ROWID] таблицы * не записываются. ^Если в соединении с базой данных D не было ни одного успешного ввода [INSERT] в таблицы rowid, то sqlite3_last_insert_rowid(D) возвращает * ноль. * * Значение, возвращаемое этой function, не только устанавливается автоматически при вставке строк в таблицы * базы данных, но и может быть установлено явно с помощью * [sqlite3_set_last_insert_rowid()] * * Некоторые реализации виртуальных таблиц могут INSERT добавлять строки в таблицы rowid как часть * фиксации транзакции (например, для сброса данных, накопленных в memory * на диск). В этом случае последующие вызовы этой function возвращают * идентификатор строки, связанный с этими внутренними операциями INSERT, что приводит * к неинтуитивным результатам. Реализации виртуальных таблиц, которые записывают * таблицы rowid таким образом, могут избежать этой проблемы, восстанавливая исходное * значение rowid с помощью [sqlite3_set_last_insert_rowid()] перед возвратом * управления пользователю. * * ^(Если в триггере возникает [INSERT], то эта процедура * вернет [rowid] вставленной строки, пока триггер * работает. После завершения программы-триггера значение, возвращаемое * этой подпрограммой, возвращается к тому, которое было до запуска триггера.)^ * * ^[INSERT], который завершается неудачно из-за нарушения ограничения, не является * успешным [INSERT] и не меняет значение, возвращаемое этой * подпрограммой. ^ Таким образом, INSERT OR FAIL, INSERT OR IGNORE, INSERT OR ROLLBACK, *  и INSERT OR ABORT  не вносят никаких изменений в return value этой * процедуры, если их вставка не удалась. ^(Когда INSERT OR REPLACE *  обнаруживает нарушение ограничения, он не завершается. * INSERT продолжает завершаться после удаления строк, вызвавших * проблему с ограничением, поэтому INSERT OR REPLACE  всегда будет * изменять * return value этого интерфейса.)^ * * ^Для целей этой процедуры [INSERT] считается * успешным, даже если он впоследствии повторяется назад. * * Эта function доступна для операторов SQL через * [last_insert_rowid() SQL function]. * * Если отдельный thread выполняет новую [INSERT] в том же * соединении с базой данных во время работы function [sqlite3_last_insert_rowid()] * и, таким образом, изменяет последнюю вставку [rowid], * тогда значение, возвращаемое [sqlite3_last_insert_rowid()] является * непредсказуемым и может не совпадать ни со старой, ни с новой * последней вставкой [rowid].

* Вернуть ROWID самой последней вставки.

**Нативный результат:** `sqlite3_int64`.

**Форма вызова [`sqlite3_last_insert_rowid`](../db.lm2#L28962):**

```lm2
db\sql\sqlite3\last_insert_rowid(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:189481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L189481) · [sqlite3.h:2735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2735) · [sqlite3.h:2795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2795) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_ddd759b981d420d6"></a>
## `sqlite3_libversion`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_char_ptr`.

```c
SQLITE_API const char * sqlite3_libversion ( void )
```

реализация-OF: R-53536-42575 function sqlite3_libversion() возвращает * pointer на строковую константу sqlite3_version[].

**Нативный результат:** `const char *`.

**Форма вызова [`sqlite3_libversion`](../db.lm2#L28602):**

```lm2
db\sql\sqlite3\libversion()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sqlite3.c:188446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L188446) · [sqlite3.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L189)


<a id="method-capi_606884d65faa1050"></a>
## `sqlite3_libversion_number`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_libversion_number ( void )
```

реализация-OF: R-35210-63508 function sqlite3_libversion_number() * возвращает integer, равное SQLITE_VERSION_NUMBER.

**Нативный результат:** `int`.

**Пример LMX:**

```lm2
db\sql\sqlite3\libversion_number()
```

Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 3054001. Пример не запускался (NOT_RUN).

**Форма вызова [`sqlite3_libversion_number`](../db.lm2#L28642):**

```lm2
db\sql\sqlite3\libversion_number()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sqlite3.c:188459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L188459) · [sqlite3.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L191)


<a id="method-capi_55cb1f20c8f9f1e2"></a>
## `sqlite3_limit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |
| `id` | `int` | — |
| `newVal` | `int` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_limit ( sqlite3 * , int id , int newVal )
```

* CAPI3REF: Ограничения времени выполнения * METHOD: sqlite3 * * ^(Этот интерфейс позволяет ограничивать размер различных конструкций * на основе соединения. Первый parameter — это * [соединение с базой данных], ограничение которого должно быть установлено или запрошено. Второй parameter — это одна из [категорий ограничений], которые определяют * class конструкций с ограничением по размеру. Третий parameter — это * новое ограничение для этого build.)^ * * ^Если новый предел является отрицательным числом, предел не изменяется. * ^(Для каждой категории пределов SQLITE_LIMIT_<i>NAME</i>  существует * [limits | жесткая верхняя граница] *, установленная во время компиляции макросом препроцессора C, называемым * [limits | SQLITE_MAX_<i>NAME</i>]. * (. "_LIMIT_" в названии меняется на "_MAX_".))^ * ^Попытки увеличить предел выше его жесткой верхней границы * выполняются без уведомления. усечено до жесткой верхней границы. * * ^Независимо от того, был ли изменен лимит, интерфейс * [sqlite3_limit()] возвращает предыдущее значение лимита. * ^Следовательно, чтобы найти текущее значение предела, не меняя его, * просто вызовите этот интерфейс с третьим parameter, установленным в -1. * * Ограничения времени выполнения предназначены для использования в приложениях, которые управляют * как собственной внутренней базой данных, так и базами данных, контролируемыми * ненадежными внешними источниками. Примером приложения может быть * веб-браузер, имеющий собственные базы данных для хранения истории и * отдельные базы данных, управляемые приложениями JavaScript, загруженными * из Интернета. Внутренним базам данных могут быть * установлены большие ограничения по умолчанию. Базам данных, управляемых внешними источниками, могут * быть установлены гораздо меньшие ограничения, предназначенные для предотвращения * атак типа «отказ в обслуживании». Разработчики также могут захотеть использовать интерфейс [sqlite3_set_authorizer()] * для дальнейшего управления ненадежными SQL. Размер базы данных, * созданной ненадежным сценарием, можно ограничить с помощью * [max_page_count] [PRAGMA]. * * Новые категории ограничения времени выполнения могут быть добавлены в будущих выпусках.

* Изменение значения лимита.  Сообщите старое значение.
* Если указан неверный index предела, сообщите -1.
* Не вносите изменений, но все равно сообщите старое значение, если
* новый лимит отрицательный.
*
* Новый нижний предел не уменьшает существующие конструкции.
* Он просто предотвращает создание новых конструкций, превышающих лимит.
* от формирования.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_limit`](../db.lm2#L26978):**

```lm2
db\sql\sqlite3\limit(input_arg1 input_id input_newVal)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:191397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L191397) · [sqlite3.h:4342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4342) · [sqlite3.h:4382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4382) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_1b542938561bb8be"></a>
## `sqlite3_load_extension`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | Загрузить extension в это database connection |
| `zFile` | `const_char_ptr` | Имя shared library с extension |
| `zProc` | `const_char_ptr` | Entry point. Если 0, выводится из zFile |
| `pzErrMsg` | `@@char` | Если не 0, сюда записывается error message. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_load_extension ( sqlite3 * db , const char * zFile , const char * zProc , char * * pzErrMsg )
```

* CAPI3REF: загрузить расширение * METHOD: sqlite3 * * ^Этот интерфейс загружает библиотеку расширений SQLite из указанного файла. * * ^Интерфейс sqlite3_load_extension() пытается загрузить библиотеку * [расширение SQLite], содержащуюся в файле zFile. Если * файл не может быть загружен напрямую, предпринимаются попытки загрузить * с добавлением различных расширений имени файла, специфичных для операционной системы. * Например, если "samplelib" не может быть загружен, то можно * также попробовать такие имена, как * "samplelib.so" или "samplelib.dylib" или "samplelib.dll". * * ^Точка входа — zProc. * ^(zProc может быть 0, и в этом случае SQLite попытается придумать * имя точки входа самостоятельно. Сначала он пробует "sqlite3_extension_init". * Если это не сработает, он пробует имена в форме "sqlite3_X_init" * где X состоит из строчных букв, эквивалентных всем буквенным * символам ASCII или всем ASCII буквенно-цифровые символы в имени файла от * последнего "/" до первого следующего за "." и опуская начальные "lib".)^ * ^Интерфейс sqlite3_load_extension() возвращает * [SQLITE_OK] в случае успеха и [SQLITE_ERROR] в случае успеха. что-то идет не так. * ^Если произошла ошибка и pzErrMsg не является 0, то интерфейс * [sqlite3_load_extension()] попытается * заполнить *pzErrMsg текстом сообщения об ошибке, хранящимся в memory, * полученным из [sqlite3_malloc()]. Вызывающая function * должна освободить эту memory, вызвав [sqlite3_free()]. * * ^Загрузка расширений должна быть включена с помощью * [sqlite3_enable_load_extension()] или * [sqlite3_db_config](db,[SQLITE_DBCONFIG_ENABLE_LOAD_EXTENSION],1,NULL) * ) перед вызовом этого API, * в противном случае будет возвращена ошибка. * * Предупреждение системы безопасности: рекомендуется использовать * [SQLITE_DBCONFIG_ENABLE_LOAD_EXTENSION] method для включения только этого * интерфейса. Следует избегать использования интерфейса [sqlite3_enable_load_extension()] *. Это оставит function SQL [load_extension()] * отключенной и не позволит внедрениям SQL предоставить злоумышленникам * доступ к возможностям загрузки расширений. * * См. также [load_extension() SQL function].

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_load_extension`](../db.lm2#L25878):**

```lm2
db\sql\sqlite3\load_extension(input_db input_zFile input_zProc input_pzErrMsg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:7579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7579) · [sqlite3.h:7623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7623) · [sqlite3.c:7945](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L7945) · [sqlite3.c:7948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L7948) · [sqlite3.c:7946](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L7946) · [sqlite3.c:7947](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L7947)


<a id="method-capi_fa80c4e4839a61cb"></a>
## `sqlite3_log`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `iErrCode` | `int` | — |
| `zFormat` | `const_char_ptr` | — |
| `varargs` | `[]lmx` | — |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

```c
SQLITE_API void sqlite3_log ( int iErrCode , const char * zFormat , ... )
```

* CAPI3REF: Интерфейс регистрации ошибок * * ^Интерфейс [sqlite3_log()] записывает сообщение в [журнал ошибок] *, установленный опцией [SQLITE_CONFIG_LOG] для [sqlite3_config()]. * ^Если ведение журнала включено, string zFormat и последующие argument * используются с [sqlite3_snprintf()] для генерации окончательной выходной string. * * Интерфейс sqlite3_log() предназначен для использования такими расширениями, как * виртуальные таблицы, function сортировки и function SQL. Хотя * нет ничего, что могло бы помешать приложению вызвать sqlite3_log(), это * считается дурным тоном. * * string zFormat не должна быть NULL. * * Чтобы избежать взаимоблокировок и других проблем с потоками, процедура sqlite3_log() * не будет использовать динамически выделяемую memory. Сообщение журнала хранится в * buffer фиксированной длины в stack. Если сообщение журнала длиннее * нескольких сотен символов, оно будет усечено до длины * buffer.

**Нативный результат:** `void`.

**Форма вызова `sqlite3_log`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [sqlite3.h:10020](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10020) · [sqlite3.h:10041](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10041)


<a id="method-capi_05fedbb2254059fa"></a>
## `sqlite3_malloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | — |

**Тип результата LMX:** `@`.

```c
SQLITE_API void * sqlite3_malloc ( int )
```

* CAPI3REF: Подсистема распределения memory * * Ядро SQLite использует эти три процедуры для всех собственных * потребностей внутреннего распределения memory. "Core" в предыдущем предложении * не включает реализацию [VFS] для конкретной операционной системы. * Windows VFS использует собственные malloc() и free() для некоторых операций. * * ^Процедура sqlite3_malloc() возвращает pointer на блок * memory длиной не менее N byte, где N — parameter. * ^Если sqlite3_malloc() не может получить достаточно свободной * memory, она возвращает pointer NULL. ^Если parameter N до * sqlite3_malloc() равен нулю или отрицателен, то sqlite3_malloc() возвращает * pointer NULL. * * ^Процедура sqlite3_malloc64(N) работает так же, как * sqlite3_malloc(N), за исключением того, что N является unsigned 64-битным integer вместо * signed 32-битного integer. * * ^Вызов sqlite3_free() с pointer, ранее * возвращенным sqlite3_malloc() или sqlite3_realloc(), освобождает эту memory, * чтобы ее можно было использовать повторно. ^Программа sqlite3_free() * неактивна, если она вызывается с pointer NULL. Передача pointer NULL * в sqlite3_free() безвредна. После освобождения memory * не должна ни читаться, ни записываться. Даже чтение ранее освобожденной * memory может привести к сбою сегментации или другой серьезной ошибке. * Повреждение memory, ошибка сегментации или другая серьезная ошибка * может возникнуть, если sqlite3_free() вызывается с pointer, отличным от NULL, который * не был получен из sqlite3_malloc() или sqlite3_realloc(). * * ^Интерфейс sqlite3_realloc(X,N) пытается изменить размер * предыдущего memory allocation X так, чтобы он был не менее N byte. * ^Если parameter X для sqlite3_realloc(X,N) * является pointer NULL, то его поведение идентично вызову * sqlite3_malloc(N). * ^Если parameter N для sqlite3_realloc(X,N) равен нулю или * отрицателен, то поведение точно такое же, как при вызове * sqlite3_free(X). * ^sqlite3_realloc(X,N) возвращает pointer на memory allocation * размером не менее N byte или NULL, если memory недостаточно. * ^Если M — размер предыдущего выделения, то min(N,M) byte * предыдущего выделения копируются в начало buffer, возвращаемого * sqlite3_realloc(X,N), и предыдущее выделение освобождается. * ^Если sqlite3_realloc(X,N) возвращает NULL и N положительно, то * предыдущее выделение не освобождается. * * ^Интерфейс sqlite3_realloc64(X,N) работает так же, как * sqlite3_realloc(X,N), за исключением того, что N представляет собой 64-битное integer без знака, а не 32-битное integer со знаком. * * ^Если X — это memory allocation, ранее полученное с помощью sqlite3_malloc(), * sqlite3_malloc64(), sqlite3_realloc(),  или sqlite3_realloc64(), то * sqlite3_msize(X) возвращает размер этого memory allocation в byte. * ^Значение, возвращаемое sqlite3_msize(X), может быть больше, чем количество * byte, запрошенных при выделении X. ^Если X является pointer NULL, то * sqlite3_msize(X) возвращает ноль. Если X указывает на что-то, что не * является началом memory allocation, или если он указывает на ранее * допустимое memory allocation, которое теперь освобождено, то поведение * sqlite3_msize(X) является неопределенным и, возможно, вредным. * * ^memory, возвращаемая sqlite3_malloc(), sqlite3_realloc(), * sqlite3_malloc64(),  и sqlite3_realloc64() *, всегда выравнивается как минимум по границе byte 8 или по границе byte * 4, если используется опция времени компиляции [SQLITE_4_BYTE_ALIGNED_MALLOC] *. * * argument pointer на [sqlite3_free()] и [sqlite3_realloc()] * должны быть либо NULL, либо pointer, полученными в результате предыдущего * вызова [sqlite3_malloc()] или [sqlite3_realloc()], которые * еще не были выпущены. * * Приложение не должно читать или записывать какую-либо часть * блока memory после его освобождения с помощью * [sqlite3_free()] или [sqlite3_realloc()].

* Эта версия распределения memory предназначена для использования приложением.
* Сначала убедитесь, что подсистема memory инициализирована, затем выполните
* распределение.

**Нативный результат:** `void *`.

**Форма вызова [`sqlite3_malloc`](../db.lm2#L24898):**

```lm2
db\sql\sqlite3\malloc(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:32137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L32137) · [sqlite3.h:3259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3259) · [sqlite3.h:3334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3334)


<a id="method-capi_956c26367beba6a0"></a>
## `sqlite3_malloc64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `sqlite3_uint64` | — |

**Тип результата LMX:** `@`.

```c
SQLITE_API void * sqlite3_malloc64 ( sqlite3_uint64 )
```

**Нативный результат:** `void *`.

**Форма вызова [`sqlite3_malloc64`](../db.lm2#L30556):**

```lm2
db\sql\sqlite3\malloc64(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:3335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3335)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4f3044ac5f1062a1"></a>
## `sqlite3_memory_alarm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `sqlite3_memory_alarm_arg1_callback` | — |
| `arg2` | `@` | — |
| `arg3` | `sqlite3_int64` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API SQLITE_DEPRECATED int sqlite3_memory_alarm ( void ( * ) ( void * , sqlite3_int64 , int ) , void * , sqlite3_int64 )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_memory_alarm`](../db.lm2#L28513):**

```lm2
db\sql\sqlite3\memory_alarm(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:6057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6057)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0b8d7127c8a2e91e"></a>
## `sqlite3_memory_highwater`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `resetFlag` | `int` | — |

**Тип результата LMX:** `sqlite3_int64`.

```c
SQLITE_API sqlite3_int64 sqlite3_memory_highwater ( int resetFlag )
```

* Возвращает максимальный объем memory, который когда-либо был * извлечен с момента начала этого процесса * или с момента последнего сброса.

**Нативный результат:** `sqlite3_int64`.

**Форма вызова [`sqlite3_memory_highwater`](../db.lm2#L24922):**

```lm2
db\sql\sqlite3\memory_highwater(input_resetFlag)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:32029](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L32029) · [sqlite3.h:3365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3365)


<a id="method-capi_18e4c749ed01b616"></a>
## `sqlite3_memory_used`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sqlite3_int64`.

```c
SQLITE_API sqlite3_int64 sqlite3_memory_used ( void )
```

* CAPI3REF: Статистика memory allocator * * SQLite предоставляет эти два интерфейса для отчетов о состоянии * процедур [sqlite3_malloc()], [sqlite3_free()], and [sqlite3_realloc()] *, которые образуют встроенную подсистему распределения memory. * * ^Процедура [sqlite3_memory_used()] возвращает количество byte * свободной memory в данный момент (выделенной, но не освобожденной). * ^Процедура [sqlite3_memory_highwater()] возвращает максимальное * значение [sqlite3_memory_used()] с момента последнего сброса верхней отметки *. ^Значения, возвращаемые [sqlite3_memory_used()] и * [sqlite3_memory_highwater()] включают любые служебные данные, * добавленные SQLite в его реализации [sqlite3_malloc()], * но не служебные данные, добавленные любыми подпрограммами базовой системной библиотеки, * которые может вызывать [sqlite3_malloc()]. * * ^Отметка верхнего уровня memory сбрасывается на текущее значение * [sqlite3_memory_used()] тогда и только тогда, когда parameter * [sqlite3_memory_highwater()] имеет значение true. ^Значение, возвращаемое * функцией [sqlite3_memory_highwater(1)] , является высшей точкой * до сброса.

* Возвращает объем memory, извлеченный в данный момент.

**Нативный результат:** `sqlite3_int64`.

**Форма вызова [`sqlite3_memory_used`](../db.lm2#L28684):**

```lm2
db\sql\sqlite3\memory_used()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sqlite3.c:32020](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L32020) · [sqlite3.h:3341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3341) · [sqlite3.h:3364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3364)


<a id="method-capi_4f38b9ae2f16c987"></a>
## `sqlite3_mprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const_char_ptr` | — |
| `varargs` | `[]lmx` | — |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `@char`.

```c
SQLITE_API char * sqlite3_mprintf ( const char * , ... )
```

* CAPI3REF: function печати форматированных string * * Эти процедуры аналогичны function семейства "printf()" * из стандартной библиотеки C. * Эти процедуры понимают большинство распространенных parameter форматирования из * стандартной библиотеки printf() * ​​плюс некоторые дополнительные нестандартные format ([%q], [%Q], [%w] и [%z]). * Подробности смотрите в документации по [встроенному printf()]. * * ^Процедуры sqlite3_mprintf() и sqlite3_vmprintf() записывают свои * результаты в memory, полученные из [sqlite3_malloc64()]. * string, возвращаемые этими двумя процедурами, должны быть * освобождены с помощью [sqlite3_free()]. ^Обе подпрограммы возвращают * pointer NULL, если [sqlite3_malloc64()] не может выделить достаточно * memory для хранения результирующей string. * * ^(Процедура sqlite3_snprintf() похожа на "snprintf()" из * стандартной библиотеки C. Результат записывается в * buffer, предоставленный в качестве второго parameter, размер которого задается * первым parameter. Обратите внимание, что порядок * первых двух parameter обратный по сравнению с snprintf().)^ Это * историческая случайность, которую невозможно исправить без нарушения * обратной совместимости. ^(Обратите также внимание, что sqlite3_snprintf() * возвращает pointer на свой buffer вместо количества * символов, фактически записанных в buffer.)^ Мы признаем, что * количество записанных символов было бы более полезным возвращаемым * значением, но теперь мы не можем изменить реализацию sqlite3_snprintf() * без нарушения совместимости. * * ^Пока размер buffer больше нуля, sqlite3_snprintf() * гарантирует, что buffer всегда заканчивается нулем. ^Первый * parameter "n" — это общий размер buffer, включая место * для нулевого терминатора. Таким образом, самая длинная string, которую можно * записать полностью, будет состоять из n-1 символов. * * ^Процедура sqlite3_vsnprintf() представляет собой версию sqlite3_snprintf() с переменным числом аргументов. * * См. также: [встроенная function printf()], [function printf() SQL]

**Нативный результат:** `char *`.

**Форма вызова `sqlite3_mprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [sqlite3.h:3214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3214) · [sqlite3.h:3254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3254)


<a id="method-capi_e6a958b8348191a0"></a>
## `sqlite3_msize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@` | — |

**Тип результата LMX:** `sqlite3_uint64`.

```c
SQLITE_API sqlite3_uint64 sqlite3_msize ( void * )
```

**Нативный результат:** `sqlite3_uint64`.

**Форма вызова [`sqlite3_msize`](../db.lm2#L28711):**

```lm2
db\sql\sqlite3\msize(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:3339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3339)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_07e943bfa74782ac"></a>
## `sqlite3_mutex_alloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | — |

**Тип результата LMX:** `@sqlite3_mutex`.

```c
SQLITE_API sqlite3_mutex * sqlite3_mutex_alloc ( int )
```

* CAPI3REF: mutex * * Ядро SQLite использует эти процедуры для * синхронизации thread. Хотя они предназначены для внутреннего * использования SQLite, коду, связывающемуся с SQLite, * разрешено использовать любую из этих подпрограмм. * * Исходный код SQLite содержит несколько реализаций * этих процедур mutex. Соответствующая реализация * выбирается автоматически во время компиляции. Следующие * реализации доступны в ядре SQLite: * * <ul> * <li> SQLITE_MUTEX_PTHREADS * <li> SQLITE_MUTEX_W32 * <li> SQLITE_MUTEX_NOOP * </ul> * *  Реализация SQLITE_MUTEX_NOOP представляет собой набор процедур, * которые не выполняют реальной блокировки и подходят для использования * в однопоточном приложении. Реализации SQLITE_MUTEX_PTHREADS и * SQLITE_MUTEX_W32 подходят для использования в Unix * и Windows. * * * ^Процедура sqlite3_mutex_alloc() выделяет новый * mutex и возвращает pointer на него. ^Процедура sqlite3_mutex_alloc() * возвращает NULL, если не удается выделить запрошенный * mutex. argument sqlite3_mutex_alloc() должна быть одна из следующих * integer констант: * * <ul> * <li> SQLITE_MUTEX_FAST * <li> SQLITE_MUTEX_RECURSIVE * <li> SQLITE_MUTEX_STATIC_MAIN * <li> SQLITE_MUTEX_STATIC_MEM * <li> SQLITE_MUTEX_STATIC_OPEN * <li> SQLITE_MUTEX_STATIC_PRNG * <li> SQLITE_MUTEX_STATIC_LRU * <li> SQLITE_MUTEX_STATIC_PMEM * <li> SQLITE_MUTEX_STATIC_APP1 * <li> SQLITE_MUTEX_STATIC_APP2 * <li> SQLITE_MUTEX_STATIC_APP3 * <li> SQLITE_MUTEX_STATIC_VFS1 * <li> SQLITE_MUTEX_STATIC_VFS2 * <li> SQLITE_MUTEX_STATIC_VFS3 * </ul> * * ^Первые две константы (SQLITE_MUTEX_FAST и SQLITE_MUTEX_RECURSIVE) * заставляют sqlite3_mutex_alloc() создать * новый mutex. ^Новый mutex является рекурсивным при использовании SQLITE_MUTEX_RECURSIVE *, но не обязательно так при использовании SQLITE_MUTEX_FAST. * Реализации mutex не нужно * делать различие между SQLITE_MUTEX_RECURSIVE и SQLITE_MUTEX_FAST, если она * этого не хочет. SQLite будет запрашивать рекурсивный mutex * только в тех случаях, когда он действительно необходим. Если на хост-платформе доступна более быстрая нерекурсивная реализация mutex *, подсистема mutex * может вернуть такой mutex в ответ на SQLITE_MUTEX_FAST. * * ^Другие разрешенные parameter sqlite3_mutex_alloc() (любые * кроме SQLITE_MUTEX_FAST и SQLITE_MUTEX_RECURSIVE) возвращают * pointer на уже существовавший статический mutex. ^Текущая версия SQLite * использует девять статических mutex. В будущих версиях SQLite* могут быть добавлены дополнительные статические mutex. Статические mutex * предназначены только для внутреннего использования SQLite. Приложения, использующие mutex SQLite, должны * использовать только динамические mutex, возвращаемые SQLITE_MUTEX_FAST или * SQLITE_MUTEX_RECURSIVE. * * ^Обратите внимание, что если используется один из parameter динамического mutex (SQLITE_MUTEX_FAST * или SQLITE_MUTEX_RECURSIVE), то sqlite3_mutex_alloc() * возвращает другой mutex при каждом вызове. ^Для статических * type mutex один и тот же mutex возвращается при каждом вызове, * имеющем один и тот же номер type. * * ^Процедура sqlite3_mutex_free() освобождает ранее * выделенный динамический mutex. Попытка освободить статический * mutex приводит к неопределенному поведению. * * ^Процедуры sqlite3_mutex_enter() и sqlite3_mutex_try() пытаются * войти во mutex. ^Если другой thread уже находится внутри mutex, * sqlite3_mutex_enter() заблокируется, а sqlite3_mutex_try() вернет * SQLITE_BUSY. ^Интерфейс sqlite3_mutex_try() возвращает [SQLITE_OK] * при успешном вводе. ^(mutex, созданные с использованием * SQLITE_MUTEX_RECURSIVE, могут быть введены несколько раз одним и тем же thread. * В таких случаях * mutex должен быть закрыт одинаковое количество раз, прежде чем другой thread * сможет войти в него.)^ Если один и тот же thread пытается войти в любой mutex, * кроме SQLITE_MUTEX_RECURSIVE, более одного раза, поведение не определено. * * ^(Некоторые системы (например, Windows 95) не поддерживают операцию *, реализуемую sqlite3_mutex_try(). В этих системах sqlite3_mutex_try() * всегда будет возвращать SQLITE_BUSY. В большинстве случаев ядро SQLite использует только * sqlite3_mutex_try() в качестве оптимизации, так что это * приемлемое поведение. Исключением являются сборки unix, в которых установлена опция сборки *SQLITE_ENABLE_SETLK_TIMEOUT. В этом случае требуется работающий * sqlite3_mutex_try().)^ * * ^Процедура sqlite3_mutex_leave() завершает mutex, который был * ранее введен тем же thread. Поведение * не определено, если mutex в настоящий момент не введен * вызывающим thread или в данный момент не выделен. * * ^Если argument sqlite3_mutex_enter(), sqlite3_mutex_try(), * sqlite3_mutex_leave(),  или sqlite3_mutex_free() является pointer NULL, * то любая из четырех подпрограмм ведет себя как неактивная. * * См. также: [sqlite3_mutex_held()] и [sqlite3_mutex_notheld()].

* Получить pointer на статический mutex или выделить новый динамический.

**Нативный результат:** `sqlite3_mutex *`.

**Форма вызова [`sqlite3_mutex_alloc`](../db.lm2#L24911):**

```lm2
db\sql\sqlite3\mutex_alloc(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:30657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L30657) · [sqlite3.h:8398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8398) · [sqlite3.h:8507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8507)


<a id="method-capi_525e7e1d3ff5956c"></a>
## `sqlite3_mutex_enter`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_mutex` | — |

```c
SQLITE_API void sqlite3_mutex_enter ( sqlite3_mutex * )
```

* Получить mutex p. Если mutex уже есть в каком-то другом thread, заблокируйте * до тех пор, пока он не будет получен.

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_mutex_enter`](../db.lm2#L29208):**

```lm2
db\sql\sqlite3\mutex_enter(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:30688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L30688) · [sqlite3.h:8509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8509)


<a id="method-capi_d944ff9d9ec14f13"></a>
## `sqlite3_mutex_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_mutex` | — |

```c
SQLITE_API void sqlite3_mutex_free ( sqlite3_mutex * )
```

* Освободите динамический mutex.

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_mutex_free`](../db.lm2#L29214):**

```lm2
db\sql\sqlite3\mutex_free(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:30678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L30678) · [sqlite3.h:8508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8508)


<a id="method-capi_33262f6be9ec88ef"></a>
## `sqlite3_mutex_held`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_mutex` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_mutex_held ( sqlite3_mutex * )
```

* CAPI3REF: процедуры проверки mutex * * Процедуры sqlite3_mutex_held() и sqlite3_mutex_notheld() * предназначены для использования внутри операторов Assert(). Ядро SQLite * никогда не использует эти процедуры, за исключением случаев, когда используется метод Assert(), и приложениям * рекомендуется следовать указаниям ядра. Ядро SQLite * обеспечивает реализацию этих процедур только при его компиляции * с flag SQLITE_DEBUG. Внешние реализации mutex * необходимы для предоставления этих подпрограмм только в том случае, если SQLITE_DEBUG * определен и если NDEBUG не определен. * * Эти процедуры должны возвращать значение true, если mutex в их argument * удерживается или не удерживается вызывающим thread соответственно. * * Реализация не обязана предоставлять версии этих * подпрограмм, которые действительно работают. Если реализация не предоставляет рабочие * версии этих подпрограмм, она должна, по крайней мере, предоставлять заглушки, которые * всегда возвращают true, чтобы не возникало ложных ошибок утверждения. * * Если argument sqlite3_mutex_held() является pointer NULL, то * процедура должна вернуть 1. Это кажется нелогичным, поскольку * очевидно, что mutex не может быть удержан, если он не существует. Но * причина, по которой mutex не существует, заключается в том, что сборка * не использует mutex. И мы не хотим, чтобы метод Assert(), содержащий * вызов sqlite3_mutex_held(), завершился неудачей, поэтому ненулевой возврат * является подходящим решением. Интерфейс sqlite3_mutex_notheld() * также должен возвращать 1 при наличии pointer NULL.

* Подпрограммы sqlite3_mutex_held() и sqlite3_mutex_notheld() являются
* предназначено для использования внутри операторов Assert().
*
* Поскольку эти процедуры вызывают ложноположительные оповещения в TSAN, отключите
* их (заставить их всегда возвращать 1) при компиляции с TSAN.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_mutex_held`](../db.lm2#L29187):**

```lm2
db\sql\sqlite3\mutex_held(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:30726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L30726) · [sqlite3.h:8591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8591) · [sqlite3.h:8621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8621)


<a id="method-capi_4c739c9ac7f9538e"></a>
## `sqlite3_mutex_leave`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_mutex` | — |

```c
SQLITE_API void sqlite3_mutex_leave ( sqlite3_mutex * )
```

* Процедура sqlite3_mutex_leave() завершает mutex, который ранее был * введен тем же thread. Поведение не определено, если mutex * в настоящий момент не введен. Если в качестве argument передается pointer NULL, * эта function неактивна.

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_mutex_leave`](../db.lm2#L29222):**

```lm2
db\sql\sqlite3\mutex_leave(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:30712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L30712) · [sqlite3.h:8511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8511)


<a id="method-capi_f43ff774c78bd957"></a>
## `sqlite3_mutex_notheld`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_mutex` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_mutex_notheld ( sqlite3_mutex * )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_mutex_notheld`](../db.lm2#L29192):**

```lm2
db\sql\sqlite3\mutex_notheld(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:8622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8622)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9ef1e98e3456d537"></a>
## `sqlite3_mutex_try`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_mutex` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_mutex_try ( sqlite3_mutex * )
```

* Получить mutex p. В случае успеха верните SQLITE_OK. В противном случае, если mutex удерживается * другим thread и его невозможно получить, верните SQLITE_BUSY.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_mutex_try`](../db.lm2#L29199):**

```lm2
db\sql\sqlite3\mutex_try(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:30699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L30699) · [sqlite3.h:8510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8510)


<a id="method-capi_c7cbab6993113a77"></a>
## `sqlite3_next_stmt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pDb` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |
| `pStmt` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |

**Тип результата LMX:** `@sqlite3_stmt`.

```c
SQLITE_API sqlite3_stmt * sqlite3_next_stmt ( sqlite3 * pDb , sqlite3_stmt * pStmt )
```

* CAPI3REF: найти следующий подготовленный оператор * METHOD: sqlite3 * * ^Этот интерфейс возвращает pointer на следующий [подготовленный оператор] после * pStmt, связанный с [соединением с базой данных] pDb. ^Если pStmt — это NULL *, то этот интерфейс возвращает pointer на первый подготовленный оператор *, связанный с подключением к базе данных pDb. ^Если ни один подготовленный оператор * не удовлетворяет условиям этой процедуры, она возвращает NULL. * * pointer D [соединение с базой данных] в вызове * [sqlite3_next_stmt(D,S)] должен ссылаться на соединение с открытой * базой данных и, в частности, не должен быть pointer NULL.

* Возвращает pointer на следующий подготовленный оператор после связанного pStmt.
* при подключении к базе данных pDb.  Если pStmt равен NULL, верните первый
* подготовлен оператор для подключения к базе данных.  Верните NULL, если есть.
* их больше нет.

**Нативный результат:** `sqlite3_stmt *`.

**Форма вызова [`sqlite3_next_stmt`](../db.lm2#L27272):**

```lm2
db\sql\sqlite3\next_stmt(input_pDb input_pStmt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:95432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95432) · [sqlite3.h:7148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7148) · [sqlite3.h:7162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7162) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_9915dad03d3c7fbb"></a>
## `sqlite3_normalized_sql`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStmt` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |

**Тип результата LMX:** `const_char_ptr`.

```c
SQLITE_API const char * sqlite3_normalized_sql ( sqlite3_stmt * pStmt )
```

* Возвращает нормализованный SQL, связанный с подготовленным оператором.

**Нативный результат:** `const char *`.

**Форма вызова [`sqlite3_normalized_sql`](../db.lm2#L29414):**

```lm2
db\sql\sqlite3\normalized_sql(input_pStmt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:95522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95522) · [sqlite3.h:4733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4733) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_b1344ff538ee4437"></a>
## `sqlite3_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_char_ptr` | — |
| `ppDb` | `@@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_open ( const char * filename , sqlite3 * * ppDb )
```

* CAPI3REF: Открытие нового подключения к базе данных * CONSTRUCTOR: sqlite3 * * ^Эти процедуры открывают файл базы данных SQLite, как указано в argument * filename. ^argument имени файла интерпретируется как UTF-8  для * sqlite3_open() и sqlite3_open_v2() и как UTF-16  в собственном * byte order для sqlite3_open16(). ^(handle [соединения с базой данных] обычно * возвращается в *ppDb, даже если происходит ошибка. Единственным исключением является то, что * если SQLite не может выделить memory для хранения object [sqlite3], * в *ppDb будет записан NULL вместо pointer на object [sqlite3] *.)^ ^(Если база данных открыта (и/или создано) успешно, то * возвращается [SQLITE_OK]. В противном случае возвращается [error code].)^ ^Процедуры * [sqlite3_errmsg()] или [sqlite3_errmsg16()] можно использовать для получения * описания ошибки на английском языке после сбоя любой * процедуры sqlite3_open(). * * ^Кодировка по умолчанию — UTF-8  для баз данных, созданных с помощью * sqlite3_open() или sqlite3_open_v2(). ^Кодировка по умолчанию для баз данных, * созданных с помощью sqlite3_open16(), будет UTF-16  в собственном byte order. * * Независимо от того, происходит ли ошибка при открытии, ресурсы, * связанные с handle [подключения к базе данных], должны быть освобождены путем * передачи его в [sqlite3_close()], когда он больше не требуется. * * Интерфейс sqlite3_open_v2() работает аналогично sqlite3_open() * за исключением того, что он принимает два дополнительных parameter для дополнительного контроля * над новым соединением с базой данных. ^(parameter flags для * sqlite3_open_v2() должен включать как минимум одну из следующих * трех комбинаций flag:)^ * * <dl> * ^(<dt>[SQLITE_OPEN_READONLY]</dt> * <dd>База данных открывается в режиме read-only. Если база данных * еще не существует, возвращается ошибка.</dd>)^ * * ^(<dt>[SQLITE_OPEN_READWRITE]</dt> * <dd>База данных открывается read-write, если это возможно, или * read-only, если файл защищен от записи операционной * системой. В любом случае база данных должна уже существовать, в противном случае * возвращается ошибка. По историческим причинам, если открытие * в режиме чтения-записи не удается из-за уровня OS разрешений * делается попытка открыть ее в режиме read-only. [sqlite3_db_readonly()] может * использоваться для определения того, действительно ли база данных * доступна read-write.</dd>)^ * * ^(<dt>[SQLITE_OPEN_READWRITE] | [SQLITE_OPEN_CREATE]</dt> * <dd>База данных открывается read-write и создается, если * она еще не существует. Это поведение, которое всегда используется для * sqlite3_open() и sqlite3_open16().</dd>)^ * </dl> * * В дополнение к обязательным flag * также поддерживаются следующие дополнительные flag: * * <dl> * ^(<dt>[SQLITE_OPEN_URI]</dt> * <dd>Имя файла может интерпретироваться как URI, если этот flag установлен set.</dd>)^ * * ^(<dt>[SQLITE_OPEN_MEMORY]</dt> * <dd>База данных будет открыта как база данных в memory. База данных * именуется argument "filename" для целей совместного использования cache, * если включен режим общего cache, но в противном случае "filename" игнорируется. * </dd>)^ * * ^(<dt>[SQLITE_OPEN_NOMUTEX]</dt> * <dd>Новое соединение с базой данных будет использовать "multi-thread" * [режим потоковой обработки].)^ Это означает, что отдельные thread могут * использовать SQLite одновременно, при условии, что каждый thread использует * другое [соединение с базой данных]. * * ^(<dt>[SQLITE_OPEN_FULLMUTEX]</dt> * <dd>Новое соединение с базой данных будет использовать "serialized" * [режим потоковой обработки].)^ Это означает, что несколько thread могут * безопасно попытаться использовать одно и то же соединение с базой данных одновременно. * (mutex будут блокировать любой реальный параллелизм, но в этом режиме * попытка не причинит вреда.) * * ^(<dt>[SQLITE_OPEN_SHAREDCACHE]</dt> * <dd>База данных открывается с включенным [общим cache], переопределяя * настройку общего cache по умолчанию, предоставляемую * [sqlite3_enable_shared_cache()].)^ * [использование режима общего cache не рекомендуется] и, следовательно, возможности общего cache * могут быть опущены во многих сборках SQLite. В таких случаях * эта опция не используется. * * ^(<dt>[SQLITE_OPEN_PRIVATECACHE]</dt> * <dd>База данных открывается с отключенным [общим cache], переопределяя * настройку общего cache по умолчанию, предоставленную * [sqlite3_enable_shared_cache()].)^ * * [[OPEN_EXRESCODE]] ^(<dt>[SQLITE_OPEN_EXRESCODE]</dt> * <dd>Соединение с базой данных происходит в "extended result code mode". * Другими словами, база данных ведет себя так, как будто * [sqlite3_extended_result_codes(db,1)] вызывались при соединении с базой данных * сразу после создания соединения. Помимо установки * режима расширенного кода результата, этот flag также заставляет [sqlite3_open_v2()] * возвращать расширенный код результата. </dd> * * [[OPEN_NOFOLLOW]] ^(<dt>[SQLITE_OPEN_NOFOLLOW]</dt> * <dd>Имя файла базы данных не может содержать символическое значение. link</dd> * </dl>)^ * * Если третий parameter sqlite3_open_v2() не является одной из * обязательных комбинаций, показанных выше, в сочетании с другими * [SQLITE_OPEN_READONLY | SQLITE_OPEN_* bits] *, тогда поведение не определено. Исторические версии SQLite * молча игнорировали лишние bit в parameter flags для * sqlite3_open_v2(), однако такое поведение может не поддерживаться. * в будущие версии SQLite, поэтому приложения не должны * полагаться на него. Обратите внимание, что flag SQLITE_OPEN_EXCLUSIVE не используется * для sqlite3_open_v2(). SQLITE_OPEN_EXCLUSIVE * не вызывает * сбой при открытии, если база данных уже существует. flag SQLITE_OPEN_EXCLUSIVE * предназначен для использования [sqlite3_vfs|VFS interface]. только, а не * с помощью sqlite3_open_v2(). * * ^Четвертый parameter sqlite3_open_v2() — это имя object * [sqlite3_vfs], который определяет интерфейс операционной системы, который * должно использовать новое соединение с базой данных. ^Если четвертый parameter * является pointer NULL, то используется object по умолчанию [sqlite3_vfs]. * * ^Если имя файла — ":memory:", то для соединения * создается частная временная база данных в memory. ^Эта база данных в memory исчезнет, * когда соединение с базой данных будет закрыто. Будущие версии SQLite могут * использовать дополнительные специальные имена файлов, начинающиеся с символа ":". * Если имя файла базы данных действительно начинается с * символа ":", рекомендуется добавлять к имени файла путь, например * "./", чтобы избежать двусмысленности. * * ^Если имя файла представляет собой пустую string, то будет создана частная временная * база данных на диске. ^Эта частная база данных будет * автоматически удалена, как только соединение с базой данных будет закрыто. * * [[Имена файлов URI в sqlite3_open()]] <h3>URI Filenames</h3> * * ^Если включена интерпретация [URI filename] и argument имени файла * начинается с "file:", то имя файла интерпретируется как URI. ^URI * интерпретация имени файла включена, если flag [SQLITE_OPEN_URI] * установлен в третьем argument sqlite3_open_v2(), или если он * включен глобально с помощью опции [SQLITE_CONFIG_URI] с помощью * method [sqlite3_config()] или с помощью [SQLITE_USE_URI] опция времени компиляции. * Интерпретация имени файла URI отключена * по умолчанию, но будущие выпуски SQLite могут включать интерпретацию имени файла URI * по умолчанию. Дополнительную * информацию см. в "[URI filenames]". * * Имена файлов URI анализируются в соответствии с RFC 3986. ^Если URI содержит полномочия *, то это должна быть либо пустая string, либо string * "localhost". ^Если полномочия не являются пустой string или "localhost", вызывающей стороне возвращается ошибка *. ^Компонент фрагмента URI, * если он присутствует, игнорируется. * * ^SQLite использует компонент пути URI в качестве имени дискового файла, * содержащего базу данных. ^Если путь начинается с символа '/', * тогда он интерпретируется как абсолютный путь. ^Если путь не начинается * с '/' (это означает, что раздел полномочий опущен в URI) * тогда путь интерпретируется как относительный путь. * ^(В Windows первым компонентом абсолютного пути * является спецификация диска (например, "C:").)^ * * [[основные parameter запроса URI]] * Компонент запроса URI может содержать parameter, которые интерпретируются * либо самим SQLite, либо [VFS | пользовательская реализация VFS]. * SQLite и его встроенные [VFSes] интерпретируют * следующие parameter запроса: * * <ul> * <li> vfs : ^parameter "vfs" может использоваться для указания имени * object VFS, который предоставляет интерфейс операционной системы, который * должен использоваться для доступа к файлу базы данных на диске. ^Если для этой опции установлено значение * пустая string, используется object VFS по умолчанию. ^Указание неизвестного * VFS является ошибкой. ^ Если используется sqlite3_open_v2() и * присутствует опция vfs, то VFS, указанный в этой опции, имеет приоритет над * значением, переданным в качестве четвертого parameter в sqlite3_open_v2(). * * <li> mode : ^(parameter режима может быть установлен как "ro", "rw", * "rwc", , так и "memory". Попытка установить для него любое другое значение это * ошибка)^. * ^Если указан "ro", база данных открывается * read-only, как если бы flag [SQLITE_OPEN_READONLY] был установлен в * третьем argument функции sqlite3_open_v2(). ^Если для parameter режима установлено значение * "rw", то база данных открывается read-write (но не создания) * доступа, как если бы был * установлен SQLITE_OPEN_READWRITE (но не SQLITE_OPEN_CREATE). ^Значение "rwc" эквивалентно настройке * SQLITE_OPEN_READWRITE и SQLITE_OPEN_CREATE. ^Если для parameter режима * установлено значение "memory", то используется чистая [база данных в memory], которая никогда не читает * и не записывает с диска. ^Ошибкой является указание значения * parameter режима, которое является менее ограничительным, чем значение, указанное * flag, передаваемыми в третьем parameter в sqlite3_open_v2(). * * <li> cache : ^parameter cache может быть установлен как "shared", так и * "private". ^Установка "shared" эквивалентна установке bit * SQLITE_OPEN_SHAREDCACHE в argument flags, передаваемом в * sqlite3_open_v2(). ^Установка parameter cache на "private" * эквивалентна установке bit SQLITE_OPEN_PRIVATECACHE. * ^Если используется sqlite3_open_v2() и parameter "cache" присутствует в * имени файла URI, его значение переопределяет любое поведение, запрошенное установкой * SQLITE_OPEN_PRIVATECACHE или SQLITE_OPEN_SHAREDCACHE flag. * * <li> psow : ^parameter psow указывает, применяется или нет свойство * [powersafe overwrite] к носителю *, на котором находится файл базы данных. * * <li> nolock : ^parameter nolock — это boolean parameter запроса, * который, если он установлен, отключает блокировку файлов в режимах журнала отката. Это * полезно для доступа к базе данных в файловой системе, * которая не поддерживает блокировку. Внимание: повреждение базы данных может произойти, если два * или более процесса записывают данные в одну и ту же базу данных, и любой из этих * процессов использует nolock=1. * * <li> immutable : ^immutable parameter — это boolean parameter запроса, * который указывает, что файл базы данных хранится на * носителе, доступном read-only. ^Когда установлен immutable, SQLite предполагает, что * файл базы данных не может быть изменен даже процессом с более высокими * привилегиями, поэтому база данных открывается read-only, а все блокировки * и обнаружение изменений отключены. Внимание: Установка immutable * свойства в файле базы данных, который действительно изменяется, может * привести к неверным результатам запроса и/или ошибкам [SQLITE_CORRUPT]. * См. также: [SQLITE_IOCAP_IMMUTABLE]. * * </ul> * * ^Указание неизвестного parameter в компоненте запроса URI * не является ошибкой. Будущие версии SQLite могут * понимать дополнительные parameter запроса. Дополнительную информацию см. в "[query parameters with special meaning to SQLite]" *. * * [[URI примеры имен файлов]] <h3>URI примеры имен файлов</h3> * * <table border="1" align=center cellpadding=5> * <tr><th> URI filenames <th> Результаты * <tr><td> file:data.db <td> * Откройте файл "data.db" в текущем каталоге. * <tr><td> file:/home/fred/data.db * file:///home/fred/data.db * file://localhost/home/fred/data.db <td> * Откройте файл базы данных "/home/fred/data.db". * <tr><td> file://darkstar/home/fred/data.db <td> * Ошибка. "darkstar" не является признанным авторитетом. * <tr><td style="white-space:nowrap"> * file:///C:/Documents%20and%20Settings/fred/Desktop/data.db * <td> Только для Windows: откройте файл "data.db" на рабочем столе Фреда на диске * C:. Обратите внимание, что экранирование %20 в этом примере не является * строго обязательным - символы пробела могут использоваться * буквально * в именах файлов URI. * <tr><td> file:data.db?mode=ro&cache=private <td> * Откройте файл "data.db" в текущем каталоге для доступа read-only. * Независимо от того, включен ли режим общего cache по * умолчанию, используйте частный cache. * <tr><td> file:/home/fred/data.db?vfs=unix-dotfile <td> * Откройте файл "/home/fred/data.db". Используйте специальный VFS "unix-dotfile" * , который использует точечные файлы вместо рекомендательной блокировки posix. * <tr><td> file:data.db?mode=read-only <td> * Ошибка. "readonly" не является допустимым вариантом для parameter "mode". * Вместо этого используйте "ro": "file:data.db?mode=ro". * </table> * * ^URI шестнадцатеричные escape-последовательности (%HH) поддерживаются в компонентах пути и * запроса URI. Шестнадцатеричная escape-последовательность состоит из знака процента * — "%", за которым следуют ровно две шестнадцатеричные цифры *, определяющие значение октета. ^Перед интерпретацией компонентов пути или запроса имени файла * URI они кодируются с использованием UTF-8 , и все * шестнадцатеричные escape-последовательности заменяются одним byte, содержащим * соответствующий октет. Если этот процесс генерирует недопустимую кодировку UTF-8 encoding, * результаты не определены. * * Примечание для пользователей Windows: кодировка, используемая для argument имени файла * в sqlite3_open() и sqlite3_open_v2(), должна быть UTF-8, , а не какая бы * кодовая страница ни была определена в данный момент. Имена файлов, содержащие международные символы *, должны быть преобразованы в UTF-8  перед передачей их в * sqlite3_open() или sqlite3_open_v2(). * * Примечание для пользователей среды выполнения Windows: временный каталог должен быть установлен * до вызова sqlite3_open() или sqlite3_open_v2(). В противном случае различные * функции, требующие использования временных файлов, могут не работать. * * См. также: [sqlite3_temp_directory]

* Откройте новый handle базы данных.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_open`](../db.lm2#L25002):**

```lm2
db\sql\sqlite3\open(input_filename input_ppDb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:192101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192101) · [sqlite3.h:3750](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3750) · [sqlite3.h:4028](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4028) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_f3f4e2577c4c258b"></a>
## `sqlite3_open16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_void_ptr` | Имя файла database (UTF-16) |
| `ppDb` | `@@sqlite3` | [out] SQLite db handle |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_open16 ( const void * filename , sqlite3 * * ppDb )
```

* Откройте новый handle базы данных.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_open16`](../db.lm2#L25044):**

```lm2
db\sql\sqlite3\open16(input_filename input_ppDb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:192121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192121) · [sqlite3.h:4032](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4032) · [sqlite3.c:4354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4354) · [sqlite3.c:4355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4355)


<a id="method-capi_bfa0ea99e1c243fe"></a>
## `sqlite3_open_v2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_char_ptr` | Имя файла database (UTF-8) |
| `ppDb` | `@@sqlite3` | [out] SQLite db handle |
| `flags` | `int` | Flags |
| `zVfs` | `const_char_ptr` | Имя используемого VFS module |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_open_v2 ( const char * filename , sqlite3 * * ppDb , int flags , const char * zVfs )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_open_v2`](../db.lm2#L25018):**

```lm2
db\sql\sqlite3\open_v2(input_filename input_ppDb input_flags input_zVfs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:4036](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4036) · [sqlite3.c:4358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4358) · [sqlite3.c:4360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4360) · [sqlite3.c:4359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4359) · [sqlite3.c:4361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4361)


<a id="method-capi_ce974760397ae970"></a>
## `sqlite3_os_end`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_os_end ( void )
```

* Завершение работы интерфейса операционной системы. * * Некоторым операционным системам может потребоваться выполнить некоторую очистку в этой процедуре, * чтобы освободить динамически выделенные object. Но не в юниксе. * Эта процедура неактивна для unix.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_os_end`](../db.lm2#L28649):**

```lm2
db\sql\sqlite3\os_end()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sqlite3.c:49228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L49228) · [sqlite3.h:1692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L1692)


<a id="method-capi_d87f4e49e3926c30"></a>
## `sqlite3_os_init`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_os_init ( void )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_os_init`](../db.lm2#L28654):**

```lm2
db\sql\sqlite3\os_init()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sqlite3.h:1691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L1691)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cc94764d6cfe1520"></a>
## `sqlite3_overload_function`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |
| `zFuncName` | `const_char_ptr` | — |
| `nArg` | `int` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_overload_function ( sqlite3 * , const char * zFuncName , int nArg )
```

* CAPI3REF: перегрузка function для виртуальной таблицы * METHOD: sqlite3 * * ^(Виртуальные таблицы могут предоставлять альтернативные реализации function * с использованием method [xFindFunction] [модуля виртуальной таблицы]. * Но для перегрузки должны существовать глобальные версии этих function *.)^ * * ^(Этот API гарантирует, что существует глобальная версия function с определенным * именем и количеством parameter. Если такая function не существует * до вызова этого API, создается новая function.)^ ^Реализация * новой function всегда вызывает исключение. Так что * новая function сама по себе ни на что не годится. Его единственная * цель — быть function-заполнителем, которую можно * перегрузить [виртуальной таблицей].

* Объявите, что function была перегружена виртуальной таблицей.
*
* Если function уже существует как обычная глобальная function, то
* эта процедура неактивна.  Если function не существует, то создайте
* новый, который всегда выдает ошибку во время выполнения.
*
* Когда виртуальные таблицы намереваются предоставить перегруженную function, они
* следует вызвать эту процедуру, чтобы убедиться, что глобальная function существует.
* Для работы разрешения имен должна существовать глобальная function.
* правильно.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_overload_function`](../db.lm2#L25897):**

```lm2
db\sql\sqlite3\overload_function(input_arg1 input_zFuncName input_nArg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:190597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190597) · [sqlite3.h:8104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8104) · [sqlite3.h:8121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8121) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_c53574f474aa4a74"></a>
## `sqlite3_prepare`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | Handle database. |
| `zSql` | `const_char_ptr` | SQL statement в UTF-8. |
| `nByte` | `int` | Длина zSql в bytes. |
| `ppStmt` | `@@sqlite3_stmt` | [out] Pointer на prepared statement |
| `pzTail` | `const_char_ptr_ptr` | [out] Конец разобранной string |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_prepare ( sqlite3 * db , const char * zSql , int nByte , sqlite3_stmt * * ppStmt , const char * * pzTail )
```

* CAPI3REF: Компиляция operator SQL * KEYWORDS: {compiler operator SQL} * METHOD: sqlite3 * CONSTRUCTOR: sqlite3_stmt * * Чтобы выполнить operator SQL, его необходимо сначала скомпилировать в * программу с byte-кодом используя одну из этих процедур. Или, другими словами, эти подпрограммы * являются конструкторами object [подготовленный operator]. * * Предпочтительной процедурой является [sqlite3_prepare_v2()]. Интерфейс * [sqlite3_prepare()] является устаревшим, и его следует избегать. * [sqlite3_prepare_v3()] имеет дополнительную * [SQLITE_PREPARE_FROM_DDL|"prepFlags" option], которая иногда * необходима для особых целей или для передачи ограничений безопасности. * * Использование интерфейсов UTF-8  является предпочтительным, поскольку SQLite в настоящее время * выполняет весь анализ с использованием UTF-8. . Интерфейсы UTF-16  предоставляются * для удобства. Интерфейсы UTF-16  работают путем преобразования входного текста * в UTF-8,  с последующим вызовом соответствующего интерфейса UTF-8 . * * Первый argument, "db", представляет собой [соединение с базой данных], * полученное в результате предыдущего успешного вызова [sqlite3_open()], [sqlite3_open_v2()] or * [sqlite3_open16()]. Соединение с базой данных не должно быть закрыто. * * Второй argument, "zSql", представляет собой компилируемый operator, закодированный * либо как UTF-8 , либо как UTF-16. . В интерфейсах sqlite3_prepare(), sqlite3_prepare_v2(), *  и sqlite3_prepare_v3() * используются UTF-8,  и sqlite3_prepare16(), sqlite3_prepare16_v2(), * and. sqlite3_prepare16_v3() использует UTF-16. * * ^Если argument nByte отрицательный, то zSql считывается до * первого нулевого терминатора. ^Если nByte положителен, то это * максимальное количество byte, прочитанных из zSql. Когда nByte положителен, zSql читается * до первого нулевого терминатора или до тех пор, пока не будут прочитаны byte nByte, * в зависимости от того, что наступит раньше. ^Если nByte равен нулю, то подготовленный operator * не генерируется. * Если вызывающая сторона знает, что предоставленная string завершается нулем, то * существует небольшое преимущество в производительности при передаче parameter nByte, который * представляет собой количество byte во входной string <i>, включая </i> * нулевой терминатор. * Обратите внимание, что nByte измеряет длину ввода в byte, а не * в символах, даже для интерфейсов UTF-16 . * Для интерфейсов sqlite3_prepare16() и sqlite3_prepare16_v2() * значение nByte должно быть четным, иначе это может привести к неопределенному поведению. * * ^Если pzTail не NULL, то *pzTail указывает на первый byte * после конца первого operator SQL в zSql. Эти подпрограммы * компилируют только первый operator в zSql, поэтому *pzTail остается, указывающим на * то, что осталось некомпилированным. * * ^*ppStmt слева указывает на скомпилированный [подготовленный operator], который * может быть выполнен с помощью [sqlite3_step()]. ^При возникновении ошибки для *ppStmt устанавливается * значение NULL. ^Если входной текст не содержит SQL (если входные данные представляют собой пустую string * или комментарий), то для *ppStmt устанавливается значение NULL. * Вызывающая процедура отвечает за удаление скомпилированного * operator SQL с помощью [sqlite3_finalize()] после его завершения. * ppStmt не может быть NULL. * * ^В случае успеха семейство подпрограмм sqlite3_prepare() возвращает [SQLITE_OK]; * в противном случае возвращается [error code]. * * Интерфейсы sqlite3_prepare_v2(), sqlite3_prepare_v3(), sqlite3_prepare16_v2(), *  и sqlite3_prepare16_v3() рекомендуются для всех новых программ. * Старые интерфейсы (sqlite3_prepare() и sqlite3_prepare16()) * сохранены для обратной совместимости, но их использование не рекомендуется. * ^В интерфейсах "vX" возвращаемый подготовленный operator * (object [sqlite3_stmt]) содержит копию * исходного текста SQL. Это приводит к тому, что интерфейс [sqlite3_step()] * ведет себя по-разному тремя способами: * * <ol> * <li> * ^Если схема базы данных изменится, вместо возврата [SQLITE_SCHEMA], как это * всегда делалось, [sqlite3_step()] автоматически перекомпилирует operator SQL * и попытается запустить его снова. Произойдет столько же попыток, сколько [SQLITE_MAX_SCHEMA_RETRY] *, прежде чем sqlite3_step() прервется и вернет ошибку. * </li> * * <li> * ^При возникновении ошибки [sqlite3_step()] возвращает один из подробных * [error code] или [расширенных error code]. ^Устаревшее поведение заключалось в том, что * [sqlite3_step()] возвращал только общий результирующий код [SQLITE_ERROR] * и приложению приходилось выполнять второй вызов [sqlite3_reset()] *, чтобы найти основную причину проблемы. При использовании интерфейсов подготовки * "v2" основная причина ошибки возвращается немедленно. * </li> * * <li> * ^Если конкретное значение привязано к [parameter | parameter хоста] в * предложении WHERE может повлиять на выбор плана запроса для operator, * тогда operator будет автоматически перекомпилирован, как если бы произошло * изменение схемы, при первом вызове [sqlite3_step()] после любого изменения * в [sqlite3_bind_text | binding] этого [parameter]. * ^Конкретное значение предложения WHERE [parameter] может влиять * на выбор плана запроса, если parameter является левой частью operator [LIKE] * или [GLOB] или если parameter сравнивается с индексированным столбцом * и включена опция времени компиляции [SQLITE_ENABLE_STAT4]. * </li> * </ol> * * ^sqlite3_prepare_v3() отличается от sqlite3_prepare_v2() только наличием * дополнительного parameter prepFlags, который представляет собой битовый array, состоящий из нуля или * большего количества [SQLITE_PREPARE_PERSISTENT|SQLITE_PREPARE_*] flags. ^Интерфейс * sqlite3_prepare_v2() работает точно так же, как * sqlite3_prepare_v3() с нулевым parameter prepFlags.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_prepare`](../db.lm2#L26092):**

```lm2
db\sql\sqlite3\prepare(input_db input_zSql input_nByte input_ppStmt input_pzTail)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:4537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4537) · [sqlite3.h:4644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4644) · [sqlite3.c:149377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L149377) · [sqlite3.c:149379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L149379) · [sqlite3.c:149380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L149380) · [sqlite3.c:149381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L149381) · [sqlite3.c:149378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L149378)


<a id="method-capi_82c2148ebd0bdb9f"></a>
## `sqlite3_prepare16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | Handle database |
| `zSql` | `const_void_ptr` | SQL statement в UTF-16 |
| `nByte` | `int` | Максимальная длина zSql в bytes. |
| `ppStmt` | `@@sqlite3_stmt` | [out] Handle statement |
| `pzTail` | `const_void_ptr_ptr` | [out] Pointer на неиспользованную часть zSql |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_prepare16 ( sqlite3 * db , const void * zSql , int nByte , sqlite3_stmt * * ppStmt , const void * * pzTail )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_prepare16`](../db.lm2#L26456):**

```lm2
db\sql\sqlite3\prepare16(input_db input_zSql input_nByte input_ppStmt input_pzTail)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:4666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4666) · [sqlite3.c:4988](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4988) · [sqlite3.c:4990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4990) · [sqlite3.c:4991](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4991) · [sqlite3.c:4992](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4992) · [sqlite3.c:4989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4989)


<a id="method-capi_a0f38d1799dc3709"></a>
## `sqlite3_prepare16_v2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | Handle database |
| `zSql` | `const_void_ptr` | SQL statement в UTF-16 |
| `nByte` | `int` | Максимальная длина zSql в bytes. |
| `ppStmt` | `@@sqlite3_stmt` | [out] Handle statement |
| `pzTail` | `const_void_ptr_ptr` | [out] Pointer на неиспользованную часть zSql |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_prepare16_v2 ( sqlite3 * db , const void * zSql , int nByte , sqlite3_stmt * * ppStmt , const void * * pzTail )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_prepare16_v2`](../db.lm2#L26465):**

```lm2
db\sql\sqlite3\prepare16_v2(input_db input_zSql input_nByte input_ppStmt input_pzTail)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:4673](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4673) · [sqlite3.c:4995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4995) · [sqlite3.c:4997](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4997) · [sqlite3.c:4998](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4998) · [sqlite3.c:4999](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4999) · [sqlite3.c:4996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4996)


<a id="method-capi_504403d036672ca8"></a>
## `sqlite3_prepare16_v3`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | Handle database |
| `zSql` | `const_void_ptr` | SQL statement в UTF-16 |
| `nByte` | `int` | Максимальная длина zSql в bytes. |
| `prepFlags` | `uint` | Zero или больше flags SQLITE_PREPARE_ |
| `ppStmt` | `@@sqlite3_stmt` | [out] Handle statement |
| `pzTail` | `const_void_ptr_ptr` | [out] Pointer на неиспользованную часть zSql |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_prepare16_v3 ( sqlite3 * db , const void * zSql , int nByte , unsigned int prepFlags , sqlite3_stmt * * ppStmt , const void * * pzTail )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_prepare16_v3`](../db.lm2#L26485):**

```lm2
db\sql\sqlite3\prepare16_v3(input_db input_zSql input_nByte input_prepFlags input_ppStmt input_pzTail)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:4680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4680) · [sqlite3.c:5002](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L5002) · [sqlite3.c:5004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L5004) · [sqlite3.c:5006](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L5006) · [sqlite3.c:5005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L5005) · [sqlite3.c:5007](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L5007) · [sqlite3.c:5003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L5003)


<a id="method-capi_21c8419b9f214b37"></a>
## `sqlite3_prepare_v2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | Handle database |
| `zSql` | `const_char_ptr` | SQL statement в UTF-8 |
| `nByte` | `int` | Максимальная длина zSql в bytes. |
| `ppStmt` | `@@sqlite3_stmt` | [out] Handle statement |
| `pzTail` | `const_char_ptr_ptr` | [out] Pointer на неиспользованную часть zSql |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_prepare_v2 ( sqlite3 * db , const char * zSql , int nByte , sqlite3_stmt * * ppStmt , const char * * pzTail )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_prepare_v2`](../db.lm2#L26101):**

```lm2
db\sql\sqlite3\prepare_v2(input_db input_zSql input_nByte input_ppStmt input_pzTail)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:4651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4651) · [sqlite3.c:4973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4973) · [sqlite3.c:4975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4975) · [sqlite3.c:4976](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4976) · [sqlite3.c:4977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4977) · [sqlite3.c:4974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4974)


<a id="method-capi_807b9b2c6ae18481"></a>
## `sqlite3_prepare_v3`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | Handle database |
| `zSql` | `const_char_ptr` | SQL statement в UTF-8 |
| `nByte` | `int` | Максимальная длина zSql в bytes. |
| `prepFlags` | `uint` | Zero или больше flags SQLITE_PREPARE_ |
| `ppStmt` | `@@sqlite3_stmt` | [out] Handle statement |
| `pzTail` | `const_char_ptr_ptr` | [out] Pointer на неиспользованную часть zSql |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_prepare_v3 ( sqlite3 * db , const char * zSql , int nByte , unsigned int prepFlags , sqlite3_stmt * * ppStmt , const char * * pzTail )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_prepare_v3`](../db.lm2#L26121):**

```lm2
db\sql\sqlite3\prepare_v3(input_db input_zSql input_nByte input_prepFlags input_ppStmt input_pzTail)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:4658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4658) · [sqlite3.c:4980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4980) · [sqlite3.c:4982](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4982) · [sqlite3.c:4984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4984) · [sqlite3.c:4983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4983) · [sqlite3.c:4985](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4985) · [sqlite3.c:4981](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4981)


<a id="method-capi_ddfbf9f3d5b9cbc2"></a>
## `sqlite3_preupdate_blobwrite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_preupdate_blobwrite ( sqlite3 * )
```

* Эта function предназначена для вызова только из callback * перед обновлением.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_preupdate_blobwrite`](../db.lm2#L28868):**

```lm2
db\sql\sqlite3\preupdate_blobwrite(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:95702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95702) · [sqlite3.h:11004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11004) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_506c032abb7f761c"></a>
## `sqlite3_preupdate_count`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_preupdate_count ( sqlite3 * )
```

* Эта function вызывается из callback перед обновлением, чтобы получить * количество столбцов в обновляемой, удаляемой или вставляемой строке.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_preupdate_count`](../db.lm2#L28876):**

```lm2
db\sql\sqlite3\preupdate_count(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:95663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95663) · [sqlite3.h:11001](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11001) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_f6fce9a960dab316"></a>
## `sqlite3_preupdate_depth`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_preupdate_depth ( sqlite3 * )
```

* Эта function предназначена для вызова только из callback * перед обновлением. Он возвращает ноль, если изменение, вызвавшее callback, было * выполнено немедленно оператором пользователя SQL. Или, если изменение было сделано * программой-триггером, оно возвращает количество программ-триггеров, * находящихся в настоящее время в stack (1 для триггера верхнего уровня, 2 для триггера, запущенного * триггером верхнего уровня и т. д.). * * Для целей предыдущего абзаца триггером считается внешний ключ CASCADE, SET NULL * or SET DEFAULT action.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_preupdate_depth`](../db.lm2#L28886):**

```lm2
db\sql\sqlite3\preupdate_depth(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:95679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95679) · [sqlite3.h:11002](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11002) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_57b3f46da3dc78fe"></a>
## `sqlite3_preupdate_hook`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |
| `xPreUpdate` | `sqlite3_preupdate_hook_xPreUpdate_callback` | — |
| `arg3` | `@` | — |

**Тип результата LMX:** `@`.

```c
SQLITE_API void * sqlite3_preupdate_hook ( sqlite3 * db , void ( * xPreUpdate ) ( void * pCtx , sqlite3 * db , int op , char const * zDb , char const * zName , sqlite3_int64 iKey1 , sqlite3_int64 iKey2 ) , void * )
```

* CAPI3REF: Привязка перед обновлением. * METHOD: sqlite3 * * ^Эти интерфейсы доступны только в том случае, если SQLite скомпилирован с использованием * [SQLITE_ENABLE_PREUPDATE_HOOK] parameter времени компиляции. * * ^Интерфейс [sqlite3_preupdate_hook()] регистрирует callback, * которая вызывается перед каждой операцией [INSERT], [UPDATE],  и [DELETE] * в таблице базы данных. * ^ Одновременно в одном * [соединении с базой данных] может быть зарегистрировано не более одного хука предварительного обновления; каждый вызов [sqlite3_preupdate_hook()] переопределяет * предыдущую настройку. * ^Хук предварительного обновления отключается вызовом [sqlite3_preupdate_hook()] * с pointer NULL в качестве второго parameter. * ^Третий parameter в [sqlite3_preupdate_hook()] передается как * первый parameter для callback. * * ^Хук предварительного обновления срабатывает только при изменении реальных таблиц базы данных; ловушка предварительного обновления * не вызывается для изменений в [виртуальных таблицах] или * системных таблицах, таких как sqlite_sequence или sqlite_stat1. * * ^Второй parameter callback предварительного обновления — это pointer на * [соединение с базой данных], которое зарегистрировало ловушку предварительного обновления. * ^Третий parameter callback перед обновлением — это одна из констант * [SQLITE_INSERT], [SQLITE_DELETE], or [SQLITE_UPDATE] для определения типа * операции обновления, которая должна произойти. * ^(Четвертый parameter callback перед обновлением — это имя * базы данных в изменяемом соединении с базой данных. Это * будет "main" для основной базы данных или "temp" для таблиц TEMP или * имя, указанное после ключевого слова AS в операторе [ATTACH] для присоединенных * баз данных.)^ * ^Пятый parameter callback перед обновлением — это имя * таблицы, которая модифицируется. * * Для операции UPDATE или DELETE с [таблицей идентификаторов строк] шестой * parameter, передаваемый callback предварительного обновления, является начальным [rowid] * строки, которая изменяется или удаляется. Для операции INSERT над таблицей строк * или любой операции над таблицей WITHOUT ROWID  значение шестого * parameter не определено. Для INSERT или UPDATE в таблице rowid * седьмой parameter — это последнее значение rowid вставляемой * или обновляемой строки. Значение седьмого parameter, передаваемого в callback, * не определено для операций с таблицами WITHOUT ROWID  или для операций * DELETE с таблицами rowid. * * ^function sqlite3_preupdate_hook(D,C,P) возвращает argument P из * предыдущего вызова того же [соединения с базой данных] D или NULL для * первого вызова D. * * Интерфейсы [sqlite3_preupdate_old()], [sqlite3_preupdate_new()], * [sqlite3_preupdate_count()],  и [sqlite3_preupdate_depth()] * предоставляют дополнительную информацию о событии предварительного обновления. Эти процедуры * могут быть вызваны только из callback перед обновлением. Вызов любой из * этих подпрограмм вне callback предварительного обновления или с pointer * [соединение с базой данных], отличным от pointer, * предоставленного callback предварительного обновления, приводит к неопределенному и, возможно, нежелательному * поведению. * * ^Интерфейс [sqlite3_preupdate_count(D)] возвращает количество столбцов * в строке, которая вставляется, обновляется или удаляется. * * ^Интерфейс [sqlite3_preupdate_old(D,N,P)] записывает в P pointer на * a [protected sqlite3_value], который содержит значение N-го столбца * строки таблицы перед ее обновлением. parameter N должен находиться в диапазоне от 0 * до числа столбцов на единицу меньше, иначе поведение будет * неопределенным. Это должно использоваться только в callback перед обновлением SQLITE_UPDATE и SQLITE_DELETE *; если он используется callback SQLITE_INSERT, то поведение * не определено. [sqlite3_value], на который P указывает *, будет уничтожен при возврате callback предварительного обновления. * * ^Интерфейс [sqlite3_preupdate_new(D,N,P)] записывает в P pointer на * a [protected sqlite3_value], который содержит значение N-го столбца * строки таблицы после ее обновления. parameter N должен находиться в диапазоне от 0 * до числа столбцов на единицу меньше, иначе поведение будет * неопределенным. Это должно использоваться только в callback предварительного обновления SQLITE_INSERT и SQLITE_UPDATE *; если он используется callback SQLITE_DELETE, то поведение * не определено. [sqlite3_value], на который P указывает *, будет уничтожен при возврате callback предварительного обновления. * * ^Интерфейс [sqlite3_preupdate_depth(D)] возвращает 0, если callback * предварительного обновления был вызван в результате прямой * операции вставки, обновления или удаления; или 1 для вставок, обновлений или удалений, вызываемых триггерами * верхнего уровня; или 2 для изменений, возникающих в результате триггеров, вызываемых триггерами * верхнего уровня; и так далее. * * Когда [sqlite3_blob_write()] API  используется для обновления столбца больших двоичных объектов, * ловушка предварительного обновления вызывается с помощью SQLITE_DELETE, поскольку * новые значения еще недоступны. В этом случае, когда * callback, выполненный с помощью op==SQLITE_DELETE, на самом деле является записью с использованием * sqlite3_blob_write() API, , [sqlite3_preupdate_blobwrite()] возвращает * index записываемого столбца. В других случаях, когда * ловушка предварительного обновления вызывается по какой-либо другой причине, включая * обычный DELETE, sqlite3_preupdate_blobwrite() , возвращается -1. * * См. также: [sqlite3_update_hook()]

**Нативный результат:** `void *`.

**Форма вызова [`sqlite3_preupdate_hook`](../db.lm2#L27528):**

```lm2
db\sql\sqlite3\preupdate_hook(input_db input_xPreUpdate input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:10890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10890) · [sqlite3.h:10987](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10987) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_82bcf2d104be1615"></a>
## `sqlite3_preupdate_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |
| `arg2` | `int` | — |
| `arg3` | `@@sqlite3_value` | Значение SQLite с динамическим типом: целое, число с плавающей точкой, текст, BLOB либо SQL NULL. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_preupdate_new ( sqlite3 * , int , sqlite3_value * * )
```

* Эта function вызывается из callback перед обновлением для получения * field строки, которая в данный момент обновляется или вставляется.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_preupdate_new`](../db.lm2#L27111):**

```lm2
db\sql\sqlite3\preupdate_new(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:95718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95718) · [sqlite3.h:11003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11003) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_5732b4aad6daf597"></a>
## `sqlite3_preupdate_old`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |
| `arg2` | `int` | — |
| `arg3` | `@@sqlite3_value` | Значение SQLite с динамическим типом: целое, число с плавающей точкой, текст, BLOB либо SQL NULL. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_preupdate_old ( sqlite3 * , int , sqlite3_value * * )
```

* Эта function вызывается из callback перед обновлением для получения * field строки, которая в данный момент обновляется или удаляется.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_preupdate_old`](../db.lm2#L27122):**

```lm2
db\sql\sqlite3\preupdate_old(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:95558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95558) · [sqlite3.h:11000](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11000) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_145a7bd014926cf6"></a>
## `sqlite3_profile`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |
| `xProfile` | `sqlite3_profile_xProfile_callback` | — |
| `arg3` | `@` | — |

**Тип результата LMX:** `@`.

```c
SQLITE_API SQLITE_DEPRECATED void * sqlite3_profile ( sqlite3 * , void ( * xProfile ) ( void * , const char * , sqlite3_uint64 ) , void * )
```

**Нативный результат:** `void *`.

**Форма вызова [`sqlite3_profile`](../db.lm2#L27543):**

```lm2
db\sql\sqlite3\profile(input_arg1 input_xProfile input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:3611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3611) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_1dcf9b2523cf7046"></a>
## `sqlite3_progress_handler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |
| `arg2` | `int` | — |
| `arg3` | `sqlite3_progress_handler_arg3_callback` | — |
| `arg4` | `@` | — |

```c
SQLITE_API void sqlite3_progress_handler ( sqlite3 * , int , int ( * ) ( void * ) , void * )
```

* CAPI3REF: callback хода выполнения запроса * METHOD: sqlite3 * * ^Интерфейс sqlite3_progress_handler(D,N,X,P) вызывает периодический вызов * callback X во время длительных вызовов * [sqlite3_step()] и [sqlite3_prepare()] и аналогично * для соединения с базой данных D. An Пример использования этого * интерфейса — обновление GUI во время большого запроса. * * ^parameter P передается в качестве единственного parameter * callback X. ^parameter N — это приблизительное количество * [инструкций виртуальной машины], которые оцениваются между последовательными * вызовами callback X. ^Если N меньше единицы, то обработчик прогресса * отключается. * * ^Одновременно для каждого * [соединения с базой данных] может быть определен только один обработчик прогресса; установка нового обработчика прогресса отменяет * старый. ^Установка parameter X на NULL отключает обработчик выполнения. * ^Обработчик прогресса также отключается, если установить для N значение меньше *, чем 1. * * ^Если callback хода выполнения возвращает ненулевое значение, операция * прерывается. Эту function можно использовать для реализации кнопки * "Cancel" в диалоговом окне хода выполнения GUI. * * callback обработчика прогресса не должен делать ничего, что могло бы изменить * соединение с базой данных, которое вызвало обработчик прогресса. * Обратите внимание, что [sqlite3_prepare_v2()] и [sqlite3_step()] изменяют * свои подключения к базе данных в соответствии со значением "modify" в этом параграфе. * * callback обработчика прогресса первоначально будет вызываться только * из механизма байт-кода. Его по-прежнему можно вызвать во время [sqlite3_prepare()] * и тому подобного, поскольку эти процедуры могут вызвать повторный анализ схемы, * который включает в себя запуск механизма байт-кода. Однако, начиная с * версии SQLite 3.41.0, , callback обработчика хода выполнения также может * вызываться непосредственно из [sqlite3_prepare()] при анализе и * генерации кода для сложных запросов.

* Эта процедура устанавливает callback прогресса для базы данных Sqlite на
* задана callback с заданным argument. callback прогресса будет
* вызываться каждый код операции nOps.

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_progress_handler`](../db.lm2#L27160):**

```lm2
db\sql\sqlite3\progress_handler(input_arg1 input_arg2 input_arg3 input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:190191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190191) · [sqlite3.h:3709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3709) · [sqlite3.h:3748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3748) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_94e8ae985ba712ca"></a>
## `sqlite3_randomness`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `N` | `int` | — |
| `P` | `@` | — |

```c
SQLITE_API void sqlite3_randomness ( int N , void * P )
```

* CAPI3REF: Генератор псевдослучайных чисел * * SQLite содержит высококачественный генератор псевдослучайных чисел (PRNG), используемый для * выбора случайных чисел [ROWID | ROWID] при вставке новых record в таблицу, которая * уже использует максимально возможный размер [ROWID]. PRNG также используется для * встроенных function Random() и Randomblob() SQL. Этот интерфейс позволяет * приложениям получать доступ к тому же PRNG для других целей. * * ^Вызов этой процедуры сохраняет N byte случайных данных в buffer P. * ^parameter P может быть pointer NULL. * * ^Если эта подпрограмма ранее не вызывалась или если предыдущий * вызов имел N меньше единицы или pointer NULL для P, то PRNG * заполняется с использованием случайности, полученной из method xRandomness * object по умолчанию [sqlite3_vfs]. * ^Если предыдущий вызов этой подпрограммы имел N, равный 1 или более, и * не-NULL P, тогда псевдослучайность генерируется * внутренне и без обращения к [sqlite3_vfs] xRandomness * method.

* Возвращает N случайных byte.

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_randomness`](../db.lm2#L25093):**

```lm2
db\sql\sqlite3\randomness(input_N input_P)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:35858](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L35858) · [sqlite3.h:3367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3367) · [sqlite3.h:3388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3388)


<a id="method-capi_5f9bd8c04dbb2111"></a>
## `sqlite3_realloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@` | — |
| `arg2` | `int` | — |

**Тип результата LMX:** `@`.

```c
SQLITE_API void * sqlite3_realloc ( void * , int )
```

* Открытый интерфейс sqlite3Realloc. Перед вызовом sqliteRealloc убедитесь, что подсистема memory * инициализирована.

**Нативный результат:** `void *`.

**Форма вызова [`sqlite3_realloc`](../db.lm2#L25202):**

```lm2
db\sql\sqlite3\realloc(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:32384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L32384) · [sqlite3.h:3336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3336)


<a id="method-capi_26a3861a95beba40"></a>
## `sqlite3_realloc64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@` | — |
| `arg2` | `sqlite3_uint64` | — |

**Тип результата LMX:** `@`.

```c
SQLITE_API void * sqlite3_realloc64 ( void * , sqlite3_uint64 )
```

**Нативный результат:** `void *`.

**Форма вызова [`sqlite3_realloc64`](../db.lm2#L25214):**

```lm2
db\sql\sqlite3\realloc64(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:3337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3337)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6078821d134b391c"></a>
## `sqlite3_release_memory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_release_memory ( int )
```

* CAPI3REF: Попытка освободить динамическую memory * * ^Интерфейс sqlite3_release_memory() пытается освободить N byte * динамической memory путем освобождения несущественных областей memory, * хранящихся в библиотеке базы данных. memory, используемая для кэширования * страниц базы данных с целью повышения производительности, является примером второстепенной memory. * ^sqlite3_release_memory() возвращает количество фактически освобожденных byte, * которое может быть больше или меньше запрошенного количества. * ^Процедура sqlite3_release_memory() неактивна и возвращает ноль, * если SQLite не скомпилирован с [SQLITE_ENABLE_MEMORY_MANAGEMENT]. * * См. также: [sqlite3_db_release_memory()]

* Попытайтесь освободить до n byte ненужной memory в данный момент.
* принадлежит SQLite. Примером несущественной memory является memory, используемая для
* кэшировать страницы базы данных, которые в данный момент не используются.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_release_memory`](../db.lm2#L24865):**

```lm2
db\sql\sqlite3\release_memory(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:31844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L31844) · [sqlite3.h:7389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7389) · [sqlite3.h:7403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7403)


<a id="method-capi_6a126a5f3df0195c"></a>
## `sqlite3_reset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStmt` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_reset ( sqlite3_stmt * pStmt )
```

* CAPI3REF: Сброс object подготовленного оператора * METHOD: sqlite3_stmt * * function sqlite3_reset() вызывается для сброса object [подготовленный оператор] * обратно в исходное состояние, готовое к повторному выполнению. * ^Любые переменные оператора SQL, значения которых были привязаны к ним с помощью * [sqlite3_bind_blob | sqlite3_bind_*() API] ), сохраняют свои значения. * Используйте [sqlite3_clear_bindings()] для сброса привязок. * * ^Интерфейс [sqlite3_reset(S)] сбрасывает [подготовленный оператор] S * обратно в начало его программы. * * ^Код возврата из [sqlite3_reset(S)] указывает, * успешно ли завершилась предыдущая оценка подготовленного оператора S. * ^Если [sqlite3_step(S)] никогда раньше не вызывался на S или если * [sqlite3_step(S)] не вызывался с момента предыдущего вызова * к [sqlite3_reset(S)], то [sqlite3_reset(S)] вернет * [SQLITE_OK]. * * ^Если последний вызов [sqlite3_step(S)] для * [подготовленного оператора] S указал на ошибку, то * [sqlite3_reset(S)] возвращает соответствующий [error code]. * ^Интерфейс [sqlite3_reset(S)] также может возвращать [error code] * если ранее ошибок не было, но процесс сброса * подготовленный оператор вызвал новую ошибку. ^Например, если * оператор [INSERT] с предложением [RETURNING] выполняется только один раз, * этот один вызов [sqlite3_step(S)] может вернуть SQLITE_ROW, но * общий оператор все равно может завершиться неудачно, и вызов [sqlite3_reset(S)] * может вернуть результат. SQLITE_BUSY, если ограничения блокировки * не позволяют зафиксировать изменение базы данных. Поэтому важно, чтобы * приложения проверяли код возврата из [sqlite3_reset(S)], даже если * никакой предыдущий вызов [sqlite3_step(S)] не указывал на проблему. * * ^Интерфейс [sqlite3_reset(S)] не меняет значения * любых [sqlite3_bind_blob|привязок] в [подготовленном операторе] S.

* Прекратить текущее выполнение оператора SQL и сбросить его.
* вернуться в исходное состояние, чтобы его можно было использовать повторно. Код успеха от
* возвращается предыдущее выполнение.
*
* Эта процедура устанавливает error code и string, возвращаемую
* sqlite3_errcode(), sqlite3_errmsg()  и sqlite3_errmsg16().

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_reset`](../db.lm2#L29467):**

```lm2
db\sql\sqlite3\reset(input_pStmt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:93370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93370) · [sqlite3.h:5668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5668) · [sqlite3.h:5705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5705) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_ecd28999897e73ab"></a>
## `sqlite3_reset_auto_extension`

### Аргументы

Без аргументов.

```c
SQLITE_API void sqlite3_reset_auto_extension ( void )
```

* CAPI3REF: Сброс автоматической загрузки расширений * * ^Этот интерфейс отключает все автоматические расширения, ранее * зарегистрированные с помощью [sqlite3_auto_extension()].

* Сбросьте механизм автоматической загрузки расширений.

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_reset_auto_extension`](../db.lm2#L28693):**

```lm2
db\sql\sqlite3\reset_auto_extension()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sqlite3.c:144587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L144587) · [sqlite3.h:7707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7707) · [sqlite3.h:7713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7713)


<a id="method-capi_97b75aca47855b00"></a>
## `sqlite3_result_blob`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_context` | Контекст выполнения SQL-функции приложения, используемый для её результата, состояния агрегирования и связанных пользовательских данных. |
| `arg2` | `const_void_ptr` | — |
| `arg3` | `int` | — |
| `arg4` | `sqlite3_result_blob_arg4_callback` | — |

```c
SQLITE_API void sqlite3_result_blob ( sqlite3_context * , const void * , int , void ( * ) ( void * ) )
```

* CAPI3REF: Установка результата function SQL * METHOD: sqlite3_context * * Эти подпрограммы используются callback xFunc или xFinal, которые * реализуют function и агрегаты SQL. См. * [sqlite3_create_function()] и [sqlite3_create_function16()] * для получения дополнительной информации. * * Эти function очень похожи на семейство function [binding parameter], * используемых для binding значений к parameter хоста в подготовленных операторах. * Дополнительную информацию см. в документации [parameter SQL]. * * ^Интерфейс sqlite3_result_blob() устанавливает результат * определяемой приложением function как BLOB, на содержимое которого указывает * второй parameter и длина которого составляет N byte, где N — * третий parameter. * * ^Интерфейсы sqlite3_result_zeroblob(C,N) и sqlite3_result_zeroblob64(C,N) * устанавливают результат определяемой приложением function как * BLOB, содержащий все нулевые byte и N byte. Интерфейс * zeroblob64(C,N) возвращает [код результата], который обычно * [SQLITE_OK], но может быть и другим значением, если запрошенная операция * не может быть завершена, например, если недостаточно memory * или если значение N выходит за пределы допустимого диапазона. * * ^Интерфейс sqlite3_result_double() устанавливает результат * function, определяемой приложением, в виде значения с плавающей запятой, заданного * ее вторым argument. * * ^function sqlite3_result_error() и sqlite3_result_error16() * приводят к тому, что реализованная function SQL генерирует исключение. * ^SQLite использует string, на которую указывает * 2-й parameter sqlite3_result_error() или sqlite3_result_error16() *, в качестве текста сообщения об ошибке. ^SQLite * интерпретирует string сообщения об ошибке из sqlite3_result_error() как UTF-8. ^SQLite * интерпретирует string из sqlite3_result_error16() как UTF-16 , используя * те же [правила определения byte order], что и [sqlite3_bind_text16()]. * ^Если третий parameter sqlite3_result_error() * или sqlite3_result_error16() отрицательный, то SQLite принимает в качестве сообщения об ошибке * весь текст до первого нулевого символа. * ^Если третий parameter sqlite3_result_error() или * sqlite3_result_error16() неотрицательен, то SQLite принимает это количество * byte (не символов) из второго parameter в качестве сообщения об ошибке. * ^Процедуры sqlite3_result_error() и sqlite3_result_error16() * создают частную копию текста сообщения об ошибке перед * возвратом. Следовательно, вызывающая function может * освободить или изменить текст после возврата без вреда для себя. * ^function sqlite3_result_error_code() изменяет error code, * возвращаемый SQLite в результате ошибки в function. ^По умолчанию * error code — SQLITE_ERROR. ^Последующий вызов sqlite3_result_error() * или sqlite3_result_error16() сбрасывает error code на SQLITE_ERROR. * * ^Интерфейс sqlite3_result_error_toobig() заставляет SQLite выдавать * ошибку, указывающую, что string или BLOB слишком длинная для представления. * * ^Интерфейс sqlite3_result_error_nomem() заставляет SQLite выдавать ошибку *, указывающую, что memory allocation не удалось. * * ^Интерфейс sqlite3_result_int() устанавливает return value * определяемой приложением function в виде 32-битного integer со знаком *, заданного во втором argument. * ^Интерфейс sqlite3_result_int64() устанавливает return value * определяемой приложением function в виде 64-битного integer со знаком *, заданного во втором argument. * * ^Интерфейс sqlite3_result_null() устанавливает return value * определяемой приложением function как NULL. * * ^Интерфейсы sqlite3_result_text(), sqlite3_result_text16(), * sqlite3_result_text16le(),  и sqlite3_result_text16be() * устанавливают return value определяемой приложением function как * текстовую string, которая представлена ​​как UTF-8, UTF-16 собственный byte order, * UTF-16 little endian или UTF-16 big endian соответственно. * ^Интерфейс sqlite3_result_text64(C,Z,N,D,E) устанавливает return value * определяемой приложением function как текстовую string в кодировке * указанный parameter E, который должен быть одним * из [SQLITE_UTF8], [SQLITE_UTF8_ZT], [SQLITE_UTF16], [SQLITE_UTF16BE], * или [SQLITE_UTF16LE]. ^Специальное значение [SQLITE_UTF8_ZT] означает, что * текст результата имеет UTF-8  и заканчивается нулем. Другими словами, * SQLITE_UTF8_ZT означает, что array Z содержит не менее N+1 byte и что * Z[N] равен нулю. * ^SQLite берет текстовый результат из приложения из * второго parameter интерфейсов sqlite3_result_text*. * ^Если третий parameter любого из интерфейсов sqlite3_result_text*, * отличного от sqlite3_result_text64(), отрицательный, то SQLite вычисляет * длину string самостоятельно, ища во втором parameter первый * нулевой символ. * ^Если 3-й parameter интерфейсов sqlite3_result_text* * неотрицательен, то столько же byte (не символов) текста, * на который указывает 2-й parameter, принимается как результат function, определяемой * приложением. Если третий parameter неотрицательный, то он * должен быть offset в byte string, где символ конца NUL * появился бы, если бы string завершалась NUL. Если какие-либо символы NUL встречаются * в string со offset в byte, меньшим, чем значение третьего parameter *, то результирующая string будет содержать встроенные NUL, а * результат выражений, работающих со string со встроенными NUL, не определен. * ^Если 4-й parameter интерфейсов sqlite3_result_text* или sqlite3_result_blob является pointer, отличным от NULL, то SQLite вызывает эту * function как деструктор текста или результата BLOB, * когда он завершил использование этого результата. * ^Если 4-й parameter интерфейсов sqlite3_result_text* или * sqlite3_result_blob является специальной константой SQLITE_STATIC, то SQLite * предполагает, что текст или результат BLOB находится в константном пространстве, и не * копирует содержимое parameter и не вызывает деструктор содержимого * после завершения использования этого результата. * ^Если 4-й parameter интерфейсов sqlite3_result_text* или sqlite3_result_blob является специальной константой SQLITE_TRANSIENT *, то SQLite делает копию результата в пространстве, полученного * из [sqlite3_malloc()] перед возвратом. * * ^Для подпрограмм sqlite3_result_text16(), sqlite3_result_text16le(), и * sqlite3_result_text16be() и для sqlite3_result_text64() *, когда кодировка не UTF8, если входные данные UTF16 начинаются с * метки byte order (BOM, U+FEFF), тогда BOM удаляется из string *, а остальная часть string интерпретируется в соответствии с byte order *, указанным в BOM. ^byte order, указанный * BOM в начале текста, переопределяет byte order, * указанный процедурой интерфейса. ^Так, например, если * sqlite3_result_text16le() вызывается с текстом, * начинающимся с byte 0xfe, 0xff (метка byte order с обратным byte order), то * первые два byte ввода пропускаются, а оставшийся ввод * интерпретируется как текст UTF16BE. * * ^Для UTF16 входного текста в подпрограммы sqlite3_result_text16(), * sqlite3_result_text16be(), sqlite3_result_text16le(), и * sqlite3_result_text64(), если текст содержит недопустимые символы * UTF16, недопустимые символы могут быть преобразованы * в символ замены Юникода, U+FFFD. * * ^Интерфейс sqlite3_result_value() устанавливает результат * определяемой приложением function как копию * [незащищенного sqlite3_value] object, указанного вторым parameter. ^Интерфейс * sqlite3_result_value() создает копию [sqlite3_value] *, чтобы [sqlite3_value], указанный в parameter, мог измениться или * быть освобожден после возврата sqlite3_result_value() без ущерба. * ^object [защищенный sqlite3_value] всегда можно использовать там, где требуется * [незащищенный object sqlite3_value], поэтому с этим интерфейсом можно использовать любой * type object [sqlite3_value]. * * ^Интерфейс sqlite3_result_pointer(C,P,T,D) присваивает результату значение * SQL NULL , точно так же, как [sqlite3_result_null(C)], за исключением того, что он * также связывает pointer основного языка P или type T с этим * значением NULL так, что pointer можно получить в пределах * [определяемого приложением SQL] с помощью [sqlite3_value_pointer()]. * ^Если parameter D не NULL, то это pointer на деструктор * parameter P. ^SQLite вызывает D с P в качестве единственного argument *, когда SQLite завершает работу с P. parameter T должен быть статической * string и предпочтительно строковым литералом. Процедура sqlite3_result_pointer() * является частью [интерфейса передачи pointer], добавленного для SQLite 3.20.0. * * . Если эти процедуры вызываются из thread, * отличного от того, который содержит определяемую приложением function, которая получила * pointer [sqlite3_context], результаты не определены.

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_result_blob`](../db.lm2#L26567):**

```lm2
db\sql\sqlite3\result_blob(input_arg1 input_arg2 input_arg3 input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:6481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6481) · [sqlite3.h:6636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6636) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_c4dc7955837f23dd"></a>
## `sqlite3_result_blob64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_context` | Контекст выполнения SQL-функции приложения, используемый для её результата, состояния агрегирования и связанных пользовательских данных. |
| `arg2` | `const_void_ptr` | — |
| `arg3` | `sqlite3_uint64` | — |
| `arg4` | `sqlite3_result_blob64_arg4_callback` | — |

```c
SQLITE_API void sqlite3_result_blob64 ( sqlite3_context * , const void * , sqlite3_uint64 , void ( * ) ( void * ) )
```

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_result_blob64`](../db.lm2#L26631):**

```lm2
db\sql\sqlite3\result_blob64(input_arg1 input_arg2 input_arg3 input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:6637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6637) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_e80c9462b33f7e85"></a>
## `sqlite3_result_double`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_context` | Контекст выполнения SQL-функции приложения, используемый для её результата, состояния агрегирования и связанных пользовательских данных. |
| `arg2` | `double` | — |

```c
SQLITE_API void sqlite3_result_double ( sqlite3_context * , double )
```

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_result_double`](../db.lm2#L26643):**

```lm2
db\sql\sqlite3\result_double(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:6639](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6639) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_eb92d97ee242a7e3"></a>
## `sqlite3_result_error`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_context` | Контекст выполнения SQL-функции приложения, используемый для её результата, состояния агрегирования и связанных пользовательских данных. |
| `arg2` | `const_char_ptr` | — |
| `arg3` | `int` | — |

```c
SQLITE_API void sqlite3_result_error ( sqlite3_context * , const char * , int )
```

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_result_error`](../db.lm2#L26499):**

```lm2
db\sql\sqlite3\result_error(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:6640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6640) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_815b51400445b5c3"></a>
## `sqlite3_result_error16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_context` | Контекст выполнения SQL-функции приложения, используемый для её результата, состояния агрегирования и связанных пользовательских данных. |
| `arg2` | `const_void_ptr` | — |
| `arg3` | `int` | — |

```c
SQLITE_API void sqlite3_result_error16 ( sqlite3_context * , const void * , int )
```

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_result_error16`](../db.lm2#L26547):**

```lm2
db\sql\sqlite3\result_error16(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:6641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6641) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_91c316ac1b1f8588"></a>
## `sqlite3_result_error_code`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_context` | Контекст выполнения SQL-функции приложения, используемый для её результата, состояния агрегирования и связанных пользовательских данных. |
| `arg2` | `int` | — |

```c
SQLITE_API void sqlite3_result_error_code ( sqlite3_context * , int )
```

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_result_error_code`](../db.lm2#L26671):**

```lm2
db\sql\sqlite3\result_error_code(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:6644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6644) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_e95fc2f7a48d9282"></a>
## `sqlite3_result_error_nomem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_context` | Контекст выполнения SQL-функции приложения, используемый для её результата, состояния агрегирования и связанных пользовательских данных. |

```c
SQLITE_API void sqlite3_result_error_nomem ( sqlite3_context * )
```

Заставит function SQL вызвать ошибку SQLITE_NOMEM.

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_result_error_nomem`](../db.lm2#L29148):**

```lm2
db\sql\sqlite3\result_error_nomem(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:93962](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93962) · [sqlite3.h:6643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6643) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_2b8baec4749031d4"></a>
## `sqlite3_result_error_toobig`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_context` | Контекст выполнения SQL-функции приложения, используемый для её результата, состояния агрегирования и связанных пользовательских данных. |

```c
SQLITE_API void sqlite3_result_error_toobig ( sqlite3_context * )
```

Заставит function SQL вызвать ошибку SQLITE_TOOBIG.

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_result_error_toobig`](../db.lm2#L29155):**

```lm2
db\sql\sqlite3\result_error_toobig(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:93951](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93951) · [sqlite3.h:6642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6642) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_d9f2317a210f83df"></a>
## `sqlite3_result_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_context` | Контекст выполнения SQL-функции приложения, используемый для её результата, состояния агрегирования и связанных пользовательских данных. |
| `arg2` | `int` | — |

```c
SQLITE_API void sqlite3_result_int ( sqlite3_context * , int )
```

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_result_int`](../db.lm2#L26678):**

```lm2
db\sql\sqlite3\result_int(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:6645](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6645) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_eefb2f9a65d30cdd"></a>
## `sqlite3_result_int64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_context` | Контекст выполнения SQL-функции приложения, используемый для её результата, состояния агрегирования и связанных пользовательских данных. |
| `arg2` | `sqlite3_int64` | — |

```c
SQLITE_API void sqlite3_result_int64 ( sqlite3_context * , sqlite3_int64 )
```

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_result_int64`](../db.lm2#L26783):**

```lm2
db\sql\sqlite3\result_int64(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:6646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6646) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_fb631344c350c435"></a>
## `sqlite3_result_null`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_context` | Контекст выполнения SQL-функции приложения, используемый для её результата, состояния агрегирования и связанных пользовательских данных. |

```c
SQLITE_API void sqlite3_result_null ( sqlite3_context * )
```

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_result_null`](../db.lm2#L29161):**

```lm2
db\sql\sqlite3\result_null(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:6647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6647) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_e1dbb4c8e0ebc9d5"></a>
## `sqlite3_result_pointer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_context` | Контекст выполнения SQL-функции приложения, используемый для её результата, состояния агрегирования и связанных пользовательских данных. |
| `arg2` | `@` | — |
| `arg3` | `const_char_ptr` | — |
| `arg4` | `sqlite3_result_pointer_arg4_callback` | — |

```c
SQLITE_API void sqlite3_result_pointer ( sqlite3_context * , void * , const char * , void ( * ) ( void * ) )
```

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_result_pointer`](../db.lm2#L26741):**

```lm2
db\sql\sqlite3\result_pointer(input_arg1 input_arg2 input_arg3 input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:6655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6655) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_60e6226144e2e614"></a>
## `sqlite3_result_str`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_context` | Контекст выполнения SQL-функции приложения, используемый для её результата, состояния агрегирования и связанных пользовательских данных. |
| `arg2` | `@sqlite3_str` | — |
| `arg3` | `int` | — |

```c
SQLITE_API void sqlite3_result_str ( sqlite3_context * , sqlite3_str * , int )
```

* CAPI3REF: Возврат динамической string из function SQL * * Интерфейс [sqlite3_result_str(C,S,F)] приводит к тому, что * [sqlite3_str|динамическая string] S становится return value для * определяемой приложением function или виртуальной таблицы, которая использует * [sqlite3_context] C. flag F может быть одним из [SQLITE_COPY] * или [SQLITE_XFER] или [SQLITE_FINISH]. * * Если динамическая string недействительна или неполна из-за нехватки memory * или ошибки слишком большого размера string, то эта процедура передает эту ошибку * в function SQL. * * Если argument F равен SQLITE_COPY, то создается копия содержимого динамической string *, а object динамической string не изменяется. * Если argument F равен SQLITE_XFER, то право собственности на содержимое * в динамике передается function SQL (через копию pointer *, а не копию string), и динамическая string * сбрасывается в пустую string. Значение SQLITE_FINISH для F работает аналогично SQLITE_RESET *, за исключением того, что оно также вызывает деструктор [sqlite3_str_free(S)] * для object динамической string.

Сделайте return value function SQL или виртуальной таблицы pCtx.
* быть содержимым object sqlite3_str pStr.  flag eOwn
* определяет право собственности на object sqlite3_str и его содержимое.
*
* eOwn Передача права собственности
* ------------- ------------------------------------------------
*
* SQLITE_COPY function SQL возвращает копию sqlite3_str.
* содержимое и оставляет сам object sqlite3_str
*без изменений.
*
* SQLITE_XFER Содержимое sqlite3_str переносится в
* function SQL и function SQL принимают
* ответственность за освобождение этого контента, когда он
* больше не нужен.  object sqlite3_str сброшен.
* в пустую string.
*
* SQLITE_FINISH То же, что SQLITE_XFER, за исключением того, что pStr также
* освобожден с помощью sqlite3_str_free().

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_result_str`](../db.lm2#L26758):**

```lm2
db\sql\sqlite3\result_str(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:93973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93973) · [sqlite3.h:8896](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8896) · [sqlite3.h:8918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8918) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_3c72d569345577f0"></a>
## `sqlite3_result_subtype`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_context` | Контекст выполнения SQL-функции приложения, используемый для её результата, состояния агрегирования и связанных пользовательских данных. |
| `arg2` | `uint` | — |

```c
SQLITE_API void sqlite3_result_subtype ( sqlite3_context * , unsigned int )
```

* CAPI3REF: установка подтипа function SQL * METHOD: sqlite3_context * * function sqlite3_result_subtype(C,T) приводит к тому, что подтип * результата из [определяемой приложением function SQL] с * [sqlite3_context] C принимает значение T. Только нижнее значение bit 8* подтипа T сохранены в текущих версиях SQLite; * bit более высокого порядка отбрасываются. * Количество byte подтипа, сохраняемых SQLite, может увеличиться * в будущих выпусках SQLite. * * Каждая [определяемая приложением function SQL], которая вызывает этот интерфейс, * должна включать свойство [SQLITE_RESULT_SUBTYPE] в свой * argument кодирования текста, если function SQL * [sqlite3_create_function|зарегистрирована]. Если свойство [SQLITE_RESULT_SUBTYPE] * опущено в function, вызывающей sqlite3_result_subtype(), * то в некоторых случаях sqlite3_result_subtype() может не * установить подтип результата. * * Если SQLite скомпилирован с параметром -DSQLITE_STRICT_SUBTYPE=1, , то любая * function SQL, вызывающая интерфейс sqlite3_result_subtype() * и не имеющая свойства SQLITE_RESULT_SUBTYPE, вызовет * ошибку. В будущих версиях SQLite может быть включено -DSQLITE_STRICT_SUBTYPE=1 *  по умолчанию.

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_result_subtype`](../db.lm2#L26811):**

```lm2
db\sql\sqlite3\result_subtype(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:6660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6660) · [sqlite3.h:6686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6686) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_5993a485730327d5"></a>
## `sqlite3_result_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_context` | Контекст выполнения SQL-функции приложения, используемый для её результата, состояния агрегирования и связанных пользовательских данных. |
| `arg2` | `const_char_ptr` | — |
| `arg3` | `int` | — |
| `arg4` | `sqlite3_result_text_arg4_callback` | — |

```c
SQLITE_API void sqlite3_result_text ( sqlite3_context * , const char * , int , void ( * ) ( void * ) )
```

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_result_text`](../db.lm2#L26515):**

```lm2
db\sql\sqlite3\result_text(input_arg1 input_arg2 input_arg3 input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:6648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6648) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_b6044a90577f927a"></a>
## `sqlite3_result_text16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_context` | Контекст выполнения SQL-функции приложения, используемый для её результата, состояния агрегирования и связанных пользовательских данных. |
| `arg2` | `const_void_ptr` | — |
| `arg3` | `int` | — |
| `arg4` | `sqlite3_result_text16_arg4_callback` | — |

```c
SQLITE_API void sqlite3_result_text16 ( sqlite3_context * , const void * , int , void ( * ) ( void * ) )
```

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_result_text16`](../db.lm2#L26583):**

```lm2
db\sql\sqlite3\result_text16(input_arg1 input_arg2 input_arg3 input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:6651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6651) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_8bfd08efd7f91f57"></a>
## `sqlite3_result_text16be`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_context` | Контекст выполнения SQL-функции приложения, используемый для её результата, состояния агрегирования и связанных пользовательских данных. |
| `arg2` | `const_void_ptr` | — |
| `arg3` | `int` | — |
| `arg4` | `sqlite3_result_text16be_arg4_callback` | — |

```c
SQLITE_API void sqlite3_result_text16be ( sqlite3_context * , const void * , int , void ( * ) ( void * ) )
```

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_result_text16be`](../db.lm2#L26599):**

```lm2
db\sql\sqlite3\result_text16be(input_arg1 input_arg2 input_arg3 input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:6653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6653) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_26242570c46250e7"></a>
## `sqlite3_result_text16le`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_context` | Контекст выполнения SQL-функции приложения, используемый для её результата, состояния агрегирования и связанных пользовательских данных. |
| `arg2` | `const_void_ptr` | — |
| `arg3` | `int` | — |
| `arg4` | `sqlite3_result_text16le_arg4_callback` | — |

```c
SQLITE_API void sqlite3_result_text16le ( sqlite3_context * , const void * , int , void ( * ) ( void * ) )
```

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_result_text16le`](../db.lm2#L26615):**

```lm2
db\sql\sqlite3\result_text16le(input_arg1 input_arg2 input_arg3 input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:6652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6652) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_ed09d4166cbbe12d"></a>
## `sqlite3_result_text64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_context` | Контекст выполнения SQL-функции приложения, используемый для её результата, состояния агрегирования и связанных пользовательских данных. |
| `z` | `const_char_ptr` | — |
| `n` | `sqlite3_uint64` | — |
| `arg4` | `sqlite3_result_text64_arg4_callback` | — |
| `encoding` | `uchar` | — |

```c
SQLITE_API void sqlite3_result_text64 ( sqlite3_context * , const char * z , sqlite3_uint64 n , void ( * ) ( void * ) , unsigned char encoding )
```

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_result_text64`](../db.lm2#L26533):**

```lm2
db\sql\sqlite3\result_text64(input_arg1 input_z input_n input_arg4 input_encoding)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:6649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6649) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_75620c0757c9efb1"></a>
## `sqlite3_result_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_context` | Контекст выполнения SQL-функции приложения, используемый для её результата, состояния агрегирования и связанных пользовательских данных. |
| `arg2` | `@sqlite3_value` | Значение SQLite с динамическим типом: целое, число с плавающей точкой, текст, BLOB либо SQL NULL. |

```c
SQLITE_API void sqlite3_result_value ( sqlite3_context * , sqlite3_value * )
```

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_result_value`](../db.lm2#L26771):**

```lm2
db\sql\sqlite3\result_value(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:6654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6654) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_54f85e86632c5950"></a>
## `sqlite3_result_zeroblob`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_context` | Контекст выполнения SQL-функции приложения, используемый для её результата, состояния агрегирования и связанных пользовательских данных. |
| `n` | `int` | — |

```c
SQLITE_API void sqlite3_result_zeroblob ( sqlite3_context * , int n )
```

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_result_zeroblob`](../db.lm2#L26705):**

```lm2
db\sql\sqlite3\result_zeroblob(input_arg1 input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:6656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6656) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_85a128e7395bffbf"></a>
## `sqlite3_result_zeroblob64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_context` | Контекст выполнения SQL-функции приложения, используемый для её результата, состояния агрегирования и связанных пользовательских данных. |
| `n` | `sqlite3_uint64` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_result_zeroblob64 ( sqlite3_context * , sqlite3_uint64 n )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_result_zeroblob64`](../db.lm2#L26796):**

```lm2
db\sql\sqlite3\result_zeroblob64(input_arg1 input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:6657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6657) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_8541dc0d6cda2251"></a>
## `sqlite3_rollback_hook`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Присоединить hook к этой database |
| `arg2` | `sqlite3_rollback_hook_arg2_callback` | Callback function |
| `arg3` | `@` | Аргумент функции |

**Тип результата LMX:** `@`.

```c
SQLITE_API void * sqlite3_rollback_hook ( sqlite3 * , void ( * ) ( void * ) , void * )
```

**Нативный результат:** `void *`.

**Форма вызова [`sqlite3_rollback_hook`](../db.lm2#L27557):**

```lm2
db\sql\sqlite3\rollback_hook(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:7212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7212) · [sqlite3.c:190774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190774) · [sqlite3.c:190775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190775) · [sqlite3.c:190776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190776)


<a id="method-capi_e38ac8e358bae14f"></a>
## `sqlite3_rtree_geometry_callback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |
| `zGeom` | `const_char_ptr` | — |
| `xGeom` | `sqlite3_rtree_geometry_callback_xGeom_callback` | — |
| `pContext` | `@` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_rtree_geometry_callback ( sqlite3 * db , const char * zGeom , int ( * xGeom ) ( sqlite3_rtree_geometry * , int , sqlite3_rtree_dbl * , int * ) , void * pContext )
```

* Зарегистрируйте callback геометрии с именем zGeom, который можно использовать как часть * запроса геометрии R-Tree следующим образом: * * SELECT ... FROM <rtree> WHERE <rtree col> MATCH $zGeom(... params ...)

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_rtree_geometry_callback`](../db.lm2#L26373):**

```lm2
db\sql\sqlite3\rtree_geometry_callback(input_db input_zGeom input_xGeom input_pContext)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:11503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11503) · [sqlite3.h:11509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11509) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_89cd9c108036fa3e"></a>
## `sqlite3_rtree_query_callback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | Зарегистрировать SQL function на этом connection |
| `zQueryFunc` | `const_char_ptr` | Имя новой SQL function |
| `xQueryFunc` | `sqlite3_rtree_query_callback_xQueryFunc_callback` | Callback |
| `pContext` | `@` | Дополнительные данные, передаваемые callback |
| `xDestructor` | `sqlite3_rtree_query_callback_xDestructor_callback` | Destructor для дополнительных данных |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_rtree_query_callback ( sqlite3 * db , const char * zQueryFunc , int ( * xQueryFunc ) ( sqlite3_rtree_query_info * ) , void * pContext , void ( * xDestructor ) ( void * ) )
```

* Зарегистрируйте callback геометрии 2-го поколения с именем zScore, который можно * использовать как часть запроса геометрии R-Tree следующим образом: * * SELECT ... FROM <rtree> WHERE <rtree col> MATCH $zQueryFunc(... params ...)

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_rtree_query_callback`](../db.lm2#L26393):**

```lm2
db\sql\sqlite3\rtree_query_callback(input_db input_zQueryFunc input_xQueryFunc input_pContext input_xDestructor)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:11529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11529) · [sqlite3.h:11535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11535) · [sqlite3.c:226052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L226052) · [sqlite3.c:226055](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L226055) · [sqlite3.c:226056](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L226056) · [sqlite3.c:226054](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L226054) · [sqlite3.c:226053](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L226053)


<a id="method-capi_21963b4fe6f427d7"></a>
## `sqlite3_serialize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | Database connection |
| `zSchema` | `const_char_ptr` | Какую DB сериализовать, например "main", "temp", ... |
| `piSize` | `@sqlite3_int64` | Здесь записывается размер DB, если не NULL |
| `mFlags` | `uint` | Zero или больше flags SQLITE_SERIALIZE_* |

**Тип результата LMX:** `@uchar`.

```c
SQLITE_API unsigned char * sqlite3_serialize ( sqlite3 * db , const char * zSchema , sqlite3_int64 * piSize , unsigned int mFlags )
```

* CAPI3REF: Сериализация базы данных * * Интерфейс sqlite3_serialize(D,S,P,F) возвращает pointer на * memory, которая является сериализацией базы данных S в * [соединение с базой данных] D. Если S является pointer NULL, используется основная база данных. * Если P не является pointer NULL, то в *P записывается размер базы данных в byte*. * * Для обычного файла базы данных на диске сериализация представляет собой просто * копию дискового файла. Для базы данных в memory или базы данных "TEMP" * сериализация представляет собой ту же самую последовательность byte, которая была бы записана * на диск, если бы эта база данных была скопирована на диск. * * Обычный случай: sqlite3_serialize() копирует сериализацию * базы данных в memory, полученную из [sqlite3_malloc64()] и возвращает * pointer на эту memory. Вызывающая сторона несет ответственность за освобождение возвращаемого * значения во избежание утечки memory. Однако, если argument F * содержит bit SQLITE_SERIALIZE_NOCOPY, то выделение memory * не производится, и function sqlite3_serialize() вернет pointer * на представление непрерывной memory базы данных, которое SQLite * в настоящее время использует для этой базы данных, или NULL, если такого непрерывного * представления memory базы данных не существует. Непрерывное * представление базы данных в memory обычно существует только в том случае, если * был предварительный вызов [sqlite3_deserialize(D,S,...)] с теми же * значениями D и S. * Размер базы данных записывается в *P, даже если bit * SQLITE_SERIALIZE_NOCOPY установлен, но непрерывной копии * базы данных не существует. * * После вызова, если bit SQLITE_SERIALIZE_NOCOPY был установлен, * возвращаемое содержимое buffer останется доступным и неизмененным * до следующей операции записи в соединении или до тех пор, пока * соединение не будет закрыто, и приложения не должны * изменять buffer. Если bit был сброшен, SQLite * не сможет получить доступ к возвращенному buffer после вызова. * * Вызов sqlite3_serialize(D,S,P,F) может вернуть NULL, даже если bit * SQLITE_SERIALIZE_NOCOPY опущен в argument F, если * произошла ошибка выделения memory. * * Этот интерфейс опускается, если SQLite скомпилирован с опцией * [SQLITE_OMIT_DESERIALIZE].

**Нативный результат:** `unsigned char *`.

**Форма вызова [`sqlite3_serialize`](../db.lm2#L26289):**

```lm2
db\sql\sqlite3\serialize(input_db input_zSchema input_piSize input_mFlags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:11218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11218) · [sqlite3.h:11262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11262) · [sqlite3.c:11584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11584) · [sqlite3.c:11587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11587) · [sqlite3.c:11586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11586) · [sqlite3.c:11585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11585)


<a id="method-capi_a63dd1bfb65d2ed0"></a>
## `sqlite3_set_authorizer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |
| `xAuth` | `sqlite3_set_authorizer_xAuth_callback` | — |
| `pUserData` | `@` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_set_authorizer ( sqlite3 * , int ( * xAuth ) ( void * , int , const char * , const char * , const char * , const char * ) , void * pUserData )
```

* CAPI3REF: callback авторизации во время компиляции * METHOD: sqlite3 * KEYWORDS: {callback авторизатора} * * ^Эта процедура регистрирует callback авторизатора с определенным * [соединением с базой данных], указанным в первом argument. * ^callback авторизатора вызывается при компиляции операторов SQL * с помощью [sqlite3_prepare()] или его вариантов [sqlite3_prepare_v2()], * [sqlite3_prepare_v3()], [sqlite3_prepare16()], [sqlite3_prepare16_v2()], * and [sqlite3_prepare16_v3()]. ^ На различных * этапах процесса компиляции, когда создается логика * для выполнения различных действий, вызывается callback авторизатора, * чтобы проверить, разрешены ли эти действия. ^callback авторизатора должен * вернуть [SQLITE_OK] для разрешения действия, [SQLITE_IGNORE] для запрета * конкретного действия, но разрешения * компиляции оператора SQL или [SQLITE_DENY] для того, чтобы весь оператор SQL был * отклонен с ошибкой. ^Если callback авторизатора возвращает * любое значение, кроме [SQLITE_IGNORE], [SQLITE_OK], or [SQLITE_DENY] *, то [sqlite3_prepare_v2()] или эквивалентный вызов, который вызвал * авторизатор завершится с ошибкой и выдаст сообщение об ошибке. * * Когда callback возвращает [SQLITE_OK], это означает, что запрошенная операция * одобрена. ^Когда callback возвращает [SQLITE_DENY], * [sqlite3_prepare_v2()] или эквивалентный вызов, который запустил * авторизатор, завершится неудачей с сообщением об ошибке, объясняющим, что * доступ запрещен. * * ^Первый parameter callback авторизатора является копией третьего * parameter интерфейса sqlite3_set_authorizer(). ^Второй parameter * callback — integer [SQLITE_READ | код действия], который указывает * конкретное действие, которое необходимо авторизовать. ^parameter с третьего по шестой * callback представляют собой либо pointer NULL, либо строки с нулевым завершением *, которые содержат дополнительные сведения о действии, которое необходимо авторизовать. * Приложения всегда должны быть готовы встретить pointer NULL в любом * из parameter с третьего по шестой callback авторизации. * * ^Если код действия — [SQLITE_READ] * и callback возвращает [SQLITE_IGNORE], то оператор * [prepared оператор] создается для замены * значения NULL вместо столбца таблицы, который * был бы прочитан, если бы был возвращен [SQLITE_OK]. Возврат [SQLITE_IGNORE] * может использоваться для запрета недоверенному пользователю доступа к отдельным * столбцам таблицы. * ^Когда на таблицу ссылается [SELECT], но значения столбцов * не извлекаются из этой таблицы (например, в запросе типа * "SELECT count(*) FROM tab"), тогда callback авторизатора [SQLITE_READ] * вызывается один раз для этой таблицы с именем столбца, которое представляет собой пустую строку. * ^Если код действия — [SQLITE_DELETE] и callback возвращает * [SQLITE_IGNORE], то операция [DELETE] продолжается, но * [оптимизация усечения] отключена и все строки удаляются по отдельности. * * Авторизатор используется, когда [sqlite3_prepare | подготовка] * операторы SQL из ненадежного источника, чтобы гарантировать, что операторы SQL * не пытаются получить доступ к данным, которые им не разрешено видеть, или что они не * пытаются выполнить вредоносные операторы, которые повреждают базу данных. Например, * приложение может позволить пользователю вводить произвольные * запросы SQL для оценки базой данных. Но приложение * не хочет, чтобы пользователь мог вносить * произвольные изменения в базу данных. Затем можно будет установить авторизатор, пока * введенный пользователем SQL будет [sqlite3_prepare | подготовлено], которое * запрещает все, кроме утверждений [SELECT]. * * Приложения, которым необходимо обрабатывать SQL из ненадежных источников, * могут также рассмотреть возможность снижения ограничений ресурсов с помощью [sqlite3_limit()] * и ограничения размера базы данных с помощью [max_page_count] [PRAGMA] *  в дополнение к использованию авторизатора. * * ^(При соединении с базой данных * одновременно может быть только один авторизатор. Каждый вызов sqlite3_set_authorizer переопределяет * предыдущий вызов.)^ ^Отключите авторизатор, установив callback NULL. * Авторизатор отключен по умолчанию. * * <h3>Ограничения и предостережения</h3><ul> * * <li>callback авторизатора не должен делать ничего, что могло бы изменить * соединение с базой данных, которое вызвало callback авторизатора. * Обратите внимание, что [sqlite3_prepare_v2()] и [sqlite3_step()] изменяют * свои подключения к базе данных в соответствии со значением "modify" в этом параграфе. * * <li>^Когда [sqlite3_prepare_v2()] используется для подготовки оператора, оператор * может быть повторно подготовлен во время [sqlite3_step()] из-за изменения * схемы. Следовательно, приложение должно гарантировать, что * правильный callback авторизатора остается на месте во время [sqlite3_step()]. * * <li>^callback авторизатора вызывается только во время * [sqlite3_prepare()] или его вариантов. Авторизация * не выполняется во время оценки оператора в [sqlite3_step()], если * как указано в предыдущем абзаце, sqlite3_step() вызывает * sqlite3_prepare_v2() для повторной подготовки оператора после изменения схемы. * * callback <li>Authorizer для выражений * [сгенерированного столбца] вызываются при анализе схемы (и, в частности, * когда анализируется [CREATE TABLE] statement, содержащий сгенерированный столбец), * а не когда сгенерированный столбец используется в операторе DML. * Это сделано намеренно, поскольку одна из целей генерируемых столбцов * состоит в том, чтобы дать разработчикам схемы возможность предоставлять закрытый доступ * к привилегированным столбцам и/или function. * * </ul>

* Установите или очистите function авторизации доступа.
*
* function авторизации доступа вызывается во время компиляции
* этап проверки наличия у пользователя разрешения на чтение и/или запись на
* различные field базы данных.  Первый argument function аутентификации
* — это копия третьего argument этой процедуры.  Второй argument
* для function auth — одна из этих констант:
*
* SQLITE_CREATE_INDEX
*       SQLITE_CREATE_TABLE
*       SQLITE_CREATE_TEMP_INDEX
*       SQLITE_CREATE_TEMP_TABLE
*       SQLITE_CREATE_TEMP_TRIGGER
*       SQLITE_CREATE_TEMP_VIEW
*       SQLITE_CREATE_TRIGGER
*       SQLITE_CREATE_VIEW
*       SQLITE_DELETE
*       SQLITE_DROP_INDEX
*       SQLITE_DROP_TABLE
*       SQLITE_DROP_TEMP_INDEX
*       SQLITE_DROP_TEMP_TABLE
*       SQLITE_DROP_TEMP_TRIGGER
*       SQLITE_DROP_TEMP_VIEW
*       SQLITE_DROP_TRIGGER
*       SQLITE_DROP_VIEW
*       SQLITE_INSERT
*       SQLITE_PRAGMA
*       SQLITE_READ
*       SQLITE_SELECT
*       SQLITE_TRANSACTION
*       SQLITE_UPDATE
*
*  Третий и четвертый argument function аутентификации — это имя
* таблица и столбец, к которым осуществляется доступ.  function аутентификации
* должен возвращать либо SQLITE_OK, SQLITE_DENY, , либо SQLITE_IGNORE.  Если
* Возвращается SQLITE_OK, это означает, что доступ разрешен.  SQLITE_DENY
* означает, что оператор SQL никогда не будет выполняться - вызов sqlite3_exec()
* вернется с ошибкой.  SQLITE_IGNORE означает, что оператор SQL
* должно запуститься, но попытки прочитать указанный столбец вернут NULL
* и попытки записи столбца будут игнорироваться.
*
* Установка function аутентификации на NULL отключает этот хук.  По умолчанию
* настройка function аутентификации — NULL.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_set_authorizer`](../db.lm2#L27576):**

```lm2
db\sql\sqlite3\set_authorizer(input_arg1 input_xAuth input_pUserData)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:126524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L126524) · [sqlite3.h:3390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3390) · [sqlite3.h:3491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3491) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_11a921a8d8fe752e"></a>
## `sqlite3_set_auxdata`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_context` | Контекст выполнения SQL-функции приложения, используемый для её результата, состояния агрегирования и связанных пользовательских данных. |
| `N` | `int` | — |
| `arg3` | `@` | — |
| `arg4` | `sqlite3_set_auxdata_arg4_callback` | — |

```c
SQLITE_API void sqlite3_set_auxdata ( sqlite3_context * , int N , void * , void ( * ) ( void * ) )
```

* Установите pointer вспомогательных данных и function удаления для argument iArg * для пользовательской function, определенной pCtx. Любое предыдущее значение * удаляется путем вызова function удаления, указанной при его установке. * * Крайний левый argument — 0. * * Недокументированное поведение: если iArg отрицательно, сделайте данные доступными * для всех function в текущем подготовленном операторе, используя iArg в качестве * кода доступа.

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_set_auxdata`](../db.lm2#L26725):**

```lm2
db\sql\sqlite3\set_auxdata(input_arg1 input_N input_arg3 input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:94500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94500) · [sqlite3.h:6400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6400) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_56147eb3200577f2"></a>
## `sqlite3_set_clientdata`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Присоединить client data к этому connection |
| `arg2` | `const_char_ptr` | Имя client data |
| `arg3` | `@` | Сами client data |
| `arg4` | `sqlite3_set_clientdata_arg4_callback` | Destructor |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_set_clientdata ( sqlite3 * , const char * , void * , void ( * ) ( void * ) )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_set_clientdata`](../db.lm2#L26153):**

```lm2
db\sql\sqlite3\set_clientdata(input_arg1 input_arg2 input_arg3 input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:6461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6461) · [sqlite3.c:192296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192296) · [sqlite3.c:192297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192297) · [sqlite3.c:192298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192298) · [sqlite3.c:192299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192299)


<a id="method-capi_203900cc7807ae42"></a>
## `sqlite3_set_errmsg`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |
| `errcode` | `int` | — |
| `zErrMsg` | `const_char_ptr` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_set_errmsg ( sqlite3 * db , int errcode , const char * zErrMsg )
```

* CAPI3REF: установите error code и сообщение * METHOD: sqlite3 * * Установите error code handle базы данных, переданный в качестве первого argument *, в errcode, а сообщение об ошибке — в копию string с нулевым символом в конце * zErrMsg. Если zErrMsg передается NULL, то сообщение об ошибке устанавливается на * сообщение по умолчанию, связанное с предоставленным error code. Последующие * вызовы [sqlite3_errcode()] и [sqlite3_errmsg()] и им подобных будут * возвращать значения, установленные этой подпрограммой, вместо того, что было ранее * установлено самим SQLite. * * Эта function возвращает SQLITE_OK, если error code и сообщение об ошибке * успешно установлены, SQLITE_NOMEM, если происходит OOM, и SQLITE_MISUSE, если * handle базы данных равен NULL или недействителен. * * error code и сообщение, установленные этой подпрограммой, остаются в силе до тех пор, пока * они не будут изменены либо другим вызовом этой подпрограммы, либо пока они не будут * изменены самим SQLite, чтобы отразить результат некоторого * последующего вызова API. * * Эта function предназначена для использования расширениями или оболочками SQLite. Идея состоит в том, что расширение или оболочка могут использовать эту процедуру для установки сообщений об ошибках и error code и, таким образом, вести себя больше как базовая function SQLite * с точки зрения приложения.

* Установите error code и сообщение об ошибке, связанное с handle базы данных.
*
* Эта процедура предназначена для вызова внешними расширениями (например:
* Продление сеанса). Внутренняя логика должна вызывать sqlite3Error() или
* sqlite3ErrorWithMsg() напрямую.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_set_errmsg`](../db.lm2#L26960):**

```lm2
db\sql\sqlite3\set_errmsg(input_db input_errcode input_zErrMsg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:191120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L191120) · [sqlite3.h:4288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4288) · [sqlite3.h:4314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4314) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_d88ef21591525e84"></a>
## `sqlite3_set_last_insert_rowid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |
| `arg2` | `sqlite3_int64` | — |

```c
SQLITE_API void sqlite3_set_last_insert_rowid ( sqlite3 * , sqlite3_int64 )
```

* CAPI3REF: установите значение последней вставленной строки. * METHOD: sqlite3 * * method sqlite3_set_last_insert_rowid(D, R) позволяет приложению * устанавливать значение, возвращаемое вызовом sqlite3_last_insert_rowid(D) в R * без вставки строки в базу данных.

* Установите значение, возвращаемое function sqlite3_last_insert_rowid() API .

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_set_last_insert_rowid`](../db.lm2#L27508):**

```lm2
db\sql\sqlite3\set_last_insert_rowid(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:189498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L189498) · [sqlite3.h:2797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2797) · [sqlite3.h:2805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2805) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_e62820e6929cc853"></a>
## `sqlite3_setlk_timeout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |
| `ms` | `int` | — |
| `flags` | `int` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_setlk_timeout ( sqlite3 * , int ms , int flags )
```

* CAPI3REF: Установите timeout Setlk * METHOD: sqlite3 * * Эта процедура полезна только в сборках SQLITE_ENABLE_SETLK_TIMEOUT. Если * VFS поддерживает блокирующие lock, он устанавливает timeout в мс, используемое * подходящими lock, выполняемыми в базах данных режима wal с помощью * указанного handle базы данных. В сборках, отличных от SQLITE_ENABLE_SETLK_TIMEOUT, или если VFS * не поддерживает блокирующие lock, эта function неактивна. * * Передача 0 этой function полностью отключает lock блокировок. Передача * -1 в эту function требует, чтобы VFS блокировался на долгое время - * на неопределенный срок, если это возможно. Результаты передачи любого другого отрицательного значения * не определены. * * Внутренне каждый handle базы данных SQLite хранит два значения timeout - * busy-timeout (используется для баз данных в режиме отката или если VFS * не поддерживает блокирующие lock) и setlk-timeout (используется для блокирования блокировок * в базах данных в режиме wal). method sqlite3_busy_timeout() устанавливает оба значения *, эта function устанавливает только значение setlk-timeout. Таким образом, * чтобы настроить отдельные значения timeout занятости и setlk-timeout для одного * handle базы данных, вызовите sqlite3_busy_timeout(), а затем эту function. * * Всякий раз, когда количество подключений к базе данных в режиме wal падает с * 1 до 0, последнее соединение устанавливает исключительную lock базы данных, * затем проверяет точки и удаляет файл wal. При этом любое * новое соединение, пытающееся прочитать данные из базы данных, завершается * ошибкой SQLITE_BUSY. Или, если flag SQLITE_SETLK_BLOCK_ON_CONNECT * передан этому API, новое соединение блокируется до тех пор, пока не будет снята исключительная lock *.

* Установите значение timeout setlk.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_setlk_timeout`](../db.lm2#L26996):**

```lm2
db\sql\sqlite3\setlk_timeout(input_arg1 input_ms input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:190246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190246) · [sqlite3.h:3093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3093) · [sqlite3.h:3124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3124) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_a241bc744d048a90"></a>
## `sqlite3_shutdown`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_shutdown ( void )
```

* Отменить эффекты sqlite3_initialize(). Не следует вызывать, * если имеются незавершенные соединения с базой данных или выделение memory, или * пока какая-либо часть SQLite используется в любом thread. Эта процедура * не является потокобезопасной. Но безопасно вызывать эту процедуру *, когда SQLite уже выключен. Если SQLite уже закрыт * при вызове этой подпрограммы, то эта подпрограмма является безвредной и неактивной.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_shutdown`](../db.lm2#L28663):**

```lm2
db\sql\sqlite3\shutdown()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sqlite3.c:188732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L188732) · [sqlite3.h:1690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L1690)


<a id="method-capi_b45cd7caf11ab39b"></a>
## `sqlite3_sleep`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_sleep ( int )
```

* CAPI3REF: приостановить выполнение на короткое время * * function sqlite3_sleep() заставляет текущий thread приостановить выполнение * как минимум на количество миллисекунд, указанное в ее parameter. * * Если операционная система не поддерживает запросы сна с * разрешением времени в миллисекундах, то время будет округлено до * ближайшей секунды. Возвращается количество миллисекунд сна, фактически * запрошенное у операционной системы. * * ^SQLite реализует этот интерфейс, вызывая method xSleep() * object по умолчанию [sqlite3_vfs]. Если method xSleep() * стандартного VFS реализован неправильно или не реализован * вообще, то поведение sqlite3_sleep() может отличаться от описания * в предыдущих параграфах. * * Если в sqlite3_sleep() передается отрицательный argument, результаты * зависят от VFS и операционной системы. Некоторые системы рассматривают отрицательный argument как * указание спать навсегда. Другие понимают это как «не спать* вообще». ^В версии SQLite 3.42.0  и более поздних версиях отрицательный * argument, передаваемый в sqlite3_sleep(), заменяется на ноль перед его передачей * в method xSleep VFS.

* Поспите немного.  Возвращает количество времени сна.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_sleep`](../db.lm2#L24874):**

```lm2
db\sql\sqlite3\sleep(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:192543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192543) · [sqlite3.h:6840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6840) · [sqlite3.h:6864](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6864)


<a id="method-capi_cad4b378a2cf8565"></a>
## `sqlite3_snapshot_cmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p1` | `@sqlite3_snapshot` | — |
| `p2` | `@sqlite3_snapshot` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_snapshot_cmp ( sqlite3_snapshot * p1 , sqlite3_snapshot * p2 )
```

* CAPI3REF: Сравните возраст двух handle моментальных снимков. * METHOD: sqlite3_snapshot * * Интерфейс sqlite3_snapshot_cmp(P1, P2)  используется для сравнения возраста * двух действительных handle моментальных снимков. * * Если два handle снимка не связаны с одним и тем же * файлом базы данных, результат сравнения не определен. * * Кроме того, результат сравнения действителен только в том случае, если * оба handle моментального снимка были получены путем вызова sqlite3_snapshot_get() с момента * последнего удаления файла wal. Файл wal удаляется, когда база данных * возвращается в режим отката или когда количество клиентов * базы данных падает до нуля. Если какой-либо handle моментального снимка был получен до того, как * файл wal был последний раз удален, значение, возвращаемое этой function *, не определено. * * В противном случае этот API возвращает отрицательное значение, если P1 ссылается на * более старый снимок, чем P2, ноль, если два handle ссылаются на один и тот же снимок * базы данных, и положительное значение, если P1 является более новым снимком, чем P2. * * Этот интерфейс доступен только в том случае, если SQLite скомпилирован с опцией * [SQLITE_ENABLE_SNAPSHOT].

* Возвращает значение +ve, если снимок p1 новее, чем p2. Значение -ve, если
* p1 старше, чем p2, и равен нулю, если p1 и p2 представляют собой один и тот же снимок.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_snapshot_cmp`](../db.lm2#L29306):**

```lm2
db\sql\sqlite3\snapshot_cmp(input_p1 input_p2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:71527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L71527) · [sqlite3.h:11163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11163) · [sqlite3.h:11188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11188)


<a id="method-capi_36de700cd1d32470"></a>
## `sqlite3_snapshot_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_snapshot` | — |

```c
SQLITE_API void sqlite3_snapshot_free ( sqlite3_snapshot * )
```

* CAPI3REF: Уничтожить снимок * DESTRUCTOR: sqlite3_snapshot * * ^Интерфейс [sqlite3_snapshot_free(P)] уничтожает [sqlite3_snapshot] P. * Приложение должно в конечном итоге освободить каждый object [sqlite3_snapshot] *, используя эту процедуру, чтобы избежать утечки memory. * * Интерфейс [sqlite3_snapshot_free()] доступен только тогда, когда используется * опция времени компиляции [SQLITE_ENABLE_SNAPSHOT].

* Освободите handle снимка, полученный из sqlite3_snapshot_get().

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_snapshot_free`](../db.lm2#L29291):**

```lm2
db\sql\sqlite3\snapshot_free(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:193566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L193566) · [sqlite3.h:11150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11150) · [sqlite3.h:11161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11161)


<a id="method-capi_d304c51f744ac869"></a>
## `sqlite3_snapshot_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |
| `zSchema` | `const_char_ptr` | — |
| `ppSnapshot` | `@@sqlite3_snapshot` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_snapshot_get ( sqlite3 * db , const char * zSchema , sqlite3_snapshot * * ppSnapshot )
```

* CAPI3REF: Запись снимка базы данных * CONSTRUCTOR: sqlite3_snapshot * * ^Интерфейс [sqlite3_snapshot_get(D,S,P)] пытается создать * новый object [sqlite3_snapshot], который записывает текущее состояние * схемы S в соединении с базой данных D. ^В случае успеха интерфейс * [sqlite3_snapshot_get(D,S,P)] записывает pointer на вновь созданный * object [sqlite3_snapshot] в *P и возвращает SQLITE_OK. * Если на схеме S еще нет открытой транзакции чтения, * когда вызывается эта function, она открывается автоматически. * * Если этой function открывается транзакция чтения, то гарантируется, * что возвращенный object моментального снимка не может быть признан недействительным средством записи * базы данных или контрольным pointer до тех пор, пока транзакция чтения не будет закрыта. Это * не гарантируется, если транзакция чтения уже открыта на момент вызова этой * function. В этом случае любая последующая операция записи или контрольной точки * в базе данных может сделать недействительным handle возвращенного снимка, * даже если транзакция чтения остается открытой. * * Для успешного выполнения этой function должно выполняться следующее. Если какое-либо из * следующих утверждений ложно при вызове sqlite3_snapshot_get() *, возвращается SQLITE_ERROR. В этом случае окончательное значение *P не определено *. * * <ul> * <li> handle базы данных не должен находиться в [режиме автофиксации]. * * <li> Схема S [подключения к базе данных] D должна быть базой данных [режим WAL]. * * <li> Не должно быть открытой транзакции записи в схеме S соединения базы данных * D. * * <li> Одна или несколько транзакций должны быть записаны в текущий * файл wal, поскольку он был создан на диске (любым соединением). Это означает, * что моментальный снимок базы данных в режиме wal без файла wal невозможно сделать сразу после ее первого открытия. Сначала в него должна быть записана хотя бы одна транзакция*. * </ul> * * Эта function также может возвращать SQLITE_NOMEM. Если он вызывается с * handle базы данных в режиме автофиксации, но завершается неудачно по какой-либо другой причине, * будет ли открыта транзакция чтения в схеме S, не определено. * * object [sqlite3_snapshot], возвращенный в результате успешного вызова * [sqlite3_snapshot_get()], должен быть освобожден с помощью [sqlite3_snapshot_free()] * во избежание утечки memory. * * Интерфейс [sqlite3_snapshot_get()] доступен только при использовании опции * [SQLITE_ENABLE_SNAPSHOT] времени компиляции.

* Получите handle моментального снимка базы данных zDb в данный момент.
* читается handle db.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_snapshot_get`](../db.lm2#L26250):**

```lm2
db\sql\sqlite3\snapshot_get(input_db input_zSchema input_ppSnapshot)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:193438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L193438) · [sqlite3.h:11044](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11044) · [sqlite3.h:11095](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11095) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_9c09a16711476334"></a>
## `sqlite3_snapshot_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |
| `zSchema` | `const_char_ptr` | — |
| `pSnapshot` | `@sqlite3_snapshot` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_snapshot_open ( sqlite3 * db , const char * zSchema , sqlite3_snapshot * pSnapshot )
```

* CAPI3REF: Запуск транзакции чтения для исторического снимка * METHOD: sqlite3_snapshot * * ^Интерфейс [sqlite3_snapshot_open(D,S,P)] либо запускает новую транзакцию чтения *, либо обновляет существующую для схемы S * [соединение с базой данных] D так, что транзакция чтения ссылается на * исторический [снимок] P, а не на самое последнее изменение в * базе данных. ^Интерфейс [sqlite3_snapshot_open()] возвращает SQLITE_OK * в случае успеха или соответствующий [error code] в случае неудачи. * * ^Для успеха соединение с базой данных не должно * находиться в [режиме автофиксации] при вызове [sqlite3_snapshot_open(D,S,P)]. Если * уже открыта транзакция чтения в схеме S, то handle базы данных * не должен иметь активных операторов (инструкции SELECT, которые были переданы * в sqlite3_step(), но не в sqlite3_reset() или sqlite3_finalize()). * SQLITE_ERROR , возвращаются, если любое из этих условий нарушено, или * если схема S не существует, или если object моментального снимка недействителен. * * ^A Вызов sqlite3_snapshot_open() не сможет открыться, если указанный * снимок был перезаписан [контрольной точкой]. В этом случае * SQLITE_ERROR_SNAPSHOT * * Если при вызове этой function уже есть открытая транзакция чтения, то та же транзакция чтения остается открытой (в том же * снимке базы данных), если возвращается SQLITE_ERROR, SQLITE_BUSY  или SQLITE_ERROR_SNAPSHOT *. Если возвращается другой error code. пример SQLITE_PROTOCOL или error code * SQLITE_IOERR - тогда окончательное состояние * транзакции чтения не определено. Если возвращается SQLITE_OK, то * транзакция чтения теперь открыта для снимка базы данных P. * * ^(Вызов [sqlite3_snapshot_open(D,S,P)] завершится неудачей, если * соединение с базой данных D не знает, что файл базы данных для. * схема S находится в [режиме WAL]. Соединение с базой данных может не знать *, что файл базы данных находится в [режиме WAL], если ранее не было * операций ввода-вывода в этом соединении с базой данных или если база данных перешла в [режим WAL] * после последнего ввода-вывода в соединении с базой данных.)^ * (Подсказка: запустите "[PRAGMA application_id]" для нового * открытого соединения с базой данных, чтобы подготовить его к использованию снимков.) * * Интерфейс [sqlite3_snapshot_open()] доступен только при использовании * [SQLITE_ENABLE_SNAPSHOT] параметра времени компиляции.

* Откройте транзакцию чтения для снимка, идентифицированного pSnapshot.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_snapshot_open`](../db.lm2#L26308):**

```lm2
db\sql\sqlite3\snapshot_open(input_db input_zSchema input_pSnapshot)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:193479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L193479) · [sqlite3.h:11101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11101) · [sqlite3.h:11144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11144) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_7f77e63380f1b9c3"></a>
## `sqlite3_snapshot_recover`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |
| `zDb` | `const_char_ptr` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_snapshot_recover ( sqlite3 * db , const char * zDb )
```

* CAPI3REF: восстановление снимков из файла wal * METHOD: sqlite3_snapshot * * Если [файл WAL] остается на диске после закрытия всех соединений с базой данных * (либо с помощью [SQLITE_FCNTL_PERSIST_WAL] [управления файлами] *, либо потому, что последний процесс, открывавший базу данных, завершился без * вызова [sqlite3_close()]) и впоследствии открывается * новое соединение с этой базой данных и [файлом WAL], интерфейс [sqlite3_snapshot_open()] * сможет открыть только последнюю транзакцию, добавленную в файл WAL *, даже если файл WAL содержит другие действительные транзакции. * * Эта function пытается сканировать файл WAL, связанный с базой данных zDb * handle базы данных db, и сделать все действительные снимки доступными для * sqlite3_snapshot_open(). Это ошибка, если в базе данных уже открыта * транзакция чтения или если база данных не является * базой данных режима WAL. * * SQLITE_OK возвращается в случае успеха или error code SQLite в противном случае. * * Этот интерфейс доступен только в том случае, если SQLite скомпилирован с опцией * [SQLITE_ENABLE_SNAPSHOT].

* Восстановите как можно больше снимков из файла wal, связанного с
* схема zDb базы данных db.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_snapshot_recover`](../db.lm2#L25790):**

```lm2
db\sql\sqlite3\snapshot_recover(input_db input_zDb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:193534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L193534) · [sqlite3.h:11193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11193) · [sqlite3.h:11216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11216) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_24d6f413dadf776f"></a>
## `sqlite3_snprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | — |
| `arg2` | `@char` | — |
| `arg3` | `const_char_ptr` | — |
| `varargs` | `[]lmx` | — |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `@char`.

```c
SQLITE_API char * sqlite3_snprintf ( int , char * , const char * , ... )
```

**Нативный результат:** `char *`.

**Форма вызова `sqlite3_snprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [sqlite3.h:3256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3256)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_51f30e3e2f6cc9a5"></a>
## `sqlite3_soft_heap_limit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `N` | `int` | — |

```c
SQLITE_API SQLITE_DEPRECATED void sqlite3_soft_heap_limit ( int N )
```

* CAPI3REF: Устаревший интерфейс мягкого ограничения heap * устарел * * Это устаревшая версия интерфейса [sqlite3_soft_heap_limit64()] *. Эта процедура предусмотрена только для исторической совместимости*. Все новые приложения должны использовать интерфейс * [sqlite3_soft_heap_limit64()], а не этот.

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_soft_heap_limit`](../db.lm2#L24843):**

```lm2
db\sql\sqlite3\soft_heap_limit(input_N)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:7486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7486) · [sqlite3.h:7495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7495)


<a id="method-capi_f5f0c1e1305103c7"></a>
## `sqlite3_soft_heap_limit64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `N` | `sqlite3_int64` | — |

**Тип результата LMX:** `sqlite3_int64`.

```c
SQLITE_API sqlite3_int64 sqlite3_soft_heap_limit64 ( sqlite3_int64 N )
```

* CAPI3REF: наложить ограничение на размер heap * * Эти интерфейсы накладывают ограничения на объем memory heap, которая будет * использоваться всеми соединениями с базой данных в рамках одного процесса. * * ^Интерфейс sqlite3_soft_heap_limit64() устанавливает и/или запрашивает * мягкий предел объема heap memory, который может быть выделен SQLite. * ^SQLite стремится поддерживать использование memory heap ниже предела мягкой heap, * уменьшая количество страниц, хранящихся в страничном cache * по мере того, как использование memory heap приближается к пределу. * ^Предел мягкой heap равен "soft", потому что даже несмотря на то, что SQLite стремится оставаться * ниже предела, он скорее превысит предел, чем создаст * ошибку [SQLITE_NOMEM]. Другими словами, мягкий предел heap* носит лишь рекомендательный характер. * * ^Интерфейс sqlite3_hard_heap_limit64(N) устанавливает жесткую верхнюю границу * N byte на объем выделяемой memory. ^Интерфейс * sqlite3_hard_heap_limit64(N) аналогичен * sqlite3_soft_heap_limit64(N), за исключением того, что memory allocation прекращается * при достижении предела жесткой heap. * * ^return value как из sqlite3_soft_heap_limit64(), так и из * sqlite3_hard_heap_limit64() — это размер * ограничения heap перед вызовом или отрицательное значение в случае * ошибки. ^Если argument N отрицательный *, предел heap не изменяется. Следовательно, текущий * размер ограничений heap можно определить, вызвав * sqlite3_soft_heap_limit64(-1)  или sqlite3_hard_heap_limit(-1). * * ^Установка пределов heap на ноль отключает механизм ограничения heap. * * ^Предел мягкой heap не может превышать предел жесткой heap. * ^Если ограничение жесткой heap включено и если sqlite3_soft_heap_limit(N) * вызывается со значением N, превышающим предел жесткой heap, * предел мягкой heap устанавливается равным значению ограничения жесткой heap. * ^Мягкое ограничение heap включается автоматически всякий раз, когда включено * жесткое ограничение heap. ^Когда вызывается sqlite3_hard_heap_limit64(N) и * предел мягкой heap находится за пределами диапазона 1..N, тогда предел мягкой heap * устанавливается равным N. ^Вызов sqlite3_soft_heap_limit64(0) , когда * включен предел жесткой heap, делает предел мягкой heap равным * пределу жесткой heap. * * Пределы memory allocation также можно настроить с помощью * [PRAGMA soft_heap_limit] and [PRAGMA hard_heap_limit]. * * ^(Ограничения heap не применяются в текущей реализации *, если выполняется одно или несколько из следующих условий: * * <ul> * <li>  Значение ограничения установлено в ноль. * <li> Учет memory отключается с помощью комбинации * [sqlite3_config]([SQLITE_CONFIG_MEMSTATUS],...) опция времени запуска и * опция времени компиляции [SQLITE_DEFAULT_MEMSTATUS] * <li> Альтернативная реализация страничного cache определяется с помощью * [sqlite3_config]([SQLITE_CONFIG_PCACHE2],...). * <li> cache страниц распределяется из собственного пула memory, предоставленного * [sqlite3_config]([SQLITE_CONFIG_PAGECACHE],...) , а не из heap *). </ul>)^ * * Обстоятельства, при которых SQLite будет применять ограничения heap, * могут измениться в будущих выпусках SQLite.

* Установите мягкий предел размера heap для библиотеки.  argument
* ноль отключает ограничение.  Отрицательный argument – это бездействующий argument, используемый для
* получить return value.
*
* return value — это значение предела heap непосредственно перед этим
* был вызван интерфейс.
*
* Если включено жесткое ограничение heap, то мягкое ограничение heap не может
* быть отключенным и не превышать предел жесткой heap.

**Нативный результат:** `sqlite3_int64`.

**Форма вызова [`sqlite3_soft_heap_limit64`](../db.lm2#L30266):**

```lm2
db\sql\sqlite3\soft_heap_limit64(input_N)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:31910](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L31910) · [sqlite3.h:7419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7419) · [sqlite3.h:7483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7483)


<a id="method-capi_d1f41cb0d76adb67"></a>
## `sqlite3_sourceid`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_char_ptr`.

```c
SQLITE_API const char * sqlite3_sourceid ( void )
```

Вернуть идентификатор источника для этой библиотеки

**Нативный результат:** `const char *`.

**Форма вызова [`sqlite3_sourceid`](../db.lm2#L28608):**

```lm2
db\sql\sqlite3\sourceid()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sqlite3.c:271128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L271128) · [sqlite3.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L190)


<a id="method-capi_63ca093592dff3fb"></a>
## `sqlite3_sql`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStmt` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |

**Тип результата LMX:** `const_char_ptr`.

```c
SQLITE_API const char * sqlite3_sql ( sqlite3_stmt * pStmt )
```

* CAPI3REF: Получение оператора SQL * METHOD: sqlite3_stmt * * ^Интерфейс sqlite3_sql(P) возвращает pointer на копию текста UTF-8 * SQL , использованного для создания [подготовленного оператора] P, если P был * создан [sqlite3_prepare_v2()], [sqlite3_prepare_v3()], * [sqlite3_prepare16_v2()],  или [sqlite3_prepare16_v3()]. * ^Интерфейс sqlite3_expanded_sql(P) возвращает pointer на string UTF-8 * , содержащую текст SQL подготовленного оператора P с расширенными * [связанными parameter]. * ^Интерфейс sqlite3_normalized_sql(P) возвращает pointer на string UTF-8 * , содержащую нормализованный текст SQL подготовленного оператора P. Семантика *, используемая для нормализации оператора SQL, не указана и может * быть изменена. Как минимум, буквальные значения будут заменены подходящими * заполнителями. * * ^(Например, если подготовленный оператор создан с использованием текста SQL * "SELECT $abc,:xyz" и parameter if $abc is bound to integer 2345 * and parameter :xyz is unbound, then sqlite3_sql() will return * the original string, "SELECT $abc,:xyz" but sqlite3_expanded_sql() * will return "SELECT 2345,NULL".)^ * * ^Интерфейс sqlite3_expanded_sql() возвращает NULL, если для хранения результата недостаточно * memory, или если результат превысит * максимальную длину string, определенную parameter [SQLITE_LIMIT_LENGTH]. * * ^Опция времени компиляции [SQLITE_TRACE_SIZE_LIMIT] ограничивает * размер связанных расширений parameter ^Опция времени компиляции [SQLITE_OMIT_TRACE] заставляет sqlite3_expanded_sql() всегда возвращать NULL. sqlite3_sql(P) и sqlite3_normalized_sql(P) * управляются SQLite и автоматически освобождаются, когда подготовленный * оператор завершается * ^string, возвращаемая sqlite3_expanded_sql(P), с другой стороны, * получается из [sqlite3_malloc()] и должна быть освобождена приложением * путем ее передачи. [sqlite3_free()]. * * ^Интерфейс sqlite3_normalized_sql() доступен только в том случае, если * определена опция времени компиляции [SQLITE_ENABLE_NORMALIZE].

* Возвращает SQL, связанный с подготовленным оператором.

**Нативный результат:** `const char *`.

**Форма вызова [`sqlite3_sql`](../db.lm2#L29424):**

```lm2
db\sql\sqlite3\sql(input_pStmt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:95488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95488) · [sqlite3.h:4689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4689) · [sqlite3.h:4730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4730) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_38a71dea6fe37e55"></a>
## `sqlite3_status`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `op` | `int` | — |
| `pCurrent` | `@int` | — |
| `pHighwater` | `@int` | — |
| `resetFlag` | `int` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_status ( int op , int * pCurrent , int * pHighwater , int resetFlag )
```

* CAPI3REF: Статус выполнения SQLite * * ^Эти интерфейсы используются для получения информации о состоянии выполнения * о производительности SQLite и, при необходимости, для сброса различных * отметок высокого уровня. ^Первый argument — это integer код * конкретного parameter, который необходимо измерить. ^(Распознанные integer коды * имеют вид [parameter состояния | SQLITE_STATUS_...].)^ * ^Текущее значение parameter возвращается в *pCurrent. * ^Наивысшее записанное значение возвращается в *pHighwater. ^Если * resetFlag истинно, то наибольшее значение записи сбрасывается после записи * *pHighwater. ^(Некоторые parameter не записывают наибольшее * значение. Для этих parameter * ничего не записывается в *pHighwater, а resetFlag игнорируется.)^ * ^(Другие parameter записывают только верхнюю отметку, а не текущее * значение. Для этих последних parameter ничего не записывается в *pCurrent.)^ * * ^sqlite3_status() и Подпрограммы sqlite3_status64() возвращают * SQLITE_OK в случае успеха и ненулевой [error code] в случае неудачи. * * Если текущее значение или верхняя отметка слишком велики, чтобы * быть представлены integer 32, то значения, возвращаемые * sqlite3_status(), не определены. * * См. также: [sqlite3_db_status()]

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_status`](../db.lm2#L25171):**

```lm2
db\sql\sqlite3\status(input_op input_pCurrent input_pHighwater input_resetFlag)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:9007](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9007) · [sqlite3.h:9033](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9033)


<a id="method-capi_4bdc0b2d47500fa6"></a>
## `sqlite3_status64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `op` | `int` | — |
| `pCurrent` | `@sqlite3_int64` | — |
| `pHighwater` | `@sqlite3_int64` | — |
| `resetFlag` | `int` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_status64 ( int op , sqlite3_int64 * pCurrent , sqlite3_int64 * pHighwater , int resetFlag )
```

* Информация о состоянии запроса.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_status64`](../db.lm2#L25188):**

```lm2
db\sql\sqlite3\status64(input_op input_pCurrent input_pHighwater input_resetFlag)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:25439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L25439) · [sqlite3.h:9034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9034)


<a id="method-capi_a529e58f3c6fcc32"></a>
## `sqlite3_step`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_step ( sqlite3_stmt * )
```

* CAPI3REF: Оценка оператора SQL * METHOD: sqlite3_stmt * * После того, как [подготовленный оператор] был подготовлен с использованием любого из * [sqlite3_prepare_v2()], [sqlite3_prepare_v3()], [sqlite3_prepare16_v2()], * or [sqlite3_prepare16_v3()] или одного из устаревших * интерфейсов [sqlite3_prepare()] или [sqlite3_prepare16()], эта function * должна быть вызвана один или несколько раз для оценки оператора. * * Детали поведения интерфейса sqlite3_step() зависят * от того, был ли оператор подготовлен с использованием более новых интерфейсов "vX" * [sqlite3_prepare_v3()], [sqlite3_prepare_v2()], [sqlite3_prepare16_v3()], * [sqlite3_prepare16_v2()]  или старых устаревших * интерфейсов [sqlite3_prepare()] и [sqlite3_prepare16()]. Использование * нового интерфейса "vX" рекомендуется для новых приложений, однако устаревший * интерфейс будет по-прежнему поддерживаться. * * ^В устаревшем интерфейсе return value будет либо [SQLITE_BUSY], * [SQLITE_DONE], [SQLITE_ROW], [SQLITE_ERROR], , либо [SQLITE_MISUSE]. * ^При использовании интерфейса "v2" также могут быть возвращены любые другие [результирующие коды] или * [расширенные результирующие коды]. * * ^[SQLITE_BUSY] означает, что ядру базы данных не удалось получить * lock базы данных, необходимые для выполнения его работы. ^Если оператор является [COMMIT] * или происходит вне явной транзакции, вы можете повторить оператор *. Если оператор не является [COMMIT] и происходит в * явной транзакции, то перед * продолжением транзакции следует выполнить откат. * * ^[SQLITE_DONE] означает, что оператор * успешно завершил выполнение. sqlite3_step() не следует снова вызывать на этой виртуальной * машине без предварительного вызова [sqlite3_reset()] для сброса виртуальной * машины обратно в исходное состояние. * * ^Если выполняемый оператор SQL возвращает какие-либо данные, то [SQLITE_ROW] * возвращается каждый раз, когда новая строка данных готова для обработки * вызывающей стороной. Доступ к значениям можно получить с помощью [function доступа к столбцам]. * sqlite3_step() вызывается снова для получения следующей строки данных. * * ^[SQLITE_ERROR] означает, что произошла ошибка во время выполнения (например, нарушение * ограничения). sqlite3_step() не следует вызывать повторно * для VM. Более подробную информацию можно получить, позвонив по телефону [sqlite3_errmsg()]. * ^При использовании устаревшего интерфейса более конкретный error code (например, * [SQLITE_INTERRUPT], [SQLITE_SCHEMA], [SQLITE_CORRUPT],  и т. д.) * можно получить, вызвав [sqlite3_reset()] в * [подготовленном операторе]. ^ В интерфейсе "v2" * более конкретный error code, возвращаемый непосредственно sqlite3_step(). * * [SQLITE_MISUSE] , означает, что эта подпрограмма была вызвана ненадлежащим образом. * Возможно, он был вызван по [подготовленному заявлению], которое * уже было [sqlite3_finalize | Finalized] или на том, который * ранее возвращал [SQLITE_ERROR] или [SQLITE_DONE]. Или это может быть тот случай, когда одно и то же соединение с базой данных используется двумя или * более thread в один и тот же момент времени. * * Для всех версий SQLite до 3.6.23.1, a включительно вызов * [sqlite3_reset()] требовался после того, как sqlite3_step() возвращал что-либо * кроме [SQLITE_ROW] перед любым последующим вызовом * sqlite3_step(). Невозможность сброса подготовленного оператора с помощью * [sqlite3_reset()] приведет к возврату [SQLITE_MISUSE] из * sqlite3_step(). Но после того, как [версия 3.6.23.1] ([dateof:3.6.23.1]), * sqlite3_step()  начала * автоматически вызывать [sqlite3_reset()] в этом случае * вместо возврата [SQLITE_MISUSE]. Это не считается нарушением совместимости, поскольку любое приложение, которое когда-либо получает ошибку SQLITE_MISUSE,* является неработоспособным по определению. Параметр времени компиляции [SQLITE_OMIT_AUTORESET] * можно использовать для восстановления устаревшего поведения. * * Предупреждение о глупом интерфейсе: в устаревшем интерфейсе sqlite3_step() * API  всегда возвращает общий error code [SQLITE_ERROR] после любой * ошибки, кроме [SQLITE_BUSY] и [SQLITE_MISUSE]. Вы должны вызвать * [sqlite3_reset()] или [sqlite3_finalize()], чтобы найти один из * конкретных [error code], который лучше описывает ошибку. * Мы признаем, что это глупый дизайн. Проблема решена* с интерфейсом "v2". Если вы подготовите все операторы SQL * с использованием [sqlite3_prepare_v3()] или [sqlite3_prepare_v2()] * или [sqlite3_prepare16_v2()] или [sqlite3_prepare16_v3()] вместо * устаревших интерфейсов [sqlite3_prepare()] и [sqlite3_prepare16()], * тогда более конкретные [error code] возвращаются непосредственно * function sqlite3_step(). Рекомендуется использовать интерфейсы "vX".

* Это реализация sqlite3_step() верхнего уровня.  Позвонить
* sqlite3Step() для выполнения большей части работы.  Если возникает ошибка схемы,
* вызовите sqlite3Reprepare() и повторите попытку.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_step`](../db.lm2#L29367):**

```lm2
db\sql\sqlite3\step(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:94219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94219) · [sqlite3.h:5279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5279) · [sqlite3.h:5361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5361) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_5dff6ca0edcdafbe"></a>
## `sqlite3_stmt_busy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_stmt_busy ( sqlite3_stmt * )
```

* CAPI3REF: определить, был ли сброшен подготовленный оператор * METHOD: sqlite3_stmt * * ^Интерфейс sqlite3_stmt_busy(S) возвращает true (не ноль), если * [подготовленный оператор] S был выполнен хотя бы один раз с использованием * [sqlite3_step(S)], но ни один из них не был выполнен до завершения (возвращен * [SQLITE_DONE] из [sqlite3_step(S)]) и * не были сброшены с помощью [sqlite3_reset(S)]. ^Интерфейс sqlite3_stmt_busy(S) * возвращает false, если S является pointer NULL. Если S не является * pointer NULL и не является pointer на допустимый object [подготовленный оператор] *, то поведение является неопределенным и, вероятно, нежелательным. * * Этот интерфейс можно использовать в сочетании с [sqlite3_next_stmt()] * для поиска всех подготовленных операторов, связанных с соединением с базой данных, * которые необходимо сбросить. Это можно использовать, * например, в диагностических процедурах для поиска подготовленных * операторов, удерживающих транзакцию открытой.

* Возвращает true, если подготовленный оператор нуждается в сбросе.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_stmt_busy`](../db.lm2#L29377):**

```lm2
db\sql\sqlite3\stmt_busy(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:95424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95424) · [sqlite3.h:4832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4832) · [sqlite3.h:4851](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4851) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_51056f5c6cb36146"></a>
## `sqlite3_stmt_explain`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStmt` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |
| `eMode` | `int` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_stmt_explain ( sqlite3_stmt * pStmt , int eMode )
```

* CAPI3REF: изменение настройки EXPLAIN для подготовленного оператора * METHOD: sqlite3_stmt * * Интерфейс sqlite3_stmt_explain(S,E) изменяет настройку EXPLAIN * для [подготовленного оператора] S. Если E равно нулю, то S становится * обычным подготовленным оператором. Если E — это 1, то S ведет себя так, как если бы * его текст SQL начинался с "[EXPLAIN]". Если E — это 2, то S ведет себя так, как если бы * его текст SQL начинался с "[EXPLAIN QUERY PLAN]". * * Вызов sqlite3_stmt_explain(S,E) может привести к повторной подготовке S. * SQLite пытается избежать повторной подготовки, но повторная подготовка может потребоваться * при первом переходе в режим EXPLAIN или EXPLAIN QUERY PLAN . * * Из-за потенциальной необходимости повторной подготовки вызов * sqlite3_stmt_explain(S,E) завершится неудачно с SQLITE_ERROR, если S невозможно * переподготовить, поскольку он был создан с использованием [sqlite3_prepare()] вместо * более новых интерфейсов [sqlite3_prepare_v2()] или [sqlite3_prepare_v3()] и * поэтому не имеет сохранен текст SQL для повторной подготовки. * * Изменение параметра объяснения для подготовленного оператора * не меняет исходный текст SQL для этого оператора. Следовательно, если текст SQL первоначально * начинался с EXPLAIN или EXPLAIN QUERY PLAN, , но вызывается sqlite3_stmt_explain(S,0) * для преобразования оператора в обычный оператор, ключевые слова EXPLAIN * или EXPLAIN QUERY PLAN  все равно будут появляться в sqlite3_sql(S) * вывод, хотя теперь этот оператор действует как обычный оператор SQL. * * Эта процедура возвращает SQLITE_OK, если режим объяснения * успешно изменен, или error code, если режим объяснения изменить невозможно. * Режим объяснения нельзя изменить, пока оператор активен. * Следовательно, рекомендуется вызывать [sqlite3_reset(S)] * непосредственно перед вызовом sqlite3_stmt_explain(S,E).

* Установите режим объяснения для утверждения.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_stmt_explain`](../db.lm2#L27990):**

```lm2
db\sql\sqlite3\stmt_explain(input_pStmt input_eMode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:95388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95388) · [sqlite3.h:4797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4797) · [sqlite3.h:4830](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4830) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_e478cab2baf1cc8c"></a>
## `sqlite3_stmt_isexplain`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStmt` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_stmt_isexplain ( sqlite3_stmt * pStmt )
```

* CAPI3REF: Запрос настройки EXPLAIN для подготовленного оператора * METHOD: sqlite3_stmt * * ^Интерфейс sqlite3_stmt_isexplain(S) возвращает 1, если * подготовленный оператор S является оператором EXPLAIN, или 2, если * оператор S является оператором EXPLAIN QUERY PLAN. * ^Интерфейс sqlite3_stmt_isexplain(S) возвращает 0, если S является * обычным оператором или pointer NULL.

* Верните 1, если оператор является EXPLAIN, и верните 2, если
* оператор EXPLAIN QUERY PLAN

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_stmt_isexplain`](../db.lm2#L29477):**

```lm2
db\sql\sqlite3\stmt_isexplain(input_pStmt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:95380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95380) · [sqlite3.h:4785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4785) · [sqlite3.h:4795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4795) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_c1ea8e4fa8c2fa9e"></a>
## `sqlite3_stmt_readonly`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStmt` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_stmt_readonly ( sqlite3_stmt * pStmt )
```

* CAPI3REF: Определить, записывает ли оператор SQL базу данных. * METHOD: sqlite3_stmt * * ^Интерфейс sqlite3_stmt_readonly(X) возвращает true (не ноль), если * и только если [подготовленный оператор] X не вносит * прямых изменений в содержимое файла базы данных. * * Обратите внимание, что [определяемые приложением function SQL] или * [виртуальные таблицы] могут косвенно изменить базу данных в качестве побочного эффекта. * ^(Например, если приложение определяет function "eval()", которая * вызывает [sqlite3_exec()], то следующий оператор SQL * изменит файл базы данных посредством побочных эффектов: * * * SELECT eval('DELETE FROM t1') FROM t2; * * * Но поскольку оператор [SELECT] не изменяет файл базы данных * напрямую, sqlite3_stmt_readonly() все равно будет возвращать значение true.)^ * * ^ Операторы управления транзакциями, такие как [BEGIN], [COMMIT], [ROLLBACK], * [SAVEPOINT],  и [RELEASE], заставляют sqlite3_stmt_readonly() возвращать значение true, * поскольку сами операторы на самом деле не модифицируют базу данных, а скорее контролируют время, когда другие операторы * изменят базу данных. ^ Операторы [ATTACH] и [DETACH] также заставляют * sqlite3_stmt_readonly() возвращать true, поскольку, хотя эти операторы * изменяют конфигурацию соединения с базой данных, они не вносят * изменений в содержимое файлов базы данных на диске. * ^Интерфейс sqlite3_stmt_readonly() возвращает true для [BEGIN], поскольку * [BEGIN] просто устанавливает внутренние flag, но команды [BEGIN|BEGIN IMMEDIATE] and * [BEGIN|BEGIN EXCLUSIVE] ] затрагивают базу данных, поэтому * sqlite3_stmt_readonly() возвращает false для этих команд. * * ^Эта процедура возвращает false, если существует вероятность того, что оператор * может изменить файл базы данных. ^Ложный возврат * не гарантирует, что оператор изменит файл базы данных. * ^Например, оператор UPDATE может иметь предложение WHERE, которое * делает его неактивным, но результат sqlite3_stmt_readonly() все равно будет * ложным. ^Аналогично, оператор CREATE TABLE IF not EXISTS является * неактивным, read-only, если таблица уже существует, но * sqlite3_stmt_readonly() по-прежнему возвращает false для такого оператора. * * ^Если подготовленный оператор X представляет собой оператор [EXPLAIN] или [EXPLAIN QUERY PLAN] * , то sqlite3_stmt_readonly(X) возвращает то же значение, что и *, если префикс EXPLAIN или EXPLAIN QUERY PLAN  опущен.

* Возвращает true, если подготовленный оператор гарантированно не изменит
* база данных.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_stmt_readonly`](../db.lm2#L29487):**

```lm2
db\sql\sqlite3\stmt_readonly(input_pStmt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:95372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95372) · [sqlite3.h:4736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4736) · [sqlite3.h:4783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4783) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_c112a505449d3779"></a>
## `sqlite3_stmt_scanstatus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStmt` | `@sqlite3_stmt` | Prepared statement, для которого запрашиваются сведения |
| `idx` | `int` | Index loop для отчёта |
| `iScanStatusOp` | `int` | Запрашиваемые сведения. SQLITE_SCANSTAT_* |
| `pOut` | `@` | Здесь записывается результат |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_stmt_scanstatus ( sqlite3_stmt * pStmt , int idx , int iScanStatusOp , void * pOut )
```

* CAPI3REF: Статус сканирования подготовленных операторов * METHOD: sqlite3_stmt * * Эти интерфейсы возвращают информацию о прогнозируемой и измеренной * производительности для pStmt. Расширенные приложения могут использовать этот * интерфейс для сравнения прогнозируемой и измеренной производительности и * выдавать предупреждения и/или повторно запускать [ANALYZE] в случае обнаружения расхождений. * * Поскольку ожидается, что этот интерфейс будет использоваться редко, он * доступен только в том случае, если SQLite скомпилирован с использованием опции [SQLITE_ENABLE_STMT_SCANSTATUS] * времени компиляции. * * parameter "iScanStatusOp" определяет, какую информацию о состоянии следует возвращать. * "iScanStatusOp" должен быть одним из [parameter состояния сканирования], иначе поведение * этого интерфейса не определено. ^Запрошенное измерение записывается в * переменную, на которую указывает parameter "pOut". * * parameter "flags" необходимо передать mask flag. На данный момент определен только * один flag - [SQLITE_SCANSTAT_COMPLEX]. Если указан SQLITE_SCANSTAT_COMPLEX *, то информация о состоянии доступна для всех элементов * плана запроса, о которых сообщает вывод "[EXPLAIN QUERY PLAN]". Если * SQLITE_SCANSTAT_COMPLEX не указан, то доступны только элементы плана запроса *, соответствующие циклам запроса (элементы "SCAN..." и "SEARCH..." * вывода EXPLAIN QUERY PLAN ). Вызов API * sqlite3_stmt_scanstatus()  эквивалентен вызову * sqlite3_stmt_scanstatus_v2() с обнуленным parameter flags. * * parameter "idx" определяет конкретный элемент запроса, * для которого требуется получить статистику. Элементы запроса нумеруются, начиная с нуля. Значение -1 может * получить статистику для всего запроса. ^Если idx выходит за пределы диапазона * - меньше -1 или больше или равно общему количеству элементов запроса *, используемых для реализации оператора - возвращается ненулевое значение и * переменная, на которую указывает pOut, не изменяется. * * См. также: [sqlite3_stmt_scanstatus_reset()] и столбцы * [nexec и ncycle] [виртуальной таблицы байт-кода].

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_stmt_scanstatus`](../db.lm2#L28190):**

```lm2
db\sql\sqlite3\stmt_scanstatus(input_pStmt input_idx input_iScanStatusOp input_pOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:10788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10788) · [sqlite3.h:10826](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10826) · [sqlite3.c:11150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11150) · [sqlite3.c:11149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11149) · [sqlite3.c:11151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11151) · [sqlite3.c:11148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11148)


<a id="method-capi_be9efe1182b5deca"></a>
## `sqlite3_stmt_scanstatus_reset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |

```c
SQLITE_API void sqlite3_stmt_scanstatus_reset ( sqlite3_stmt * )
```

* CAPI3REF: нулевые счетчики состояния сканирования. * METHOD: sqlite3_stmt * * ^Обнуление всех счетчиков событий, связанных с [sqlite3_stmt_scanstatus()]. * * Этот API доступен только в том случае, если библиотека построена с определенным * символом препроцессора [SQLITE_ENABLE_STMT_SCANSTATUS].

* Обнулить все счетчики, связанные с данными sqlite3_stmt_scanstatus().

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_stmt_scanstatus_reset`](../db.lm2#L29403):**

```lm2
db\sql\sqlite3\stmt_scanstatus_reset(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:95978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95978) · [sqlite3.h:10846](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10846) · [sqlite3.h:10855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10855) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_13d40be35b8d9e79"></a>
## `sqlite3_stmt_scanstatus_v2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStmt` | `@sqlite3_stmt` | Prepared statement, для которого запрашиваются сведения |
| `idx` | `int` | Index loop для отчёта |
| `iScanStatusOp` | `int` | Запрашиваемые сведения. SQLITE_SCANSTAT_* |
| `flags` | `int` | Маска flags, определённых ниже |
| `pOut` | `@` | Здесь записывается результат |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_stmt_scanstatus_v2 ( sqlite3_stmt * pStmt , int idx , int iScanStatusOp , int flags , void * pOut )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_stmt_scanstatus_v2`](../db.lm2#L28170):**

```lm2
db\sql\sqlite3\stmt_scanstatus_v2(input_pStmt input_idx input_iScanStatusOp input_flags input_pOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:10832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10832) · [sqlite3.c:11157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11157) · [sqlite3.c:11156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11156) · [sqlite3.c:11155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11155) · [sqlite3.c:11158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11158) · [sqlite3.c:11154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11154)


<a id="method-capi_07fee3bab546c83b"></a>
## `sqlite3_stmt_status`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |
| `op` | `int` | — |
| `resetFlg` | `int` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_stmt_status ( sqlite3_stmt * , int op , int resetFlg )
```

* CAPI3REF: Статус подготовленного оператора * METHOD: sqlite3_stmt * * ^(Каждый подготовленный оператор поддерживает различные * [счетчики SQLITE_STMTSTATUS], которые измеряют количество * раз, когда он выполнил определенные операции.)^ Эти счетчики могут * использоваться для мониторинга характеристик производительности подготовленных * операторов. Например, если количество шагов таблицы значительно превышает * количество поисков в таблице или строк результатов, это будет указывать * на то, что подготовленный оператор использует полное сканирование таблицы, а не * index. * * ^(Этот интерфейс используется для получения и сброса значений счетчика * из [подготовленного оператора]. Первый argument — это object подготовленного оператора, * который будет запрошен. Второй argument * — это integer код для определенного [SQLITE_STMTSTATUS счетчик] *, который будет запрошен.)^ * ^Возвращается текущее значение запрошенного счетчика. * ^Если resetFlg истинно, то счетчик сбрасывается в ноль после возврата * этого вызова интерфейса. * * См. также: [sqlite3_status()] и [sqlite3_db_status()].

* Возвращает значение счетчика статуса для подготовленного оператора.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_stmt_status`](../db.lm2#L28152):**

```lm2
db\sql\sqlite3\stmt_status(input_arg1 input_op input_resetFlg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:95456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95456) · [sqlite3.h:9300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9300) · [sqlite3.h:9324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9324) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_ad943f5f079f01b0"></a>
## `sqlite3_str_append`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_str` | — |
| `zIn` | `const_char_ptr` | — |
| `N` | `int` | — |

```c
SQLITE_API void sqlite3_str_append ( sqlite3_str * , const char * zIn , int N )
```

* Добавить N byte текста из z в object StrAccum. При необходимости увеличьте * размер memory allocation для StrAccum.

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_str_append`](../db.lm2#L28330):**

```lm2
db\sql\sqlite3\str_append(input_arg1 input_zIn input_N)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:34025](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L34025) · [sqlite3.h:8968](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8968)


<a id="method-capi_1dc886e4920d8459"></a>
## `sqlite3_str_appendall`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_str` | — |
| `zIn` | `const_char_ptr` | — |

```c
SQLITE_API void sqlite3_str_appendall ( sqlite3_str * , const char * zIn )
```

* Добавить полный текст string с нулевым завершением z[] к string p.

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_str_appendall`](../db.lm2#L28315):**

```lm2
db\sql\sqlite3\str_appendall(input_arg1 input_zIn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:34057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L34057) · [sqlite3.h:8969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8969)


<a id="method-capi_9cd9a5b19e181814"></a>
## `sqlite3_str_appendchar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_str` | — |
| `N` | `int` | — |
| `C` | `char` | — |

```c
SQLITE_API void sqlite3_str_appendchar ( sqlite3_str * , int N , char C )
```

* Добавить N копий символа c в заданный строковый buffer.

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_str_appendchar`](../db.lm2#L28369):**

```lm2
db\sql\sqlite3\str_appendchar(input_arg1 input_N input_C)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:33990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L33990) · [sqlite3.h:8970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8970)


<a id="method-capi_06b177fcd89cf251"></a>
## `sqlite3_str_appendf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_str` | — |
| `zFormat` | `const_char_ptr` | — |
| `varargs` | `[]lmx` | — |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

```c
SQLITE_API void sqlite3_str_appendf ( sqlite3_str * , const char * zFormat , ... )
```

* CAPI3REF: добавление содержимого в динамическую string * METHOD: sqlite3_str * * Эти интерфейсы добавляют или удаляют содержимое object sqlite3_str, * ранее полученного из [sqlite3_str_new()]. * * ^Интерфейсы [sqlite3_str_appendf(X,F,...)] и * [sqlite3_str_vappendf(X,F,V)] используют [встроенную функцию printf] * SQLite для добавления форматированного текста в конец * [sqlite3_str] object X. * * ^method [sqlite3_str_append(X,S,N)] добавляет ровно N byte из string S * в конец object [sqlite3_str] X. N должно быть неотрицательным. * S должен содержать не менее N ненулевых byte содержимого. Чтобы добавить * string с нулевым завершением целиком, используйте вместо этого method [sqlite3_str_appendall()] *. * * ^method [sqlite3_str_appendall(X,S)] добавляет полное содержимое * string S с нулевым завершением в конец object [sqlite3_str] X. * * ^method [sqlite3_str_appendchar(X,N,C)] добавляет N копий * однобайтового символа C в конец object [sqlite3_str] X. * ^Этот method можно использовать, например, для добавления отступов пробелов. * * ^method [sqlite3_str_reset(X)] сбрасывает строящуюся string * внутри object [sqlite3_str] X до нулевого byte в длине. * * ^method [sqlite3_str_truncate(X,N)] изменяет длину создаваемой * string на N byte или меньше. Эта процедура неактивна, если * N отрицательно или если размер string уже равен N byte или меньше. * * Эти method не возвращают код результата. ^Если возникает ошибка, этот факт * записывается в object [sqlite3_str] и может быть восстановлен * последующим вызовом [sqlite3_str_errcode(X)].

**Нативный результат:** `void`.

**Форма вызова `sqlite3_str_appendf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [sqlite3.h:8930](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8930) · [sqlite3.h:8966](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8966)


<a id="method-capi_64b99ade2e223050"></a>
## `sqlite3_str_errcode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_str` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_str_errcode ( sqlite3_str * )
```

* CAPI3REF: Статус динамической string * METHOD: sqlite3_str * * Эти интерфейсы возвращают текущий статус object [sqlite3_str]. * * ^Если при построении динамической string * в sqlite3_str X возникли какие-либо ошибки, то method [sqlite3_str_errcode(X)] вернет * соответствующий error code. ^method [sqlite3_str_errcode(X)] возвращает * [SQLITE_NOMEM] после любой ошибки нехватки memory, или * [SQLITE_TOOBIG], если размер динамической string превышает * [SQLITE_MAX_LENGTH], или [SQLITE_OK], если ошибок не было. * * ^method [sqlite3_str_length(X)] возвращает текущую длину в byte * динамической string, создаваемой в object [sqlite3_str] X. * ^Длина, возвращаемая [sqlite3_str_length(X)], не включает * byte с нулевым завершением. * * ^method [sqlite3_str_value(X)] возвращает pointer на текущее * содержимое создаваемой динамической string в X. Значение *, возвращаемое [sqlite3_str_value(X)], управляется object sqlite3_str X * и может быть освобождено или изменено любым последующим method в том же * [sqlite3_str] object. Приложения не должны использовать pointer, возвращаемый * [sqlite3_str_value(X)] после любого последующего вызова method для того же * object. ^Приложения могут изменять содержимое string, возвращаемой * функцией [sqlite3_str_value(X)] при условии, что они не записывают никакие byte * за пределами диапазона от 0 до [sqlite3_str_length(X)] и не читают и * не записывают ни одного byte после любого последующего вызова method sqlite3_str.

Возвращает любой error code, связанный с p

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_str_errcode`](../db.lm2#L29514):**

```lm2
db\sql\sqlite3\str_errcode(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:34106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L34106) · [sqlite3.h:8974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8974) · [sqlite3.h:9003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9003)


<a id="method-capi_dbb08f54fc5762e7"></a>
## `sqlite3_str_finish`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_str` | — |

**Тип результата LMX:** `@char`.

```c
SQLITE_API char * sqlite3_str_finish ( sqlite3_str * )
```

* CAPI3REF: Завершение динамической string * DESTRUCTOR: sqlite3_str * * ^Интерфейс [sqlite3_str_finish(X)] уничтожает object sqlite3_str X * и возвращает pointer на buffer memory, полученный из [sqlite3_malloc64()] *, который содержит построенную string. Вызывающее приложение должно * передать возвращаемое значение в [sqlite3_free()], чтобы избежать утечки memory. * ^Интерфейс [sqlite3_str_finish(X)] может вернуть pointer NULL, если при построении string * были обнаружены какие-либо ошибки. ^Интерфейс * [sqlite3_str_finish(X)] также может возвращать pointer NULL, если длина string * в object [sqlite3_str] X равна нулю. * * ^Интерфейс [sqlite3_str_free(X)] уничтожает как object sqlite3_str * X, так и содержащееся в нем строковое содержимое. Вызов sqlite3_str_free(X) * эквивалентен вызову [sqlite3_free](sqlite3_str_finish(X)).

Завершите string, созданную с помощью sqlite3_str_new().

**Нативный результат:** `char *`.

**Форма вызова [`sqlite3_str_finish`](../db.lm2#L29533):**

```lm2
db\sql\sqlite3\str_finish(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:34093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L34093) · [sqlite3.h:8876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8876) · [sqlite3.h:8893](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8893)


<a id="method-capi_67e7d477d35c9e83"></a>
## `sqlite3_str_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_str` | — |

```c
SQLITE_API void sqlite3_str_free ( sqlite3_str * )
```

* Уничтожить динамически выделяемый object sqlite3_str и все * его содержимое за один вызов.

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_str_free`](../db.lm2#L29548):**

```lm2
db\sql\sqlite3\str_free(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:34146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L34146) · [sqlite3.h:8894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8894)


<a id="method-capi_3608b178d2c569a1"></a>
## `sqlite3_str_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_str` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_str_length ( sqlite3_str * )
```

Вернуть текущую длину p в byte

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_str_length`](../db.lm2#L29520):**

```lm2
db\sql\sqlite3\str_length(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:34111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L34111) · [sqlite3.h:9004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9004)


<a id="method-capi_7f65c1ee63409164"></a>
## `sqlite3_str_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |

**Тип результата LMX:** `@sqlite3_str`.

```c
SQLITE_API sqlite3_str * sqlite3_str_new ( sqlite3 * )
```

* CAPI3REF: Создание нового object динамической string * CONSTRUCTOR: sqlite3_str * * ^Интерфейс [sqlite3_str_new(D)] выделяет и инициализирует * новый object [sqlite3_str]. Чтобы избежать утечек memory, object, возвращаемый * [sqlite3_str_new()], должен быть освобожден последующим вызовом * [sqlite3_str_finish(X)]. * * ^Интерфейс [sqlite3_str_new(D)] всегда возвращает pointer на * действительный object [sqlite3_str], хотя в случае ошибки нехватки memory * возвращаемый object может быть специальным синглтоном, который * молча отклоняет новый текст, всегда возвращает SQLITE_NOMEM из * [sqlite3_str_errcode()], всегда возвращает 0 для * [sqlite3_str_length()] и всегда возвращать NULL из * [sqlite3_str_finish(X)]. Всегда безопасно использовать значение *, возвращаемое [sqlite3_str_new(D)] в качестве parameter sqlite3_str * для любого другого method [sqlite3_str]. * * parameter D для [sqlite3_str_new(D)] может быть NULL. Если parameter * D в [sqlite3_str_new(D)] не равен NULL, то максимальная * длина string, содержащейся в object [sqlite3_str], будет * равна значению, установленному для [sqlite3_limit](D,[SQLITE_LIMIT_LENGTH]) вместо * для [SQLITE_MAX_LENGTH].

Выделить и инициализировать новый object динамической string

**Нативный результат:** `sqlite3_str *`.

**Форма вызова [`sqlite3_str_new`](../db.lm2#L28941):**

```lm2
db\sql\sqlite3\str_new(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:34181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L34181) · [sqlite3.h:8849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8849) · [sqlite3.h:8874](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8874) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_cde1da168cb4febf"></a>
## `sqlite3_str_reset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_str` | — |

```c
SQLITE_API void sqlite3_str_reset ( sqlite3_str * )
```

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_str_reset`](../db.lm2#L29553):**

```lm2
db\sql\sqlite3\str_reset(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:8971](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8971)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ee1d2526dd9feec2"></a>
## `sqlite3_str_truncate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_str` | — |
| `N` | `int` | — |

```c
SQLITE_API void sqlite3_str_truncate ( sqlite3_str * , int N )
```

Усеките текст string, чтобы его размер не превышал N byte.

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_str_truncate`](../db.lm2#L28355):**

```lm2
db\sql\sqlite3\str_truncate(input_arg1 input_N)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:34116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L34116) · [sqlite3.h:8972](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8972)


<a id="method-capi_cb53f788c683bfe2"></a>
## `sqlite3_str_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_str` | — |

**Тип результата LMX:** `@char`.

```c
SQLITE_API char * sqlite3_str_value ( sqlite3_str * )
```

Вернуть текущее значение для p

**Нативный результат:** `char *`.

**Форма вызова [`sqlite3_str_value`](../db.lm2#L29539):**

```lm2
db\sql\sqlite3\str_value(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:34124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L34124) · [sqlite3.h:9005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9005)


<a id="method-capi_641e25bec56e7658"></a>
## `sqlite3_str_vappendf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_str` | Здесь накапливаются результаты |
| `zFormat` | `const_char_ptr` | Format string |
| `arg3` | `va_list` | Аргументы |

```c
SQLITE_API void sqlite3_str_vappendf ( sqlite3_str * , const char * zFormat , va_list )
```

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_str_vappendf`](../db.lm2#L28343):**

```lm2
db\sql\sqlite3\str_vappendf(input_arg1 input_zFormat input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:8967](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8967) · [sqlite3.c:32938](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L32938) · [sqlite3.c:32940](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L32940) · [sqlite3.c:32939](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L32939)


<a id="method-capi_20ad0f89442680c7"></a>
## `sqlite3_strglob`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zGlob` | `const_char_ptr` | — |
| `zStr` | `const_char_ptr` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_strglob ( const char * zGlob , const char * zStr )
```

* CAPI3REF: подстановка string.

* ^Интерфейс [sqlite3_strglob(P,X)] возвращает ноль тогда и только тогда, когда
* string X соответствует шаблону [GLOB] P.
* ^Определение сопоставления с образцом [GLOB], используемое в
* [sqlite3_strglob(P,X)] аналогичен operator "X GLOB P" в
* Диалект SQL, понятный SQLite.  ^function [sqlite3_strglob(P,X)]
* чувствителен к регистру.
*
* Обратите внимание, что эта процедура возвращает ноль при совпадении и ненулевое значение, если string
* не совпадают, то же самое, что [sqlite3_stricmp()] и [sqlite3_strnicmp()].
*
* См. также: [sqlite3_strlike()].

* Интерфейс sqlite3_strglob().  Верните 0 при совпадении (например, strcmp()) и
* ненулевое значение, если совпадений нет.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_strglob`](../db.lm2#L24754):**

```lm2
db\sql\sqlite3\strglob(input_zGlob input_zStr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:135134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L135134) · [sqlite3.h:9980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9980) · [sqlite3.h:9995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9995)


<a id="method-capi_3e40f2f0ada8ddf6"></a>
## `sqlite3_stricmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const_char_ptr` | — |
| `arg2` | `const_char_ptr` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_stricmp ( const char * , const char * )
```

* CAPI3REF: сравнение string * * ^API [sqlite3_stricmp()] и [sqlite3_strnicmp()] позволяют приложениям * и расширениям сравнивать содержимое двух buffer, содержащих string UTF-8 * , независимо от регистра, используя то же определение "case * independence", которое SQLite использует внутри себя при сравнении. идентификаторы.

* В некоторых системах есть функция stricmp().  У других есть strcasecmp().  Потому что
* последовательности нет, определим свою.
*
* реализация-OF: R-30243-02494 The sqlite3_stricmp() и
* API-интерфейсы sqlite3_strnicmp() позволяют сравнивать приложения и расширения.
* содержимое двух buffer, содержащих string UTF-8  в
* регистронезависимая мода, используя то же определение «регистра»
* независимость», которую SQLite использует внутри себя при сравнении идентификаторов.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_stricmp`](../db.lm2#L24703):**

```lm2
db\sql\sqlite3\stricmp(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:37240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L37240) · [sqlite3.h:9969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9969) · [sqlite3.h:9977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9977)


<a id="method-capi_ea04d06b8b29dfa3"></a>
## `sqlite3_strlike`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zGlob` | `const_char_ptr` | — |
| `zStr` | `const_char_ptr` | — |
| `cEsc` | `uint` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_strlike ( const char * zGlob , const char * zStr , unsigned int cEsc )
```

* CAPI3REF: соответствие string LIKE.

* ^Интерфейс [sqlite3_strlike(P,X,E)] возвращает ноль тогда и только тогда, когда
* string X соответствует шаблону [LIKE] P с escape-символом E.
* ^Определение сопоставления с образцом [LIKE], используемое в
* [sqlite3_strlike(P,X,E)] то же, что и для "X LIKE P ESCAPE E".
* operator на диалекте SQL, понятном SQLite.  ^ Для "X LIKE P" без
* в предложении ESCAPE установите для parameter E [sqlite3_strlike(P,X,E)] значение 0.
* ^Как и в случае с operator LIKE, function [sqlite3_strlike(P,X,E)] является регистром.
* нечувствительно — совпадают эквивалентные символы верхнего и нижнего регистра ASCII.
* друг друга.
*
* ^Однако function [sqlite3_strlike(P,X,E)] соответствует символам Юникода.
* только символы ASCII складываются в регистр.
*
* Обратите внимание, что эта процедура возвращает ноль при совпадении и ненулевое значение, если string
* не совпадают, то же самое, что [sqlite3_stricmp()] и [sqlite3_strnicmp()].
*
* См. также: [sqlite3_strglob()].

* Интерфейс sqlite3_strlike().  Верните 0 при совпадении и ненулевом значении для
* промах - типа strcmp().

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_strlike`](../db.lm2#L24973):**

```lm2
db\sql\sqlite3\strlike(input_zGlob input_zStr input_cEsc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:135148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L135148) · [sqlite3.h:9997](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9997) · [sqlite3.h:10018](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10018)


<a id="method-capi_2841b43ff93c2bf7"></a>
## `sqlite3_strnicmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const_char_ptr` | — |
| `arg2` | `const_char_ptr` | — |
| `arg3` | `int` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_strnicmp ( const char * , const char * , int )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_strnicmp`](../db.lm2#L24958):**

```lm2
db\sql\sqlite3\strnicmp(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:9978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9978)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_be40c48c9e581b5c"></a>
## `sqlite3_system_errno`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_system_errno ( sqlite3 * )
```

* CAPI3REF: код системной ошибки низкого уровня * METHOD: sqlite3 * * ^Попытка вернуть error code базовой операционной системы или номер ошибки, * которая вызвала самую последнюю ошибку ввода-вывода или не удалось открыть файл. * return value зависит от OS. Например, в системах unix, после того как * [sqlite3_open_v2()] возвращает [SQLITE_CANTOPEN], этот интерфейс можно * вызвать, чтобы вернуть базовый "errno", вызвавший проблему, * например, ENOSPC, EAUTH, EISDIR,  и т. д.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_system_errno`](../db.lm2#L28895):**

```lm2
db\sql\sqlite3\system_errno(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:11007](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11007) · [sqlite3.h:11018](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11018) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_a6263351cbaf2f47"></a>
## `sqlite3_table_column_metadata`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | Handle connection |
| `zDbName` | `const_char_ptr` | Имя database или NULL |
| `zTableName` | `const_char_ptr` | Имя table |
| `zColumnName` | `const_char_ptr` | Имя column |
| `pzDataType` | `const_char_ptr_ptr` | OUTPUT: объявленный data type |
| `pzCollSeq` | `const_char_ptr_ptr` | OUTPUT: имя collation sequence |
| `pNotNull` | `@int` | OUTPUT: True, если существует constraint NOT NULL |
| `pPrimaryKey` | `@int` | OUTPUT: True, если column входит в PK |
| `pAutoinc` | `@int` | OUTPUT: True, если column является auto-increment |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_table_column_metadata ( sqlite3 * db , const char * zDbName , const char * zTableName , const char * zColumnName , char const * * pzDataType , char const * * pzCollSeq , int * pNotNull , int * pPrimaryKey , int * pAutoinc )
```

* CAPI3REF: Извлечение метаданных о столбце таблицы * METHOD: sqlite3 * * ^(Процедура sqlite3_table_column_metadata(X,D,T,C,....) возвращает * информацию о столбце C таблицы T в базе данных D * в [подключение к базе данных] X.)^ ^Интерфейс sqlite3_table_column_metadata() * возвращает SQLITE_OK и заполняет pointer, отличные от NULL, в * последних пяти argument соответствующими значениями, если указанный * столбец существует. ^Интерфейс sqlite3_table_column_metadata() возвращает * SQLITE_ERROR, если указанный столбец не существует. * ^Если parameter имя_столбца function sqlite3_table_column_metadata() является pointer * NULL, то эта процедура просто проверяет существование * таблицы и возвращает SQLITE_OK, если таблица существует, и SQLITE_ERROR, если * нет. Если parameter имени таблицы T при вызове * sqlite3_table_column_metadata(X,D,T,C,...) равен NULL, то результатом будет * неопределенное поведение. * * ^Столбец идентифицируется вторым, третьим и четвертым parameter * этой function. ^(Второй parameter — это либо имя базы данных * (т. е. "main", "temp",  или присоединенная база данных), содержащей указанную * таблицу, либо NULL.)^ ^Если это NULL, то во всех подключенных базах данных выполняется поиск * таблицы с использованием того же алгоритма, который используется ядром базы данных для * разрешения неполных ссылок на таблицы. * * ^Третий и четвертый parameter этой function — это имя таблицы и * столбца нужного столбца соответственно. * * ^Метаданные возвращаются путем записи в ячейки memory, переданные в качестве 5-го * и последующих parameter этой function. ^Любой из этих argument может быть * NULL, и в этом случае соответствующий элемент метаданных опускается. * * ^( * <table border="1"> * <tr><th> parameter <th> type вывода <th> Описание * * <tr><td> 5th <td> const char* <td> datatype * <tr><td> 6th <td> const char* <td> Имя последовательности сопоставления по умолчанию * <tr><td> 7th <td> int <td> True, если столбец имеет ограничение not NULL * <tr><td> 8th <td> int <td> True, если столбец является частью PRIMARY KEY * <tr><td> 9th <td> int <td> True, если столбец равен [AUTOINCREMENT] * </table> * )^ * * ^memory, на которую указывают pointer символов, возвращаемые для type объявления * и последовательности сопоставления, действительна до следующего * вызов любой function SQLite API. * * ^Если указанная таблица на самом деле является представлением, возвращается [error code]. * * ^Если указанный столбец — "rowid", "oid" или "_rowid_", а таблица * не является [WITHOUT ROWID] table и * [INTEGER PRIMARY KEY] column был явно объявлен, то выходные * parameter устанавливаются для явно объявленного столбца. ^(Если столбец * [INTEGER PRIMARY KEY] ] отсутствует, то выходные данные * для [rowid] устанавливаются следующим образом: * * * datatype: "INTEGER" * последовательность сопоставления: "BINARY" * ненулевое значение: 0 * первичный ключ: 1 * автоматическое увеличение: 0 * )^ * * ^Эта function заставляет все схемы базы данных считываться с диска и * анализироваться, если это еще не было сделано, и возвращает ошибку, если * обнаружены какие-либо ошибки при загрузке схемы.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_table_column_metadata`](../db.lm2#L25831):**

```lm2
db\sql\sqlite3\table_column_metadata(input_db input_zDbName input_zTableName input_zColumnName input_pzDataType input_pzCollSeq input_pNotNull input_pPrimaryKey input_pAutoinc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:7498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7498) · [sqlite3.h:7567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7567) · [sqlite3.c:7889](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L7889) · [sqlite3.c:7897](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L7897) · [sqlite3.c:7895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L7895) · [sqlite3.c:7896](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L7896) · [sqlite3.c:7894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L7894) · [sqlite3.c:7893](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L7893) · [sqlite3.c:7892](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L7892) · [sqlite3.c:7890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L7890) · [sqlite3.c:7891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L7891)


<a id="method-capi_3621e8f42a778bb4"></a>
## `sqlite3_test_control`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `op` | `int` | — |
| `varargs` | `[]lmx` | — |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_test_control ( int op , ... )
```

* CAPI3REF: Интерфейс тестирования * * ^Интерфейс sqlite3_test_control() используется для считывания внутреннего * состояния SQLite и внесения ошибок в SQLite для * целей тестирования. ^Первый parameter — это код операции, определяющий * количество, значение и действие всех последующих parameter. * * Этот интерфейс не предназначен для использования приложениями. Он существует исключительно * для проверки корректности работы библиотеки SQLite. В зависимости * от того, как скомпилирована библиотека SQLite, этот интерфейс может отсутствовать. * * Детали кодов операций, их значения, принимаемые ими parameter и то, что они делают, могут быть изменены без предварительного уведомления. * В отличие от большей части SQLite API, эта function не гарантирует * постоянную работу от одной версии к другой.

**Нативный результат:** `int`.

**Форма вызова `sqlite3_test_control`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [sqlite3.h:8711](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8711) · [sqlite3.h:8728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8728)


<a id="method-capi_7e5d7b46288fb594"></a>
## `sqlite3_thread_cleanup`

### Аргументы

Без аргументов.

```c
SQLITE_API SQLITE_DEPRECATED void sqlite3_thread_cleanup ( void )
```

* Это удобная процедура, которая гарантирует, что все данные, * специфичные для этого thread, будут освобождены. * * SQLite больше не использует данные, специфичные для thread, поэтому эта процедура теперь * неактивна. Он сохранен для исторической совместимости.

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_thread_cleanup`](../db.lm2#L28701):**

```lm2
db\sql\sqlite3\thread_cleanup()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sqlite3.c:192416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192416) · [sqlite3.h:6056](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6056)


<a id="method-capi_a59156859c2773f6"></a>
## `sqlite3_threadsafe`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_threadsafe ( void )
```

* CAPI3REF: проверка, является ли библиотека thread-safe * * ^function sqlite3_threadsafe() возвращает ноль тогда и только тогда, когда * SQLite был скомпилирован с кодом mutex, опущенным из-за * [SQLITE_THREADSAFE] параметра времени компиляции, установленного в 0. * * SQLite можно скомпилировать как с mutex, так и без них. Если * макрос препроцессора C [SQLITE_THREADSAFE] равен 1 или 2, mutex * включены и SQLite является thread-safe. Если макрос * [SQLITE_THREADSAFE] равен 0, * mutex опускаются. Без mutex небезопасно * использовать SQLite одновременно из более чем одного thread. * * Включение mutex приводит к измеримому снижению производительности. * Поэтому, если скорость имеет первостепенное значение, имеет смысл отключить * mutex. Но для максимальной безопасности следует включить mutex. * ^По умолчанию mutex включены. * * Этот интерфейс может использоваться приложением, чтобы убедиться, что * версия SQLite, с которой оно ссылается, была скомпилирована с * желаемыми настройками макроса [SQLITE_THREADSAFE]. * * Этот интерфейс сообщает только о настройке mutex * во время компиляции flag [SQLITE_THREADSAFE]. Если SQLite скомпилирован с * SQLITE_THREADSAFE=1 or =2, то mutex включены по умолчанию, но * могут быть полностью или частично отключены с помощью вызова [sqlite3_config()] * с помощью глаголов [SQLITE_CONFIG_SINGLETHREAD], [SQLITE_CONFIG_MULTITHREAD], * or [SQLITE_CONFIG_SERIALIZED]. ^(return value function * sqlite3_threadsafe() показывает только настройку * thread-safe во время компиляции, а не какие-либо изменения этой настройки во время выполнения, сделанные * sqlite3_config(). Другими словами, return value из sqlite3_threadsafe() * не изменяется при вызовах sqlite3_config().)^ * * Дополнительную информацию см. в документации по режиму потоковой обработки.

реализация-OF: R-20790-14025 function sqlite3_threadsafe() возвращает результат.
* ноль тогда и только тогда, когда SQLite был скомпилирован с кодом мьютекса, опущенным по причине
* для параметра времени компиляции SQLITE_THREADSAFE установлено значение 0.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_threadsafe`](../db.lm2#L28672):**

```lm2
db\sql\sqlite3\threadsafe()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sqlite3.c:188464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L188464) · [sqlite3.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L223) · [sqlite3.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L259)


<a id="method-capi_0b410960c3b003dc"></a>
## `sqlite3_total_changes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_total_changes ( sqlite3 * )
```

* CAPI3REF: Общее количество измененных строк * METHOD: sqlite3 * * ^Эти function возвращают общее количество строк, вставленных, измененных или * удаленных всеми операторами [INSERT], [UPDATE] or [DELETE], завершенными * с момента открытия соединения с базой данных, включая те, которые * выполняются как часть триггерных программ. Эти две function идентичны, за исключением type * return value и того, что если количество строк, * измененных соединением, превышает максимальное значение, поддерживаемое type "int", то * return value sqlite3_total_changes() не определено. ^Выполнение * любого другого type оператора SQL не влияет на значение, возвращаемое * sqlite3_total_changes(). * * ^Изменения, внесенные в рамках [действий внешнего ключа], * включаются в подсчет, а изменения, внесенные в рамках разрешения ограничения REPLACE, * нет. ^Изменения представления, перехваченные триггерами INSTEAD OF *, не учитываются. * * Интерфейс [sqlite3_total_changes(D)] сообщает только количество * строк, которые были изменены из-за выполнения оператора SQL для соединения * с базой данных D. Любые изменения, сделанные другими соединениями с базой данных, игнорируются. * Чтобы обнаружить изменения в файле базы данных из * других подключений к базе данных, используйте команду [PRAGMA data_version] ] или * [SQLITE_FCNTL_DATA_VERSION] [управление файлами]. * * Если отдельный thread вносит изменения в то же соединение с базой данных * во время работы [sqlite3_total_changes()], то return value * будет непредсказуемым и бессмысленным. * * См. также: * <ul> * <li>  интерфейс [sqlite3_changes()] * <li> [прагма count_changes] * <li> function [changes() SQL] * <li> [data_version] pragma] * <li> [SQLITE_FCNTL_DATA_VERSION] [управление файлами] * </ul>

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_total_changes`](../db.lm2#L28905):**

```lm2
db\sql\sqlite3\total_changes(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:2873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2873) · [sqlite3.h:2912](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2912) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_5057742a6b982903"></a>
## `sqlite3_total_changes64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |

**Тип результата LMX:** `sqlite3_int64`.

```c
SQLITE_API sqlite3_int64 sqlite3_total_changes64 ( sqlite3 * )
```

* Возвращает количество изменений с момента открытия handle базы данных.

**Нативный результат:** `sqlite3_int64`.

**Форма вызова [`sqlite3_total_changes64`](../db.lm2#L28969):**

```lm2
db\sql\sqlite3\total_changes64(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:189534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L189534) · [sqlite3.h:2913](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2913) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_2f75708a205ba65e"></a>
## `sqlite3_trace`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |
| `xTrace` | `sqlite3_trace_xTrace_callback` | — |
| `arg3` | `@` | — |

**Тип результата LMX:** `@`.

```c
SQLITE_API SQLITE_DEPRECATED void * sqlite3_trace ( sqlite3 * , void ( * xTrace ) ( void * , const char * ) , void * )
```

* CAPI3REF: Устаревшие function трассировки и профилирования * устарели * * Эти процедуры устарели. Используйте интерфейс [sqlite3_trace_v2()] * вместо описанных здесь процедур. * * Эти процедуры регистрируют callback, которые можно использовать для * отслеживания и профилирования выполнения операторов SQL. * * ^callback, зарегистрированная sqlite3_trace(), вызывается * в разное время, когда оператор SQL запускается с помощью [sqlite3_step()]. * ^callback sqlite3_trace() вызывается с помощью UTF-8 рендеринга текста * SQL, когда оператор впервые начинает выполняться. * ^(Дополнительные callback sqlite3_trace() могут выполняться * при входе в каждую запускаемую подпрограмму. callback для триггеров * содержат комментарий UTF-8 SQL , идентифицирующий триггер.)^ * * Опция времени компиляции [SQLITE_TRACE_SIZE_LIMIT] может использоваться для ограничения * длины расширения [связанного parameter] в выходных данных sqlite3_trace(). * * ^callback, зарегистрированная sqlite3_profile(), вызывается * по завершении каждого оператора SQL. ^callback профиля содержит * исходный текст оператора и оценку времени на настенных часах * того, сколько времени потребовалось для выполнения этого оператора. ^Время callback профиля * измеряется в наносекундах, однако текущая реализация * поддерживает только миллисекундное разрешение, поэтому шесть младших * цифр времени не имеют смысла. Будущие версии SQLite * могут обеспечить более высокое разрешение callback профилировщика. Вызов * либо [sqlite3_trace()] или [sqlite3_trace_v2()] отменит * callback профиля.

* Зарегистрируйте function трассировки.  pArg из ранее зарегистрированной трассировки.
* возвращается.
*
* function трассировки NULL означает, что трассировка не выполняется.  Не-NULL
* трассировка — это pointer на function, которая вызывается в начале каждого
* Заявление SQL.

**Нативный результат:** `void *`.

**Форма вызова [`sqlite3_trace`](../db.lm2#L27595):**

```lm2
db\sql\sqlite3\trace(input_arg1 input_xTrace input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:190633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190633) · [sqlite3.h:3577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3577) · [sqlite3.h:3609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3609) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_81c77d997f16dfd1"></a>
## `sqlite3_trace_v2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Отслеживать этот connection |
| `uMask` | `uint` | Маска отслеживаемых events |
| `xCallback` | `sqlite3_trace_v2_xCallback_callback` | Вызываемый callback |
| `pCtx` | `@` | Context |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_trace_v2 ( sqlite3 * , unsigned uMask , int ( * xCallback ) ( unsigned , void * , void * , void * ) , void * pCtx )
```

* CAPI3REF: SQL Trace Hook * METHOD: sqlite3 * * ^Интерфейс sqlite3_trace_v2(D,M,X,P) регистрирует callback трассировки * function X для [соединения с базой данных] D, используя mask свойства M * и pointer context P. ^Если callback X равен * NULL или mask M равна нулю, тогда отслеживание отключено. argument * M должен представлять собой побитовую комбинацию * нуля или более констант [SQLITE_TRACE] в формате OR. * * ^Каждый вызов sqlite3_trace(D,X,P) или sqlite3_trace_v2(D,M,X,P) * переопределяет (отменяет) все предыдущие вызовы sqlite3_trace(D,X,P) или * sqlite3_trace_v2(D,M,X,P) для [соединения с базой данных] D. Каждое * соединение с базой данных может иметь наиболее один callback трассировки. * * ^callback X вызывается всякий раз, когда происходит любое из событий, * идентифицируемых mask M. ^integer значение, возвращаемое callback, в настоящее время * игнорируется, хотя это может измениться в будущих выпусках. Реализации callback * должны возвращать ноль для обеспечения совместимости в будущем. * * ^callback трассировки вызывается с четырьмя argument: callback(T,C,P,X). * ^argument T — это одна из констант [SQLITE_TRACE] *, указывающая, почему был вызван callback. * ^argument C — это копия pointer context. * argument P и X являются pointer, значения которых зависят от T. * * Интерфейс sqlite3_trace_v2() предназначен для замены устаревших * интерфейсов [sqlite3_trace()] и [sqlite3_profile()], оба из которых * устарели.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_trace_v2`](../db.lm2#L28389):**

```lm2
db\sql\sqlite3\trace_v2(input_arg1 input_uMask input_xCallback input_pCtx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:3671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3671) · [sqlite3.h:3702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3702) · [sqlite3.c:190664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190664) · [sqlite3.c:190667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190667) · [sqlite3.c:190665](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190665) · [sqlite3.c:190666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190666)


<a id="method-capi_424b9c201b1e612b"></a>
## `sqlite3_transfer_bindings`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |
| `arg2` | `@sqlite3_stmt` | Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают. |

**Тип результата LMX:** `int`.

```c
SQLITE_API SQLITE_DEPRECATED int sqlite3_transfer_bindings ( sqlite3_stmt * , sqlite3_stmt * )
```

* Устаревший внешний интерфейс. Внутренний/основной код SQLite * должен вызывать sqlite3TransferBindings. * * Неправильно вызывать эту подпрограмму с операторами из * разных подключений к базе данных. Но поскольку это устаревший интерфейс, мы * не будем проверять это условие. * * Если два оператора содержат разное количество привязок, * возвращается SQLITE_ERROR. Ничто другое не может пойти не так, иначе возвращается * SQLITE_OK.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_transfer_bindings`](../db.lm2#L29324):**

```lm2
db\sql\sqlite3\transfer_bindings(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:95332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95332) · [sqlite3.h:6054](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6054) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_bb556cbb09b13990"></a>
## `sqlite3_txn_state`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |
| `zSchema` | `const_char_ptr` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_txn_state ( sqlite3 * , const char * zSchema )
```

* CAPI3REF: определение состояния транзакции базы данных * METHOD: sqlite3 * * ^Интерфейс sqlite3_txn_state(D,S) возвращает текущее * [состояние транзакции] схемы S в соединении с базой данных D. ^Если S равно NULL, * тогда возвращается самое высокое состояние транзакции любой схемы в соединении с базой данных D *. Состояния транзакции (в порядке от низшего к высшему): * <ol> * <li value="0"> SQLITE_TXN_NONE * <li value="1"> SQLITE_TXN_READ * <li value="2"> SQLITE_TXN_WRITE * </ol> * ^Если argument S для sqlite3_txn_state(D,S) не является * именем допустимой схемы, то возвращается -1.

* Возвращает состояние транзакции для одной базы данных или максимум
* состояние транзакции по всем подключенным базам данных, если zSchema имеет значение null.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_txn_state`](../db.lm2#L25743):**

```lm2
db\sql\sqlite3\txn_state(input_arg1 input_zSchema)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:189696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L189696) · [sqlite3.h:7097](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7097) · [sqlite3.h:7113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7113) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_fd4a7633271393c9"></a>
## `sqlite3_unlock_notify`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pBlocked` | `@sqlite3` | Ожидающий connection |
| `xNotify` | `sqlite3_unlock_notify_xNotify_callback` | Вызываемая callback function |
| `pNotifyArg` | `@` | Аргумент, передаваемый xNotify |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_unlock_notify ( sqlite3 * pBlocked , void ( * xNotify ) ( void * * apArg , int nArg ) , void * pNotifyArg )
```

* CAPI3REF: уведомление о разблокировке * METHOD: sqlite3 * * ^При работе в режиме общего cache операция базы данных может завершиться * ошибкой [SQLITE_LOCKED], если необходимые lock общего cache или * отдельные таблицы в общем cache не могут быть получены. См. * [Режим общего cache SQLite] для описания lock общего cache. * ^Этот API может использоваться для регистрации callback, который SQLite будет вызывать *, когда соединение, в данный момент удерживающее требуемую lock, освобождает ее. * ^Этот API доступен только в том случае, если библиотека была скомпилирована с определенным * [SQLITE_ENABLE_UNLOCK_NOTIFY] символом C-препроцессора. * * См. также: [Использование function уведомления о разблокировке SQLite]. * * ^lock общего cache снимаются, когда соединение с базой данных завершает * свою текущую транзакцию, либо фиксируя ее, либо откатывая ее. * * ^Когда соединению (известному как заблокированное соединение) не удается * получить lock общего cache и SQLITE_LOCKED возвращается вызывающему объекту, идентификатор * соединения с базой данных (блокирующего соединения), которое * заблокировало требуемый ресурс, сохраняется внутри системы. ^После того, как * приложение получает ошибку SQLITE_LOCKED, оно может вызвать * method sqlite3_unlock_notify() с handle заблокированного соединения в качестве * первого argument для регистрации callback, который будет вызван * при завершении текущей транзакции блокирующего соединения. ^callback * вызывается из вызова [sqlite3_step] или [sqlite3_close] *, который завершает транзакцию блокирующего соединения. * * ^(Если sqlite3_unlock_notify() вызывается в многопоточном приложении, * существует вероятность того, что блокирующее соединение уже * завершит свою транзакцию к моменту вызова sqlite3_unlock_notify(). * Если это происходит, то указанный callback вызывается немедленно * из вызова sqlite3_unlock_notify().)^ * * ^Если заблокированное соединение пытается получить lock записи в * таблице общего cache, и более чем одно другое соединение в настоящее время удерживает * lock чтения в той же таблице, тогда SQLite произвольно выбирает одно из * других соединений для использования в качестве блокирующего соединения. * * ^(Может быть не более одного callback разблокировки-уведомления, зарегистрированного * заблокированным соединением. Если sqlite3_unlock_notify() вызывается, когда * заблокированное соединение уже имеет зарегистрированный callback разблокировки-уведомления, * тогда новый callback заменяет старый.)^ ^Если sqlite3_unlock_notify() вызывается * с pointer NULL в качестве второго argument, тогда любой существующий callback * разблокировки-уведомления является отменен. ^callback * unlock-notify заблокированного соединения также можно отменить, закрыв * заблокированное соединение с помощью [sqlite3_close()]. * * callback разблокировки-уведомления не является реентерабельным. Если приложение вызывает * любые function sqlite3_xxx API  из callback разблокировки-уведомления, * результатом может стать сбой или взаимоблокировка. * * ^Если не обнаружена взаимоблокировка (см. ниже), sqlite3_unlock_notify() всегда * возвращает SQLITE_OK. * * Подробности вызова callback * * Когда зарегистрирован callback разблокировки-уведомления, приложение предоставляет * одиночный pointer void*, который передается callback при его вызове. * Однако signature callback позволяет SQLite * передавать ей array pointer context void*. Первый argument, передаваемый * callback разблокировки-уведомления, представляет собой pointer на array pointer void*, * а второй — количество записей в array. * * Когда транзакция блокирующего соединения завершается, может быть * более одного заблокированного соединения, зарегистрированного для callback разблокировки-уведомления *. ^Если в двух или более таких заблокированных соединениях указана * одна и та же callback, то вместо многократного вызова callback * она вызывается один раз с набором pointer context void*, * заданных заблокированными соединениями, объединенными в array. * Это дает приложению возможность определять приоритетность любых действий, * связанных с набором разблокированных подключений к базе данных. * * Обнаружение тупиковой ситуации * * Предполагая, что после регистрации callback разблокировки-уведомления * база данных ожидает выполнения callback, прежде чем предпринимать * дальнейшие действия (разумное предположение), то использование этого API может * привести к взаимоблокировке приложения. Например, если соединение X ожидает * завершения транзакции соединения Y, и аналогично соединение * Y ожидает транзакции соединения X, то ни одно соединение * не будет продолжено, и система может оставаться в тупике на неопределенный срок. * * Чтобы избежать этого сценария, sqlite3_unlock_notify() выполняет * обнаружение взаимоблокировки. ^Если данный вызов sqlite3_unlock_notify() приведет * систему в состояние взаимоблокировки, то возвращается SQLITE_LOCKED и никакой callback * разблокировки-уведомления не регистрируется. Говорят, что система находится * в состоянии взаимоблокировки, если соединение A зарегистрировалось для callback с уведомлением о разблокировке * при завершении транзакции соединения B, а соединение * B само зарегистрировалось для callback с уведомлением о разблокировке * при завершении транзакции соединения * A. ^Также обнаруживается непрямая взаимоблокировка, поэтому * система также считается заблокированной, если соединение B * зарегистрировано для callback разблокировки-уведомления о завершении транзакции соединения * C, где соединение C ожидает соединения A. ^Допускается любое * количество уровней косвенности. * * Исключение "DROP TABLE" * * Когда вызов [sqlite3_step()] возвращает SQLITE_LOCKED, почти * всегда уместно вызвать sqlite3_unlock_notify(). Однако есть * одно исключение. При выполнении оператора "DROP TABLE" или "DROP INDEX" * SQLite проверяет, есть ли какие-либо выполняемые в данный момент операторы SELECT *, принадлежащие тому же соединению. Если они есть, * возвращается SQLITE_LOCKED. В этом случае "blocking connection" отсутствует, поэтому вызов * sqlite3_unlock_notify() приводит к немедленному * вызову callback разблокировки-уведомления. Если приложение затем повторно попытается выполнить запрос "DROP TABLE" * или "DROP INDEX", результатом может стать бесконечный цикл. * * Одним из способов решения этой проблемы является проверка расширенного error code, * возвращаемого вызовом sqlite3_step(). ^(При наличии блокирующего соединения * расширенный error code устанавливается на SQLITE_LOCKED_SHAREDCACHE. В противном случае, * в специальном случае "DROP TABLE/INDEX", расширенный error code равен * SQLITE_LOCKED.)^

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_unlock_notify`](../db.lm2#L27613):**

```lm2
db\sql\sqlite3\unlock_notify(input_pBlocked input_xNotify input_pNotifyArg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:9847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9847) · [sqlite3.h:9962](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9962) · [sqlite3.c:10284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L10284) · [sqlite3.c:10286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L10286) · [sqlite3.c:10285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L10285)


<a id="method-capi_91317f692dd5b388"></a>
## `sqlite3_update_hook`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |
| `arg2` | `sqlite3_update_hook_arg2_callback` | — |
| `arg3` | `@` | — |

**Тип результата LMX:** `@`.

```c
SQLITE_API void * sqlite3_update_hook ( sqlite3 * , void ( * ) ( void * , int , char const * , char const * , sqlite3_int64 ) , void * )
```

* CAPI3REF: callback для уведомлений об изменении данных * METHOD: sqlite3 * * ^Интерфейс sqlite3_update_hook() регистрирует callback * с [соединением с базой данных], идентифицируемую первым argument *, которая будет вызываться всякий раз, когда строка обновляется, вставляется или удаляется в * [таблицу идентификаторов строк]. * ^Любой callback, установленный предыдущим вызовом этой function * для того же соединения с базой данных, переопределяется. * * ^Второй argument — это pointer на function, которая будет вызываться при * обновлении, вставке или удалении строки в таблице rowid. * ^Хук обновления отключается путем вызова sqlite3_update_hook() * с pointer NULL в качестве второго parameter. * ^Первый argument callback является копией третьего argument * function sqlite3_update_hook(). * ^Второй argument callback — один из [SQLITE_INSERT], [SQLITE_DELETE], * или [SQLITE_UPDATE] в зависимости от операции, вызвавшей * вызов callback. * ^Третий и четвертый argument callback содержат pointer на * базу данных и имя таблицы, содержащей затронутую строку. * ^Последний parameter callback — это [rowid] строки. * ^В случае обновления это [rowid] после обновления. * * ^(Хук обновления не вызывается при * изменении внутренних системных таблиц (т.е. sqlite_sequence).)^ * ^Хук обновления не вызывается при изменении [WITHOUT ROWID] tables. * * ^В текущей реализации перехватчик обновления * не вызывается при удалении конфликтующих строк из-за * [ON CONFLICT | ON CONFLICT REPLACE] clause. ^Кроме того, перехватчик обновления * не вызывается при удалении строк с помощью [оптимизации усечения]. * Исключения, определенные в этом параграфе, могут измениться в будущих * версиях SQLite. * * Вызывается ли перехватчик обновления до или после * соответствующего изменения, в настоящее время не указано и может отличаться * в зависимости от type изменения. Не полагайтесь на порядок вызова * перехватчика в отношении конечного результата операции, которая * запускает перехватчик. * * Реализация перехватчика обновления не должна делать ничего, что могло бы изменить * соединение с базой данных, вызвавшее перехватчик обновления. Любые действия * по изменению соединения с базой данных должны быть отложены до * завершения вызова [sqlite3_step()], который инициировал перехват обновления. * Обратите внимание, что [sqlite3_prepare_v2()] и [sqlite3_step()] изменяют * свои подключения к базе данных в соответствии со значением "modify" в этом параграфе. * * ^function sqlite3_update_hook(D,C,P) * возвращает argument P из предыдущего вызова * в том же [подключении к базе данных] D или NULL для * первого вызова в D. * * См. также интерфейсы [sqlite3_commit_hook()], [sqlite3_rollback_hook()], *  и [sqlite3_preupdate_hook()].

**Нативный результат:** `void *`.

**Форма вызова [`sqlite3_update_hook`](../db.lm2#L27632):**

```lm2
db\sql\sqlite3\update_hook(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:7280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7280) · [sqlite3.h:7337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7337) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_5900abc2d7735c9b"></a>
## `sqlite3_uri_boolean`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `sqlite3_filename` | — |
| `zParam` | `const_char_ptr` | — |
| `bDefault` | `int` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_uri_boolean ( sqlite3_filename z , const char * zParam , int bDefault )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_uri_boolean`](../db.lm2#L28473):**

```lm2
db\sql\sqlite3\uri_boolean(input_z input_zParam input_bDefault)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:4109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4109)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fb2baf64b4c94840"></a>
## `sqlite3_uri_int64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `sqlite3_filename` | — |
| `arg2` | `const_char_ptr` | — |
| `arg3` | `sqlite3_int64` | — |

**Тип результата LMX:** `sqlite3_int64`.

```c
SQLITE_API sqlite3_int64 sqlite3_uri_int64 ( sqlite3_filename , const char * , sqlite3_int64 )
```

**Нативный результат:** `sqlite3_int64`.

**Форма вызова [`sqlite3_uri_int64`](../db.lm2#L28487):**

```lm2
db\sql\sqlite3\uri_int64(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:4110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4110)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f8e6219babec8ef6"></a>
## `sqlite3_uri_key`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `sqlite3_filename` | — |
| `N` | `int` | — |

**Тип результата LMX:** `const_char_ptr`.

```c
SQLITE_API const char * sqlite3_uri_key ( sqlite3_filename z , int N )
```

**Нативный результат:** `const char *`.

**Форма вызова [`sqlite3_uri_key`](../db.lm2#L28499):**

```lm2
db\sql\sqlite3\uri_key(input_z input_N)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:4111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4111)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e821ff11397cf67c"></a>
## `sqlite3_uri_parameter`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `sqlite3_filename` | — |
| `zParam` | `const_char_ptr` | — |

**Тип результата LMX:** `const_char_ptr`.

```c
SQLITE_API const char * sqlite3_uri_parameter ( sqlite3_filename z , const char * zParam )
```

* CAPI3REF: Получение значений для parameter URI * * Это служебные процедуры, полезные для [VFS|пользовательских реализаций VFS], * которые проверяют, является ли файл базы данных URI, содержащим определенный parameter запроса *, и если да, получают значение этого parameter запроса. * * Первый parameter этих интерфейсов (далее * именуемый F) должен быть одним из: * <ul> * <li> A pointer имени файла базы данных, созданный ядром SQLite и * переданный в method xOpen() реализации VFS, или * <li> Имя файла, полученное из [sqlite3_db_filename()], или * <li> Новое имя файла, созданное с использованием [sqlite3_create_filename()]. * </ul> * . Если parameter F не является одним из указанных выше, то поведение * не определено и, вероятно, нежелательно. Старые версии SQLite * были более терпимы к недопустимым parameter F, чем новые версии. * * Если F — подходящее имя файла (как описано в предыдущем абзаце) * и если P — имя parameter запроса, то * sqlite3_uri_parameter(F,P) возвращает значение parameter P *, если он существует, или pointer NULL, если P не отображается в качестве * parameter запроса в F. Если P — parameter запроса F и он * не имеет явного значения, тогда sqlite3_uri_parameter(F,P) возвращает * pointer на пустую string. * * Подпрограмма sqlite3_uri_boolean(F,P,B) предполагает, что P является boolean * parameter, и возвращает true (1) или ложь (0) в соответствии со значением * P. Подпрограмма sqlite3_uri_boolean(F,P,B) возвращает true (1), если * значение parameter запроса P равно единице. "yes", "true", или "on" в любом регистре * или если значение начинается с ненулевого числа. Подпрограммы * sqlite3_uri_boolean(F,P,B) возвращают значение false (0), если значение * parameter запроса P является одним из "no", "false",  или "off" в любом случае или *, если значение начинается с числового нуля. Если P не является parameter запроса * для F или если значение P не соответствует ни одному из * выше, то sqlite3_uri_boolean(F,P,B) возвращает (B!=0). * * Процедура sqlite3_uri_int64(F,P,D) преобразует значение P в * 64-битное integer со знаком и возвращает это integer или D, если P не * существует или если значение P не является integer. * * sqlite3_uri_key(F,N) возвращает pointer на имя (а не * значение) N-го parameter запроса для имени файла F или pointer NULL *, если N меньше нуля или больше, чем количество * parameter запроса минус 1. Значение N начинается с нуля, поэтому N должно быть 0 для получения * имени первого parameter запроса, 1 для второго parameter и * и т. д. * * Если F является pointer NULL, то sqlite3_uri_parameter(F,P) возвращает NULL и * sqlite3_uri_boolean(F,P,B) возвращает B. Если F не является pointer NULL и * не является pointer пути к файлу базы данных, который ядро SQLite передало * в xOpen VFS , то поведение этой подпрограммы неопределенно * и, вероятно, нежелательно. * * Начиная с SQLite [версия 3.31.0] ([dateof:3.31.0]) , входной parameter F * также может быть именем файла журнала отката или файла WAL * в дополнение к основному файлу базы данных. До версии 3.31.0,  эти * процедуры работали только в том случае, если F было именем основного файла базы данных. * Если parameter F является именем журнала отката или файла WAL, * он имеет доступ ко всем тем же parameter запроса, которые были найдены в * основном файле базы данных. * * Дополнительную информацию см. в документации [URI filename].

**Нативный результат:** `const char *`.

**Форма вызова [`sqlite3_uri_parameter`](../db.lm2#L28459):**

```lm2
db\sql\sqlite3\uri_parameter(input_z input_zParam)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:4043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4043) · [sqlite3.h:4108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4108)


<a id="method-capi_0f5215826561f752"></a>
## `sqlite3_user_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_context` | Контекст выполнения SQL-функции приложения, используемый для её результата, состояния агрегирования и связанных пользовательских данных. |

**Тип результата LMX:** `@`.

```c
SQLITE_API void * sqlite3_user_data ( sqlite3_context * )
```

* CAPI3REF: Пользовательские данные для function * METHOD: sqlite3_context * * ^Интерфейс sqlite3_user_data() возвращает копию * pointer, который был parameter pUserData (5-й parameter) * подпрограмм [sqlite3_create_function()] * и [sqlite3_create_function16()], которые первоначально * зарегистрировали определенное приложение function. * * Эта подпрограмма должна вызываться из того же thread, * в котором выполняется function, определяемая приложением.

* Извлеките пользовательские данные из structure sqlite3_context и верните
* pointer на него.

**Нативный результат:** `void *`.

**Форма вызова [`sqlite3_user_data`](../db.lm2#L29124):**

```lm2
db\sql\sqlite3\user_data(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:94274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94274) · [sqlite3.h:6305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6305) · [sqlite3.h:6318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6318) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_4c9fc04ef8337d24"></a>
## `sqlite3_value_blob`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_value` | Значение SQLite с динамическим типом: целое, число с плавающей точкой, текст, BLOB либо SQL NULL. |

**Тип результата LMX:** `const_void_ptr`.

```c
SQLITE_API const void * sqlite3_value_blob ( sqlite3_value * )
```

* CAPI3REF: Получение значений SQL * METHOD: sqlite3_value * * Сводка: * <table border=0 cellpadding=0 cellspacing=0> * <tr><td> sqlite3_value_blob <td>→<td>BLOB значение * <tr><td> sqlite3_value_double <td>→<td>REAL значение * <tr><td> sqlite3_value_int <td>→<td>32-bit Значение INTEGER * <tr><td> sqlite3_value_int64 <td>→<td>64-bit Значение INTEGER * <tr><td> sqlite3_value_pointer <td>→<td>Значение pointer * <tr><td> sqlite3_value_text <td>→<td>UTF-8 TEXT значение * <tr><td> sqlite3_value_text16 <td>→<td>UTF-16 TEXT значение в * собственном порядке byte * <tr><td> sqlite3_value_text16be <td>→<td>UTF-16be TEXT значение * <tr><td> sqlite3_value_text16le <td>→<td>UTF-16le Значение TEXT * <tr><td> <td> <td> * <tr><td> sqlite3_value_bytes <td>→<td>Размер BLOB * или UTF-8 TEXT в byte * <tr><td> sqlite3_value_bytes16 * <td>→ <td>Размер UTF-16 * TEXT в byte * <tr><td> sqlite3_value_type <td>→<td>Default * datatype значения * <tr><td> sqlite3_value_numeric_type * <td>→ <td>Лучший числовой datatype значения * <tr><td> sqlite3_value_nochange * <td>→ <td>True если столбец не изменился в UPDATE * относительно виртуальной таблицы. * <tr><td> sqlite3_value_frombind * <td>→ <td>True, если значение получено из [привязанного parameter] * </table> * * Подробности: * * Эти процедуры извлекают информацию о type, размере и содержимом из * [защищенных sqlite3_value] object. Защищенные object sqlite3_value * используются для передачи информации о parameter в function, которые * реализуют [определяемые приложением function SQL] и [виртуальные таблицы]. * * Эти процедуры работают только с object [protected sqlite3_value]. * Любая попытка использовать эти процедуры на [незащищенном sqlite3_value] * не является потокобезопасной. * * ^Эти процедуры работают так же, как соответствующие [function доступа к столбцу] * за исключением того, что эти процедуры принимают один pointer на object [protected sqlite3_value] * вместо pointer [sqlite3_stmt*] и integer номер столбца. * * ^Интерфейс sqlite3_value_text16() извлекает string UTF-16 * в собственном порядке byte хост-машины. ^Интерфейсы * sqlite3_value_text16be() и sqlite3_value_text16le() * извлекают string UTF-16  как с прямым порядком byte, так и с прямым порядком byte соответственно. * * ^Если object V [sqlite3_value] был инициализирован * с использованием [sqlite3_bind_pointer(S,I,P,X,D)] или [sqlite3_result_pointer(C,P,X,D)] * и если X и Y являются string, которые сравниваются равными в соответствии с strcmp(X,Y), * тогда sqlite3_value_pointer(V,Y) будет верните pointer P. ^В противном случае * sqlite3_value_pointer(V,Y) вернет NULL. Процедура sqlite3_bind_pointer() * является частью [интерфейса передачи pointer], добавленного для SQLite 3.20.0. * * ^(Интерфейс sqlite3_value_type(V) возвращает * [SQLITE_INTEGER | код datatype] для исходного datatype * [sqlite3_value] object V. return value является одним из [SQLITE_INTEGER], * [SQLITE_FLOAT], [SQLITE_TEXT], [SQLITE_BLOB], or [SQLITE_NULL].)^ * Другие интерфейсы могут изменить datatype для object sqlite3_value. * Например, если datatype изначально SQLITE_INTEGER и * sqlite3_value_text(V) вызывается для извлечения текстового значения для этого * integer, то последующие вызовы sqlite3_value_type(V) могут вернуть * SQLITE_TEXT. Происходит ли * постоянное внутреннее преобразование datatype, не определено и может меняться от одной версии SQLite к другой. * * ^(Интерфейс sqlite3_value_numeric_type() пытается применить * числовое соответствие к значению. Это означает, что * предпринята попытка преобразовать значение в integer или с плавающей запятой. Если * такое преобразование возможно без потери информации (другими * словами, если значение представляет собой string, похожую на число) *, то преобразование выполняется. В противном случае преобразование не происходит. * [SQLITE_INTEGER | datatype] после преобразования.)^ * * ^В method [xUpdate] [виртуальной таблицы] интерфейс * sqlite3_value_nochange(X) возвращает true тогда и только тогда, когда * столбец, соответствующий X, не изменяется в результате операции UPDATE, * для реализации которого был вызван вызов method xUpdate, и если * предыдущий Вызов method [xColumn], который был вызван для извлечения * значения для этого столбца, возвращенного без установки результата (вероятно * потому, что он запросил [sqlite3_vtab_nochange()] и обнаружил, что столбец * не изменился). ^В method [xUpdate] любое значение, для которого * sqlite3_value_nochange(X) истинно, во всех других отношениях * будет отображаться как значение NULL. Если sqlite3_value_nochange(X) вызывается где-либо кроме * кроме вызова method [xUpdate] для оператора UPDATE, то * return value является произвольным и бессмысленным. * * ^Интерфейс sqlite3_value_frombind(X) возвращает ненулевое значение, если * значение X получено из одного из [sqlite3_bind_int|sqlite3_bind()] * interfaces. ^Если X происходит из буквального значения SQL, столбца таблицы, * или выражения, то sqlite3_value_frombind(X) возвращает ноль. * * Обратите особое внимание на то, что pointer, возвращаемый * из [sqlite3_value_blob()], [sqlite3_value_text()], or * [sqlite3_value_text16()], может быть признан недействительным при последующем вызове * [sqlite3_value_bytes()], [sqlite3_value_bytes16()], [sqlite3_value_text()], * or [sqlite3_value_text16()]. * * Эти процедуры должны вызываться из того же thread, что и * function SQL, которая предоставила parameter [sqlite3_value*]. * * Пока входной parameter правильный, эти процедуры могут * дать сбой только в случае возникновения ошибки нехватки memory при попытке * UTF8→UTF16 или UTF16→UTF8 преобразования. * Если возникает ошибка нехватки memory, то return value этих * процедур такое же, как если бы столбец содержал значение SQL NULL . * Если входные данные sqlite3_value не были получены из [sqlite3_value_dup()], * тогда действительные возвраты SQL NULL  также можно отличить от * ошибок нехватки memory после извлечения значения * путем вызова [sqlite3_errcode()] сразу после получения подозрительного * return value и до того, как какой-либо * другой интерфейс SQLite будет вызван в том же [подключении к базе данных]. * Если входные данные sqlite3_value были получены из sqlite3_value_dup(), то * они отключаются от соединения с базой данных и поэтому sqlite3_errcode() * не будет работать. * В этом случае единственный способ отличить состояние * нехватки memory от истинного SQL NULL  — это вызвать sqlite3_value_type() на входе *, чтобы проверить, является ли это NULL, прежде чем пытаться извлечь значение.

************************* sqlite3_value_ *******************************
* Следующие процедуры извлекают информацию из Mem или sqlite3_value.
* structure.

**Нативный результат:** `const void *`.

**Форма вызова [`sqlite3_value_blob`](../db.lm2#L29578):**

```lm2
db\sql\sqlite3\value_blob(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:93428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93428) · [sqlite3.h:6061](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6061) · [sqlite3.h:6185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6185) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_0c830145bc50ce2a"></a>
## `sqlite3_value_bytes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_value` | Значение SQLite с динамическим типом: целое, число с плавающей точкой, текст, BLOB либо SQL NULL. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_value_bytes ( sqlite3_value * )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_value_bytes`](../db.lm2#L29616):**

```lm2
db\sql\sqlite3\value_bytes(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:6194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6194) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_a58f462c3bb15762"></a>
## `sqlite3_value_bytes16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_value` | Значение SQLite с динамическим типом: целое, число с плавающей точкой, текст, BLOB либо SQL NULL. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_value_bytes16 ( sqlite3_value * )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_value_bytes16`](../db.lm2#L29622):**

```lm2
db\sql\sqlite3\value_bytes16(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:6195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6195) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_a1acf6f09bd68eb6"></a>
## `sqlite3_value_double`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_value` | Значение SQLite с динамическим типом: целое, число с плавающей точкой, текст, BLOB либо SQL NULL. |

**Тип результата LMX:** `double`.

```c
SQLITE_API double sqlite3_value_double ( sqlite3_value * )
```

**Нативный результат:** `double`.

**Форма вызова [`sqlite3_value_double`](../db.lm2#L29606):**

```lm2
db\sql\sqlite3\value_double(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:6186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6186) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_4ca5611a12b0ba61"></a>
## `sqlite3_value_dup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_sqlite3_value` | Значение SQLite с динамическим типом: целое, число с плавающей точкой, текст, BLOB либо SQL NULL. |

**Тип результата LMX:** `@sqlite3_value`.

```c
SQLITE_API sqlite3_value * sqlite3_value_dup ( const sqlite3_value * )
```

* CAPI3REF: копирование и освобождение значений SQL * METHOD: sqlite3_value * * ^Интерфейс sqlite3_value_dup(V) создает копию object [sqlite3_value] * V и возвращает pointer на эту копию. ^Возвращенный [sqlite3_value] * является [защищенным sqlite3_value] object, даже если входные данные не являются таковыми. * ^Интерфейс sqlite3_value_dup(V) возвращает NULL, если V равно NULL или если memory allocation * не удалось. ^Если V — это [значение pointer], то результатом * sqlite3_value_dup(V) будет значение NULL. * * ^Интерфейс sqlite3_value_free(V) освобождает object [sqlite3_value] *, ранее полученный из [sqlite3_value_dup()]. ^Если V — pointer NULL *, то sqlite3_value_free(V) — безвредный неактивный object.

Создайте копию object sqlite3_value.

**Нативный результат:** `sqlite3_value *`.

**Форма вызова [`sqlite3_value_dup`](../db.lm2#L28735):**

```lm2
db\sql\sqlite3\value_dup(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:93593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93593) · [sqlite3.h:6242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6242) · [sqlite3.h:6257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6257) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_b4afd1ddbac6dbd2"></a>
## `sqlite3_value_encoding`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_value` | Значение SQLite с динамическим типом: целое, число с плавающей точкой, текст, BLOB либо SQL NULL. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_value_encoding ( sqlite3_value * )
```

* CAPI3REF: сообщает о состоянии внутренней кодировки текста object sqlite3_value * METHOD: sqlite3_value * * ^(Интерфейс sqlite3_value_encoding(X) возвращает один из [SQLITE_UTF8], * [SQLITE_UTF16BE], or [SQLITE_UTF16LE] в соответствии с текущей кодировкой текста * значения X, предполагая, что X имеет type TEXT.)^ Если sqlite3_value_type(X) * возвращает что-то отличное от SQLITE_TEXT, то return value * sqlite3_value_encoding(X) не имеет смысла. ^Вызовы * [sqlite3_value_text(X)], [sqlite3_value_text16(X)], * [sqlite3_value_text16be(X)], * [sqlite3_value_text16le(X)], [sqlite3_value_bytes(X)] или * [sqlite3_value_bytes16(X)] могут изменить кодировку значений X и * таким образом измените возврат последующих вызовов на sqlite3_value_encoding(X). * * Эта процедура предназначена для использования приложениями, которые тестируют и проверяют * реализацию SQLite. Эта процедура запрашивает непрозрачное * внутреннее состояние object [sqlite3_value]. Обычным приложениям * не нужно знать, каково внутреннее состояние object sqlite3_value, и * следовательно, не нужно использовать этот интерфейс.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_value_encoding`](../db.lm2#L29632):**

```lm2
db\sql\sqlite3\value_encoding(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:6201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6201) · [sqlite3.h:6222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6222) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_11d9f3296cb4a257"></a>
## `sqlite3_value_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_value` | Значение SQLite с динамическим типом: целое, число с плавающей точкой, текст, BLOB либо SQL NULL. |

```c
SQLITE_API void sqlite3_value_free ( sqlite3_value * )
```

Уничтожьте object sqlite3_value, ранее полученный из * sqlite3_value_dup().

**Нативный результат:** `void`.

**Форма вызова [`sqlite3_value_free`](../db.lm2#L29703):**

```lm2
db\sql\sqlite3\value_free(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:93618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93618) · [sqlite3.h:6258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6258) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_88f79c8c3ec89077"></a>
## `sqlite3_value_frombind`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_value` | Значение SQLite с динамическим типом: целое, число с плавающей точкой, текст, BLOB либо SQL NULL. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_value_frombind ( sqlite3_value * )
```

Возвращайте true, если значение parameter получено из sqlite3_bind().

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_value_frombind`](../db.lm2#L29639):**

```lm2
db\sql\sqlite3\value_frombind(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:93588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93588) · [sqlite3.h:6199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6199) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_3dad42fb439d7633"></a>
## `sqlite3_value_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_value` | Значение SQLite с динамическим типом: целое, число с плавающей точкой, текст, BLOB либо SQL NULL. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_value_int ( sqlite3_value * )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_value_int`](../db.lm2#L29645):**

```lm2
db\sql\sqlite3\value_int(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:6187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6187) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_63574890f61e7beb"></a>
## `sqlite3_value_int64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_value` | Значение SQLite с динамическим типом: целое, число с плавающей точкой, текст, BLOB либо SQL NULL. |

**Тип результата LMX:** `sqlite3_int64`.

```c
SQLITE_API sqlite3_int64 sqlite3_value_int64 ( sqlite3_value * )
```

**Нативный результат:** `sqlite3_int64`.

**Форма вызова [`sqlite3_value_int64`](../db.lm2#L29679):**

```lm2
db\sql\sqlite3\value_int64(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:6188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6188) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_07db8a901037274f"></a>
## `sqlite3_value_nochange`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_value` | Значение SQLite с динамическим типом: целое, число с плавающей точкой, текст, BLOB либо SQL NULL. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_value_nochange ( sqlite3_value * )
```

Возвращайте true, если parameter xUpdate представляет неизмененный столбец.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_value_nochange`](../db.lm2#L29652):**

```lm2
db\sql\sqlite3\value_nochange(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:93583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93583) · [sqlite3.h:6198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6198) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_dd480cc699a0199e"></a>
## `sqlite3_value_numeric_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_value` | Значение SQLite с динамическим типом: целое, число с плавающей точкой, текст, BLOB либо SQL NULL. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_value_numeric_type ( sqlite3_value * )
```

* Попробуйте преобразовать type argument function или столбца результата * в числовое представление. Используйте INTEGER или REAL, в зависимости от *, который подходит. Но выполняйте преобразование только в том случае, если это возможно * без потери информации и возвращайте измененный type argument.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_value_numeric_type`](../db.lm2#L29661):**

```lm2
db\sql\sqlite3\value_numeric_type(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:96706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L96706) · [sqlite3.h:6197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6197) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_d59e308493721553"></a>
## `sqlite3_value_pointer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_value` | Значение SQLite с динамическим типом: целое, число с плавающей точкой, текст, BLOB либо SQL NULL. |
| `arg2` | `const_char_ptr` | — |

**Тип результата LMX:** `@`.

```c
SQLITE_API void * sqlite3_value_pointer ( sqlite3_value * , const char * )
```

**Нативный результат:** `void *`.

**Форма вызова [`sqlite3_value_pointer`](../db.lm2#L28402):**

```lm2
db\sql\sqlite3\value_pointer(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:6189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6189) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_f77a4460e4219f95"></a>
## `sqlite3_value_subtype`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_value` | Значение SQLite с динамическим типом: целое, число с плавающей точкой, текст, BLOB либо SQL NULL. |

**Тип результата LMX:** `uint`.

```c
SQLITE_API unsigned int sqlite3_value_subtype ( sqlite3_value * )
```

* CAPI3REF: поиск подтипа значений SQL * METHOD: sqlite3_value * * function sqlite3_value_subtype(V) возвращает подтип для * argument V [определяемой приложением function SQL]. Информацию о подтипе * можно использовать для передачи * ограниченного объема context из одного SQL function в другую. Используйте процедуру [sqlite3_result_subtype()] *, чтобы установить подтип return value function SQL. * * Каждая [определяемая приложением function SQL], которая вызывает этот интерфейс, * должна включать свойство [SQLITE_SUBTYPE] в argument кодирования текста *, когда function [sqlite3_create_function|зарегистрирована]. * Если свойство [SQLITE_SUBTYPE] опущено, то sqlite3_value_subtype() * в некоторых крайних случаях может возвращать ноль вместо восходящего подтипа.

**Нативный результат:** `unsigned int`.

**Форма вызова [`sqlite3_value_subtype`](../db.lm2#L29693):**

```lm2
db\sql\sqlite3\value_subtype(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:6224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6224) · [sqlite3.h:6240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6240) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_3f4c3b5618e1b1bf"></a>
## `sqlite3_value_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_value` | Значение SQLite с динамическим типом: целое, число с плавающей точкой, текст, BLOB либо SQL NULL. |

**Тип результата LMX:** `const_uchar_ptr`.

```c
SQLITE_API const unsigned char * sqlite3_value_text ( sqlite3_value * )
```

**Нативный результат:** `const unsigned char *`.

**Форма вызова [`sqlite3_value_text`](../db.lm2#L29564):**

```lm2
db\sql\sqlite3\value_text(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:6190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6190) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_563ec99176610652"></a>
## `sqlite3_value_text16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_value` | Значение SQLite с динамическим типом: целое, число с плавающей точкой, текст, BLOB либо SQL NULL. |

**Тип результата LMX:** `const_void_ptr`.

```c
SQLITE_API const void * sqlite3_value_text16 ( sqlite3_value * )
```

**Нативный результат:** `const void *`.

**Форма вызова [`sqlite3_value_text16`](../db.lm2#L29584):**

```lm2
db\sql\sqlite3\value_text16(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:6191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6191) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_3b94f300e3207312"></a>
## `sqlite3_value_text16be`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_value` | Значение SQLite с динамическим типом: целое, число с плавающей точкой, текст, BLOB либо SQL NULL. |

**Тип результата LMX:** `const_void_ptr`.

```c
SQLITE_API const void * sqlite3_value_text16be ( sqlite3_value * )
```

**Нативный результат:** `const void *`.

**Форма вызова [`sqlite3_value_text16be`](../db.lm2#L29590):**

```lm2
db\sql\sqlite3\value_text16be(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:6193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6193) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_8bde025371599ded"></a>
## `sqlite3_value_text16le`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_value` | Значение SQLite с динамическим типом: целое, число с плавающей точкой, текст, BLOB либо SQL NULL. |

**Тип результата LMX:** `const_void_ptr`.

```c
SQLITE_API const void * sqlite3_value_text16le ( sqlite3_value * )
```

**Нативный результат:** `const void *`.

**Форма вызова [`sqlite3_value_text16le`](../db.lm2#L29596):**

```lm2
db\sql\sqlite3\value_text16le(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:6192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6192) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_3d7f745a6a009229"></a>
## `sqlite3_value_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_value` | Значение SQLite с динамическим типом: целое, число с плавающей точкой, текст, BLOB либо SQL NULL. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_value_type ( sqlite3_value * )
```

EVIDENCE-OF: R-12793-43283 Каждое значение в SQLite имеет один из пяти * основных datatype: 64-битное integer со знаком 64-bit IEEE string числа с плавающей * точкой BLOB NULL

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_value_type`](../db.lm2#L29669):**

```lm2
db\sql\sqlite3\value_type(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:93491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93491) · [sqlite3.h:6196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6196) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_c39c0f5f2346922f"></a>
## `sqlite3_vfs_find`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zVfsName` | `const_char_ptr` | — |

**Тип результата LMX:** `@sqlite3_vfs`.

```c
SQLITE_API sqlite3_vfs * sqlite3_vfs_find ( const char * zVfsName )
```

* CAPI3REF: object виртуальной файловой системы * * Виртуальная файловая система (VFS) — это object [sqlite3_vfs] *, который SQLite использует для взаимодействия * с базовой операционной системой. Большинство сборок SQLite * поставляются с одним VFS по умолчанию, подходящим для хост-компьютера. * Новые VFS можно зарегистрировать, а существующие VFS можно отменить. * Предусмотрены следующие интерфейсы. * * ^Интерфейс sqlite3_vfs_find() возвращает pointer на VFS по его имени. * ^Имена чувствительны к регистру. * ^Имена представляют собой string UTF-8  с нулевым завершением. * ^Если совпадений нет, возвращается pointer NULL. * ^Если zVfsName равен NULL, то возвращается VFS по умолчанию. * * ^Новые VFS регистрируются с помощью sqlite3_vfs_register(). * ^Каждый новый VFS становится VFS по умолчанию, если установлен flag makeDflt. * ^Один и тот же VFS можно зарегистрировать несколько раз без травм. * ^Чтобы превратить существующий VFS в VFS по умолчанию, зарегистрируйте его снова * с установленным flag makeDflt. Если зарегистрированы две разные VFS с * одинаковым именем, поведение не определено. Если * VFS зарегистрирован с именем NULL или пустой string, * тогда поведение не определено. * * ^Отмените регистрацию VFS с помощью интерфейса sqlite3_vfs_unregister(). * ^(Если VFS по умолчанию не зарегистрирован, в качестве * значения по умолчанию выбирается другой VFS. Выбор нового VFS произволен.)^

* Найдите VFS по имени.  Если имя не указано, просто верните
* первый VFS в списке.

**Нативный результат:** `sqlite3_vfs *`.

**Форма вызова [`sqlite3_vfs_find`](../db.lm2#L24789):**

```lm2
db\sql\sqlite3\vfs_find(input_zVfsName)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:28023](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L28023) · [sqlite3.h:8365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8365) · [sqlite3.h:8394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8394)


<a id="method-capi_cac70e656999c107"></a>
## `sqlite3_vfs_register`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_vfs` | — |
| `makeDflt` | `int` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_vfs_register ( sqlite3_vfs * , int makeDflt )
```

* Зарегистрируйте VFS в системе. Регистрация одного и того же *VFS несколько раз безвредна. Новый VFS становится значением по умолчанию, если makeDflt имеет значение * true.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_vfs_register`](../db.lm2#L28443):**

```lm2
db\sql\sqlite3\vfs_register(input_arg1 input_makeDflt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:28068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L28068) · [sqlite3.h:8395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8395)


<a id="method-capi_8d4407d8b68419b8"></a>
## `sqlite3_vfs_unregister`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_vfs` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_vfs_unregister ( sqlite3_vfs * )
```

* Отмените регистрацию VFS, чтобы он больше не был доступен.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_vfs_unregister`](../db.lm2#L29714):**

```lm2
db\sql\sqlite3\vfs_unregister(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:28098](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L28098) · [sqlite3.h:8396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8396)


<a id="method-capi_7a3c58c033aa14f8"></a>
## `sqlite3_vmprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const_char_ptr` | — |
| `arg2` | `va_list` | — |

**Тип результата LMX:** `@char`.

```c
SQLITE_API char * sqlite3_vmprintf ( const char * , va_list )
```

* Печать в memory, полученную из sqlite3_malloc(). Опустите внутренние * расширения %-конверсии.

**Нативный результат:** `char *`.

**Форма вызова [`sqlite3_vmprintf`](../db.lm2#L25031):**

```lm2
db\sql\sqlite3\vmprintf(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:34226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L34226) · [sqlite3.h:3255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3255)


<a id="method-capi_118ed25e2588b8df"></a>
## `sqlite3_vsnprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | — |
| `arg2` | `@char` | — |
| `arg3` | `const_char_ptr` | — |
| `arg4` | `va_list` | — |

**Тип результата LMX:** `@char`.

```c
SQLITE_API char * sqlite3_vsnprintf ( int , char * , const char * , va_list )
```

sqlite3_snprintf() работает как snprintf(), но игнорирует текущие настройки локали. Это важно для SQLite: в качестве десятичного разделителя нельзя использовать "," вместо ".", как требуют некоторые локали.

Первые два argument sqlite3_snprintf() переставлены местами относительно стандартной snprintf(). Исправить это без нарушения совместимости уже невозможно, поэтому такой порядок сохранён.

sqlite3_vsnprintf() — вариант с переменным числом argument.

**Нативный результат:** `char *`.

**Форма вызова [`sqlite3_vsnprintf`](../db.lm2#L25151):**

```lm2
db\sql\sqlite3\vsnprintf(input_arg1 input_arg2 input_arg3 input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:34266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L34266) · [sqlite3.h:3257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3257)


<a id="method-capi_435f75d82979ea37"></a>
## `sqlite3_vtab_collation`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_index_info` | — |
| `arg2` | `int` | — |

**Тип результата LMX:** `const_char_ptr`.

```c
SQLITE_API const char * sqlite3_vtab_collation ( sqlite3_index_info * , int )
```

* CAPI3REF: определение parameter сортировки для ограничения виртуальной таблицы * METHOD: sqlite3_index_info * * Эту function можно вызвать только из вызова method [xBestIndex] * [виртуальной таблицы]. Эта function возвращает pointer на string *, которая является именем соответствующей последовательности сопоставления, используемой для сравнения * текста по ограничению, определенному ее argument. * * Первый argument должен быть pointer на object [sqlite3_index_info], * который является первым parameter method xBestIndex(). Второй argument * должен быть index array aConstraint[], принадлежащего * structure sqlite3_index_info, переданной в xBestIndex. * * Важно: * Первый parameter должен быть тем же pointer, который передается в method * xBestMethod(). Первый parameter не может быть * pointer на другой object [sqlite3_index_info], даже на его точную копию. * * return value вычисляется следующим образом: * * <ol> * <li> Если ограничение происходит из выражения предложения WHERE, которое содержит * [operator COLLATE], то возвращается имя сопоставления, указанное * этим operator COLLATE. * <li> Если operator COLLATE отсутствует, но столбец, являющийся субъектом * ограничения, указывает альтернативную последовательность сортировки посредством * [предложения COLLATE] в определении столбца в operator CREATE TABLE * , который был передан в [sqlite3_declare_vtab()], тогда возвращается * имя этой альтернативной последовательности сортировки. * <li> В противном случае возвращается "BINARY". * </ol>

* Возвращает последовательность сортировки для ограничения, переданного в xBestIndex.
*
* pIdxInfo . Должна быть structure sqlite3_index_info, переданная в xBestIndex.
* Эта процедура зависит от немедленного наличия structure HiddenIndexInfo.
* согласно structure sqlite3_index_info.
*
* Возвращает pointer на имя сопоставления:
*
* 1. Если для ограничения существует явный operator COLLATE, верните его.
*
* 2. В противном случае, если столбец имеет альтернативное сопоставление, верните его.
*
* 3. В противном случае верните "BINARY".

**Нативный результат:** `const char *`.

**Форма вызова [`sqlite3_vtab_collation`](../db.lm2#L26827):**

```lm2
db\sql\sqlite3\vtab_collation(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:174248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L174248) · [sqlite3.h:10405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10405) · [sqlite3.h:10438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10438)


<a id="method-capi_8004521cee66e694"></a>
## `sqlite3_vtab_config`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |
| `op` | `int` | — |
| `varargs` | `[]lmx` | — |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_vtab_config ( sqlite3 * , int op , ... )
```

* CAPI3REF: Конфигурация интерфейса виртуальной таблицы * * Эту function можно вызвать method [xConnect] или [xCreate] * реализации [виртуальной таблицы] для настройки * различных аспектов интерфейса виртуальной таблицы. * * Если этот интерфейс вызывается вне context method виртуальной таблицы xConnect или * xCreate, то поведение не определено. * * В вызове sqlite3_vtab_config(D,C,...) parameter D — это * [соединение с базой данных], в котором создается виртуальная таблица, и * который передается в качестве первого argument в method [xConnect] или [xCreate] *, вызывающий sqlite3_vtab_config(). parameter C является одним * из [опций конфигурации виртуальной таблицы]. Наличие и значение * parameter после C зависит от того, какой [опция конфигурации виртуальной таблицы] * используется.

**Нативный результат:** `int`.

**Форма вызова `sqlite3_vtab_config`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [sqlite3.h:10271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10271) · [sqlite3.h:10289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10289) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_71b5daf6e387da22"></a>
## `sqlite3_vtab_distinct`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_index_info` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_vtab_distinct ( sqlite3_index_info * )
```

* CAPI3REF: Определите, является ли запрос к виртуальной таблице DISTINCT * METHOD: sqlite3_index_info * * . Этот API можно использовать только из [xBestIndex|xBestIndex method] * реализации [виртуальной таблицы]. Результат вызова этого * интерфейса извне xBestIndex() не определен и, возможно, вреден. * * ^Интерфейс sqlite3_vtab_distinct() возвращает integer от 0 до * 3. integer, возвращаемое функцией sqlite3_vtab_distinct() *, дает виртуальной таблице дополнительную информацию о том, как планировщик запросов * хочет упорядочить выходные данные. Если виртуальная таблица * соответствует требованиям планировщика запросов к порядку, она может * установить flag "orderByConsumed". * * <ol><li value="0"> * ^Если интерфейс sqlite3_vtab_distinct() возвращает 0, это означает, * что планировщику запросов требуется, чтобы виртуальная таблица возвращала все строки в * порядке сортировки, определенном field "nOrderBy" и "aOrderBy" object * [sqlite3_index_info]. Это ожидание по умолчанию. Если * виртуальная таблица выводит все строки в отсортированном порядке, то для * method xBestIndex всегда безопасно установить flag "orderByConsumed", независимо от * return value из sqlite3_vtab_distinct(). * <li value="1"> * ^(Если интерфейс sqlite3_vtab_distinct() возвращает 1, это означает *, что планировщику запросов не нужны строки, которые должны быть возвращены в отсортированный порядок * при условии, что все строки с одинаковыми значениями во всех столбцах, определенных * field "aOrderBy", являются соседними.)^ Этот режим используется, когда планировщик запросов * выполняет GROUP BY. * <li value="2"> * ^(Если интерфейс sqlite3_vtab_distinct() возвращает 2, это означает *, что планировщику запросов не нужны строки, возвращаемые * в каком-либо конкретном порядке, пока строки с одинаковыми значениями во всех столбцах, * идентифицированных "aOrderBy", являются соседними.)^ ^(Кроме того, когда две или более строк * содержат одинаковые значения для всех столбцов, идентифицированных "colUsed", все такие строки, кроме *, могут быть дополнительно исключены из результата.)^ * Виртуальная таблица не обязана исключать строки это дубликаты * в столбцах "colUsed", но если виртуальная таблица может сделать это без * особых дополнительных усилий, это потенциально может помочь запросу выполняться быстрее. * Этот режим используется для запроса DISTINCT. * <li value="3"> * ^(Если интерфейс sqlite3_vtab_distinct() возвращает 3, это означает, что * виртуальная таблица должна возвращать строки в порядке, определенном "aOrderBy", как * если бы интерфейс sqlite3_vtab_distinct() вернул 0. Однако, если * две или более строк в результате имеют одинаковые значения для все столбцы * идентифицированы как "colUsed", тогда все такие строки, кроме одной, могут быть * опущены.)^ Как и в случае, когда return value равно 2, виртуальная таблица * не обязана исключать строки, дублирующиеся в столбцах "colUsed" *, но если виртуальная таблица может сделать это * без особых дополнительных усилий, это потенциально может помочь запросу выполняться быстрее. * Этот режим используется для запросов, * имеющих как DISTINCT, так и ORDER BY . * </ol> * * В следующей таблице приведены условия, при которых * виртуальной таблице разрешено устанавливать flag "orderByConsumed" на основе * значения, возвращаемого функцией sqlite3_vtab_distinct(). Эта таблица является * повторением предыдущих четырех абзацев: * * <table border=1 cellspacing=0 cellpadding=10 width="90%"> * <tr> * <td valign="top">sqlite3_vtab_distinct() return value * <td valign="top">Rows возвращаются в порядке aOrderBy * <td valign="top">Rows с одинаковым значением во всех столбцах aOrderBy * являются соседними * <td valign="top">Дубликаты во всех Столбцы colUsed могут быть опущены * <tr><td>0<td>yes<td>yes<td>no * <tr><td>1<td>no<td>yes<td>no * <tr><td>2<td>no<td>yes<td>yes * <tr><td>3<td>yes<td>yes<td>yes * </table> * * ^В целях сравнения выходных значений виртуальной таблицы, чтобы увидеть, являются ли значения * одним и тем же значением для целей сортировки, два значения NULL * считаются одинаковыми. Другими словами, operator сравнения — "IS"* (или "IS NOT DISTINCT FROM"), а не "==". * * Если реализация виртуальной таблицы не может удовлетворить * указанным выше требованиям, то она не должна устанавливать flag "orderByConsumed" в object * [sqlite3_index_info], иначе может получиться неправильный ответ. * * ^Реализация виртуальной таблицы всегда может возвращать строки в любом * порядке, если не установлен flag "orderByConsumed". ^Если flag * "orderByConsumed" не установлен, планировщик запросов добавит дополнительный * [байт-код], чтобы гарантировать, что окончательные результаты, возвращаемые запросом SQL, * упорядочены правильно. Использование flag "orderByConsumed" и интерфейса * sqlite3_vtab_distinct() — это всего лишь оптимизация. ^Осторожное * использование интерфейса sqlite3_vtab_distinct() и flag "orderByConsumed" * может помочь ускорить выполнение запросов к виртуальной таблице. С другой стороны, чрезмерная агрессивность и установка flag "orderByConsumed", когда он * недопустим, может привести к тому, что SQLite будет возвращать неверные * результаты.

* Возвращает true, если предложение ORDER BY  может обрабатываться как DISTINCT.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_vtab_distinct`](../db.lm2#L29174):**

```lm2
db\sql\sqlite3\vtab_distinct(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:174335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L174335) · [sqlite3.h:10440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10440) · [sqlite3.h:10533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10533)


<a id="method-capi_f398c596bc8a5f45"></a>
## `sqlite3_vtab_in`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_index_info` | — |
| `iCons` | `int` | — |
| `bHandle` | `int` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_vtab_in ( sqlite3_index_info * , int iCons , int bHandle )
```

* CAPI3REF: Идентификация и обработка ограничений IN в xBestIndex * * Этот интерфейс можно использовать только из * [xBestIndex|xBestIndex() method] реализации [виртуальной таблицы]. * Результат вызова этого интерфейса из любого другого context * не определен и, вероятно, вреден. * * ^(Ограничение виртуальной таблицы вида * "[IN operator|column IN (...)]" * передается method xBestIndex как ограничение * [SQLITE_INDEX_CONSTRAINT_EQ].)^ Если xBestIndex хочет использовать * это ограничение, он должен установить для соответствующего * aConstraintUsage[].argvIndex  положительное integer. ^(Затем, в * обычном режиме обработки operator IN, SQLite генерирует [байт-код] *, который вызывает [xFilter|xFilter() method] один раз для каждого значения * в правой части operator IN.)^ Таким образом, виртуальная таблица * видит только одно значение из правой части operator IN * в время. * * Однако в некоторых случаях было бы полезно, чтобы виртуальная * таблица видела все значения справа от operator IN, * все сразу. Интерфейсы sqlite3_vtab_in() облегчают это двумя способами: * * <ol> * <li> * ^Вызов sqlite3_vtab_in(P,N,-1) вернет true (не ноль) * тогда и только тогда, когда ограничение [sqlite3_index_info|P->aConstraint][N] * является [operator IN], который можно обработать все сразу. ^Другими словами, * sqlite3_vtab_in() с -1 в третьем argument - это механизм, * с помощью которого виртуальная таблица может спросить SQLite, возможна ли вообще * одновременная обработка * operator IN. * * <li> * ^Вызов sqlite3_vtab_in(P,N,F) с F==1 или F==0 указывает * SQLite, что виртуальная таблица обрабатывает или не хочет обрабатывать * operator IN одновременно, соответственно. ^Таким образом, когда третий parameter * (F) неотрицательен, этот интерфейс является механизмом, * с помощью которого виртуальная таблица сообщает SQLite, как он хочет обрабатывать operator * IN. * </ol> * * ^Интерфейс sqlite3_vtab_in(P,N,F) может вызываться несколько раз * в рамках одного и того же вызова method xBestIndex. ^Для любой пары P,N * return value из sqlite3_vtab_in(P,N,F) всегда будет одинаковым * в пределах одного и того же вызова xBestIndex. ^Если интерфейс возвращает true * (не ноль), это означает, что ограничение представляет собой operator IN *, который может быть обработан все сразу. ^Если ограничение не является operator IN * или не может быть обработано все сразу, интерфейс возвращает * false. * * ^(Комплексная обработка operator IN выбирается, если выполняются оба * следующих условия: * * <ol> * <li> Значение P->aConstraintUsage[N].argvIndex установлено в положительное * integer. Таким образом виртуальная таблица сообщает SQLite, что он хочет * использовать N-е ограничение. * * <li> Последний вызов sqlite3_vtab_in(P,N,F), для которого F был * неотрицательным, имел F>=1. * </ol>)^ * * ^Если одно или оба условия выше ложны, то SQLite использует * традиционную стратегию поочередной обработки для ограничения IN * * ^Если оба условия истинны, то argvIndex-м parameter * method xFilter будет [sqlite3_value], который выглядит как NULL, * но который можно передать в [sqlite3_vtab_in_first()] и * [sqlite3_vtab_in_next()], чтобы найти все значения в правой * части Ограничение IN.

* Возвращает true, если ограничение iCons действительно является ограничением IN(...), или
* ложь в противном случае. Если iCons является ограничением IN(...), установите (если bHandle!=0)
* или очистить (если bHandle==0)  flag для обработки с помощью iterator.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_vtab_in`](../db.lm2#L26845):**

```lm2
db\sql\sqlite3\vtab_in(input_arg1 input_iCons input_bHandle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:174278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L174278) · [sqlite3.h:10535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10535) · [sqlite3.h:10606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10606)


<a id="method-capi_2bf073cd39c96c05"></a>
## `sqlite3_vtab_in_first`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pVal` | `@sqlite3_value` | Значение SQLite с динамическим типом: целое, число с плавающей точкой, текст, BLOB либо SQL NULL. |
| `ppOut` | `@@sqlite3_value` | Значение SQLite с динамическим типом: целое, число с плавающей точкой, текст, BLOB либо SQL NULL. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_vtab_in_first ( sqlite3_value * pVal , sqlite3_value * * ppOut )
```

* CAPI3REF: Найдите все элементы в правой части ограничения IN. * * Эти интерфейсы полезны только внутри * [xFilter|xFilter() method] реализации [виртуальной таблицы]. * Результат вызова этих интерфейсов из любого другого context * не определен и, вероятно, вреден. * * parameter X в вызове sqlite3_vtab_in_first(X,P) или * sqlite3_vtab_in_next(X,P) должен быть одним из parameter * method xFilter, который вызывает эти подпрограммы, и, в частности, * parameter, который был ранее выбран для обработки ограничения «все сразу» * с использованием ограничения IN * с использованием [sqlite3_vtab_in()] интерфейс в *[xBestIndex|xBestIndex method]. ^(Если parameter X не является * argument xFilter, выбранным для одновременной обработки * ограничения IN, то эти процедуры возвращают [SQLITE_ERROR].)^ * * ^(Используйте эти процедуры для доступа ко всем значениям в правой части * ограничения IN, используя следующий код: * * * for(rc=sqlite3_vtab_in_first(pList, &pVal); * rc==SQLITE_OK && pVal; * rc=sqlite3_vtab_in_next(pList, &pVal) * ){ * // делаем что-нибудь с pVal * } * if( rc!=SQLITE_DONE ){ * // произошла ошибка * } * )^ * * ^В случае успеха процедуры sqlite3_vtab_in_first(X,P) и sqlite3_vtab_in_next(X,P) * возвращают SQLITE_OK и устанавливают *P, чтобы указать на первое или следующее значение * в RHS Ограничение IN. ^Если в * правой части ограничения IN больше нет значений, то для *P устанавливается значение NULL, и эти * процедуры возвращают [SQLITE_DONE]. ^В случае неисправности return value может быть * каким-либо другим значением, например SQLITE_NOMEM. * * Значения *ppOut, возвращаемые этими подпрограммами, действительны только до * следующего вызова любой из этих подпрограмм или до завершения method xFilter *, из которого были вызваны эти подпрограммы. Если реализация виртуальной таблицы * должна сохранять значения *ppOut дольше, она должна * создать копии. Значения *ppOut являются [защищенными sqlite3_value|защищенными].

* Установите значение iterator pVal, чтобы оно указывало на первое значение в наборе.
* Установите (*ppOut), чтобы указать на это значение перед возвратом.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_vtab_in_first`](../db.lm2#L28419):**

```lm2
db\sql\sqlite3\vtab_in_first(input_pVal input_ppOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:94394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94394) · [sqlite3.h:10608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10608) · [sqlite3.h:10653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10653) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_3246dd7ed98745e9"></a>
## `sqlite3_vtab_in_next`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pVal` | `@sqlite3_value` | Значение SQLite с динамическим типом: целое, число с плавающей точкой, текст, BLOB либо SQL NULL. |
| `ppOut` | `@@sqlite3_value` | Значение SQLite с динамическим типом: целое, число с плавающей точкой, текст, BLOB либо SQL NULL. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_vtab_in_next ( sqlite3_value * pVal , sqlite3_value * * ppOut )
```

* Установите значение iterator pVal, чтобы оно указывало на следующее значение в наборе. * Установите (*ppOut), чтобы указать на это значение перед возвратом.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_vtab_in_next`](../db.lm2#L28429):**

```lm2
db\sql\sqlite3\vtab_in_next(input_pVal input_ppOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:94402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94402) · [sqlite3.h:10654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10654) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_90b5ffe7716920f9"></a>
## `sqlite3_vtab_nochange`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_context` | Контекст выполнения SQL-функции приложения, используемый для её результата, состояния агрегирования и связанных пользовательских данных. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_vtab_nochange ( sqlite3_context * )
```

* CAPI3REF: определить, предназначен ли доступ к столбцу виртуальной таблицы для UPDATE * * Если подпрограмма sqlite3_vtab_nochange(X) вызывается в method [xColumn] * [виртуальной таблицы], то она может вернуть true, если * столбец извлекается как часть операции UPDATE, во время которой значение столбца * будет не измениться. Реализация виртуальной таблицы может использовать * эту подсказку в качестве разрешения на замену return value, которое * менее затратно в вычислении и которое соответствующий * method [xUpdate] воспринимает как значение "no-change". * * Если method [xColumn] вызывает sqlite3_vtab_nochange() и обнаруживает, что * столбец не изменен оператором UPDATE, то method xColumn * может опционально вернуться без установки результата, без вызова * любого из [sqlite3_result_int|sqlite3_result_xxxxx() interfaces]. * В этом случае [sqlite3_value_nochange(X)] вернет true для * того же столбца в method [xUpdate]. * * Процедура sqlite3_vtab_nochange() представляет собой оптимизацию. Реализации виртуальной таблицы * должны продолжать давать правильный ответ, даже если интерфейс * sqlite3_vtab_nochange() всегда будет возвращать false. В * текущей реализации интерфейс sqlite3_vtab_nochange() всегда * возвращает false для расширенного [UPDATE FROM] statement.

* Если эта процедура вызывается из method xColumn виртуального
* таблица, то она возвращает true тогда и только тогда, когда вызов происходит во время
* Операция UPDATE и значение столбца не будут изменены.
* автор UPDATE.
*
* Если эта процедура вызывается из любого context, кроме
* xColumn method виртуальной таблицы, тогда return value бессмысленно
* и произвольный.
*
* Приспособления для виртуальных столов могут использовать эту процедуру для оптимизации
* производительность путем замены результата NULL или другого легковесного
* значение как сигнал подпрограмме xUpdate о том, что столбец не изменился.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_vtab_nochange`](../db.lm2#L29110):**

```lm2
db\sql\sqlite3\vtab_nochange(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:94305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94305) · [sqlite3.h:10379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10379) · [sqlite3.h:10403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10403) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_dcd37d9098dd0fa7"></a>
## `sqlite3_vtab_on_conflict`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_vtab_on_conflict ( sqlite3 * )
```

* CAPI3REF: определение политики конфликта виртуальных таблиц * * Эту function можно вызывать только из вызова method [xUpdate] * реализации [виртуальной таблицы] для операции INSERT или UPDATE. ^Возвращаемое * значение является одним из [SQLITE_ROLLBACK], [SQLITE_IGNORE], [SQLITE_FAIL], * [SQLITE_ABORT], or [SQLITE_REPLACE] в соответствии с [ON CONFLICT] mode * оператора SQL, который инициировал вызов method [xUpdate] * [виртуальной таблицы].

* Вернуть режим разрешения ON CONFLICT , действующий для виртуального
* в данный момент выполняется операция обновления таблицы.
*
* Результаты этой процедуры не определены, если она не вызывается из
* в рамках method xUpdate.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_vtab_on_conflict`](../db.lm2#L28914):**

```lm2
db\sql\sqlite3\vtab_on_conflict(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:163929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L163929) · [sqlite3.h:10367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10367) · [sqlite3.h:10377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10377) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_c4479588bfbd832e"></a>
## `sqlite3_vtab_rhs_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_index_info` | Копия первого аргумента xBestIndex |
| `arg2` | `int` | Constraint, для которого требуется RHS |
| `ppVal` | `@@sqlite3_value` | Здесь записывается извлечённое значение |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_vtab_rhs_value ( sqlite3_index_info * , int , sqlite3_value * * ppVal )
```

* CAPI3REF: Значения ограничений в xBestIndex() * METHOD: sqlite3_index_info * * . Этот API можно использовать только внутри [xBestIndex|xBestIndex method] * реализации [виртуальной таблицы]. Результат вызова этого интерфейса * извне method xBestIndex не определен и, вероятно, вреден. * * ^Когда интерфейс sqlite3_vtab_rhs_value(P,J,V) вызывается изнутри, * method [xBestIndex] реализации [виртуальной таблицы], где P является * копией pointer object [sqlite3_index_info], переданного в xBestIndex, а * J является index на основе 0 в P->aConstraint[], то эта процедура * пытается установить *V в значение правого операнда * этого ограничения, если правый операнд известен. ^Если правый операнд * неизвестен, то *V устанавливается на pointer NULL. * ^Интерфейс sqlite3_vtab_rhs_value(P,J,V) возвращает SQLITE_OK, если * и только если для *V установлено значение. ^Интерфейс sqlite3_vtab_rhs_value(P,J,V) * возвращает SQLITE_NOTFOUND, если правая часть J-го * ограничения недоступна. ^Интерфейс sqlite3_vtab_rhs_value() * может возвращать код результата, отличный от SQLITE_OK или SQLITE_NOTFOUND, если * что-то пойдет не так. * * Интерфейс sqlite3_vtab_rhs_value() обычно успешен, только если * правый операнд ограничения является литеральным значением в исходном * операторе SQL. Если правый операнд является выражением или ссылкой * на какой-либо другой столбец или [parameter хоста], то sqlite3_vtab_rhs_value() *, вероятно, вернет [SQLITE_NOTFOUND]. * * ^(Некоторые ограничения, например [SQLITE_INDEX_CONSTRAINT_ISNULL] и * [SQLITE_INDEX_CONSTRAINT_ISNOTNULL], не имеют правого операнда. Для таких * ограничений sqlite3_vtab_rhs_value() всегда возвращает SQLITE_NOTFOUND.)^ * * ^object [sqlite3_value], возвращаемый в *V, является защищенным sqlite3_value * и остается действительным на протяжении всего вызова method xBestIndex. * ^Когда xBestIndex возвращает значение, object sqlite3_value, возвращенный * sqlite3_vtab_rhs_value(), автоматически освобождается. * * "_rhs_" в названии этой процедуры является сокращением от * "Right-Hand Side".

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_vtab_rhs_value`](../db.lm2#L26862):**

```lm2
db\sql\sqlite3\vtab_rhs_value(input_arg1 input_arg2 input_ppVal)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:10656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10656) · [sqlite3.h:10696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10696) · [sqlite3.c:174304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L174304) · [sqlite3.c:174305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L174305) · [sqlite3.c:174306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L174306)


<a id="method-capi_80d10de21a109dd1"></a>
## `sqlite3_wal_autocheckpoint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |
| `N` | `int` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_wal_autocheckpoint ( sqlite3 * db , int N )
```

* CAPI3REF: Настройка автоматической контрольной точки * METHOD: sqlite3 * * ^[sqlite3_wal_autocheckpoint(D,N)] — это оболочка вокруг * [sqlite3_wal_hook()], которая приводит к тому, что любая база данных в [подключение к базе данных] D * автоматически переходит в [контрольную точку] * после фиксации транзакции, если в ней есть N или * больше frame. [журнал упреждающей записи]. ^Передача нуля или * отрицательного значения в качестве parameter N полностью отключает автоматические * контрольные точки. * * ^callback, зарегистрированный этой function, заменяет любой существующий callback, * зарегистрированный с помощью [sqlite3_wal_hook()]. ^Аналогично, регистрация callback * с помощью [sqlite3_wal_hook()] отключает механизм автоматической проверки *, настроенный этой function. * * ^[прагма wal_autocheckpoint] может использоваться для вызова этого интерфейса * из SQL. * * ^Проверочные точки, инициируемые этим механизмом: * [sqlite3_wal_checkpoint_v2|PASSIVE]. * * ^Каждое новое [подключение к базе данных] по умолчанию включает автоматическую контрольную точку * с порогом 1000 или [SQLITE_DEFAULT_WAL_AUTOCHECKPOINT] * страниц. * * ^Использование этого интерфейса необходимо только в том случае, если настройка по умолчанию * окажется неоптимальной для конкретного приложения.

* Настройте callback sqlite3_wal_hook() для автоматической проверки точки.
* база данных после совершения транзакции, если есть nFrame или
* больше frame в файле журнала. Передача нуля или отрицательного значения в качестве
* parameter nFrame полностью отключает автоматические контрольные точки.
*
* callback, зарегистрированный этой function, заменяет любой существующий callback.
* зарегистрирован с помощью sqlite3_wal_hook(). Аналогично, регистрация callback
* использование sqlite3_wal_hook() отключает механизм автоматической проверки
* настраивается этой function.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_wal_autocheckpoint`](../db.lm2#L26926):**

```lm2
db\sql\sqlite3\wal_autocheckpoint(input_db input_N)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:190871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190871) · [sqlite3.h:10097](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10097) · [sqlite3.h:10127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10127) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_0a1c8391469b1256"></a>
## `sqlite3_wal_checkpoint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |
| `zDb` | `const_char_ptr` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_wal_checkpoint ( sqlite3 * db , const char * zDb )
```

* CAPI3REF: контрольная точка базы данных * METHOD: sqlite3 * * ^(sqlite3_wal_checkpoint(D,X) эквивалентен * [sqlite3_wal_checkpoint_v2](D,X,[SQLITE_CHECKPOINT_PASSIVE],0,0).)^ * * Вкратце, sqlite3_wal_checkpoint(D,X) вызывает содержимое в * [Журнал упреждающей записи] для базы данных X в [подключении к базе данных] D должен быть * перенесен в файл базы данных и для * сброса журнала упреждающей записи. Дополнительную * информацию см. в документации по [контрольным точкам]. * * Этот интерфейс был единственным способом вызвать * контрольную точку. Но затем был добавлен более новый и более мощный интерфейс [sqlite3_wal_checkpoint_v2()] *. Этот интерфейс сохранен для * обратной совместимости и для удобства * запустить callback, но для которого не требуются все возможности (и соответствующие * усложнения) [sqlite3_wal_checkpoint_v2()].

* База данных контрольных точек zDb. Если zDb равен NULL или если buffer zDb указывает
* если содержит string нулевой длины, все подключенные базы данных
* КПП.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_wal_checkpoint`](../db.lm2#L25801):**

```lm2
db\sql\sqlite3\wal_checkpoint(input_db input_zDb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:190998](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190998) · [sqlite3.h:10129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10129) · [sqlite3.h:10149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10149) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_4e031fb5a1b3cb62"></a>
## `sqlite3_wal_checkpoint_v2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | Handle database |
| `zDb` | `const_char_ptr` | Имя подключённой database либо NULL. |
| `eMode` | `int` | Значение SQLITE_CHECKPOINT_* |
| `pnLog` | `@int` | [out] Размер WAL log в frames. |
| `pnCkpt` | `@int` | [out] Общее число frames, обработанных checkpoint. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_wal_checkpoint_v2 ( sqlite3 * db , const char * zDb , int eMode , int * pnLog , int * pnCkpt )
```

* CAPI3REF: контрольная точка базы данных * METHOD: sqlite3 * * ^(Интерфейс sqlite3_wal_checkpoint_v2(D,X,M,L,C) запускает операцию контрольной точки * для базы данных X [подключение к базе данных] D в режиме M. Информация о состоянии * записывается обратно в integer, на которые указывают L и C.)^ * ^(parameter M должен быть допустимым [контрольная точка mode]:)^ * * <dl> * <dt>SQLITE_CHECKPOINT_PASSIVE<dd> * ^Проверьте как можно больше frame, не дожидаясь завершения операций чтения или записи базы данных, затем синхронизируйте файл базы данных, если все frame * в журнале были отмечены контрольными точками. ^callback обработчика занятости * никогда не вызывается в режиме SQLITE_CHECKPOINT_PASSIVE. * ^С другой стороны, пассивный режим может оставить контрольную точку незавершенной, * если есть одновременные операции чтения или записи. * * <dt>SQLITE_CHECKPOINT_FULL<dd> * ^Этот режим блокируется (он вызывает * [sqlite3_busy_handler|callback обработчика занятости]) до тех пор, пока не исчезнет * модуль записи базы данных и все читатели не начнут читать из самого последнего * снимка базы данных. ^Затем он проверяет все frame в файле журнала и синхронизирует * файл базы данных. ^Этот режим блокирует новые средства записи базы данных, * но новым читателям базы данных разрешено беспрепятственно продолжать работу. * * <dt>SQLITE_CHECKPOINT_RESTART<dd> * ^Этот режим работает так же, как SQLITE_CHECKPOINT_FULL, с тем дополнением, * что после проверки файла журнала он блокируется (вызывает * [callback обработчика занятости]) * до тех пор, пока все читатели не будут читать только из файла базы данных. ^Это гарантирует, * что следующий автор перезапустит файл журнала с самого начала. * ^Как и SQLITE_CHECKPOINT_FULL, этот режим блокирует новые * попытки записи базы данных, пока они ожидаются, но не препятствует чтению. * * <dt>SQLITE_CHECKPOINT_TRUNCATE<dd> * ^Этот режим работает так же, как и SQLITE_CHECKPOINT_RESTART, с тем * дополнением, что он также обрезает файл журнала до нуля непосредственно перед * успешным возвратом. * * <dt>SQLITE_CHECKPOINT_NOOP<dd> * ^Этот режим всегда проверяет нулевые frame. Единственная причина для вызова * контрольной точки NOOP — доступ к значениям, возвращаемым * sqlite3_wal_checkpoint_v2() через выходные parameter *pnLog и *pnCkpt. * </dl> * * ^Если pnLog не NULL, то *pnLog устанавливается на общее количество frame в * файл журнала или в -1, если контрольная точка не может быть запущена из-за * ошибки или потому, что база данных не находится в [режиме WAL]. ^ Если pnCkpt не * NULL, то *pnCkpt устанавливается на общее количество frame с контрольными точками в * файле журнала (включая те, которые уже были отмечены контрольными точками до вызова function *) или на -1, если контрольная точка не может быть запущена из-за ошибки или * потому что база данных не находится в базе данных. Режим WAL. ^Обратите внимание, что после успешного * завершения SQLITE_CHECKPOINT_TRUNCATE файл журнала будет * усечен до нуля byte, и поэтому *pnLog и *pnCkpt будут установлены в ноль. * * ^Все вызовы получают эксклюзивную lock "checkpoint" для файла базы данных. ^ Если * какой-либо другой процесс одновременно выполняет операцию контрольной точки, * lock не может быть получена и возвращается SQLITE_BUSY. ^Даже если настроен * обработчик занятости, в этом случае он не будет вызываться. * * ^Режимы SQLITE_CHECKPOINT_FULL, RESTART  и TRUNCATE также получают * эксклюзивную lock "writer" для файла базы данных. ^Если lock записи невозможно * получить немедленно и настроен обработчик занятости, она вызывается и * lock записи повторяется до тех пор, пока обработчик занятости не вернет 0 или lock * не будет успешно получена. ^Обработчик занятости также вызывается во время ожидания * чтения базы данных, как описано выше. ^ Если обработчик занятости возвращает 0 до * получения lock записи или во время ожидания чтения базы данных, * операция контрольной точки продолжается с этой точки так же, как * SQLITE_CHECKPOINT_PASSIVE - проверка как можно большего количества frame * без дальнейшей lock. В этом случае возвращается ^SQLITE_BUSY. * * ^Если parameter zDb равен NULL или указывает на string нулевой длины, то указанная * операция предпринимается для всех баз данных WAL, [присоединенных] к * [подключению к базе данных] db. В этом случае значения *, записанные в выходные parameter *pnLog и *pnCkpt, не определены. ^Если * возникает ошибка SQLITE_BUSY при обработке одной или нескольких * присоединенных баз данных WAL, операция по-прежнему предпринимается для всех оставшихся * присоединенных баз данных, и в конце возвращается SQLITE_BUSY. ^Если при обработке присоединенной базы данных возникает любая другая * ошибка, обработка прекращается * и вызывающей стороне немедленно возвращается error code. ^Если при обработке присоединенных * баз данных не обнаружено ошибок * (SQLITE_BUSY или другая), возвращается SQLITE_OK. * * ^Если база данных zDb — это имя подключенной базы данных, которая не находится в режиме WAL *, возвращается SQLITE_OK, и для *pnLog и *pnCkpt устанавливается значение -1. ^ Если * zDb не является NULL (или string нулевой длины) и не является именем какой-либо * присоединенной базы данных, вызывающей стороне возвращается SQLITE_ERROR. * * ^Если он не возвращает SQLITE_MISUSE, * интерфейс sqlite3_wal_checkpoint_v2() * устанавливает информацию об ошибке, запрашиваемую * [sqlite3_errcode()] и [sqlite3_errmsg()]. * * ^Команду [PRAGMA wal_checkpoint]  можно использовать для вызова этого интерфейса * из SQL.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_wal_checkpoint_v2`](../db.lm2#L26070):**

```lm2
db\sql\sqlite3\wal_checkpoint_v2(input_db input_zDb input_eMode input_pnLog input_pnCkpt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:10151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10151) · [sqlite3.h:10248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10248) · [sqlite3.c:10570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L10570) · [sqlite3.c:10572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L10572) · [sqlite3.c:10574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L10574) · [sqlite3.c:10573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L10573) · [sqlite3.c:10571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L10571)


<a id="method-capi_5f23495b42d7a29c"></a>
## `sqlite3_wal_hook`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3` | Присоединить hook к этому db handle |
| `arg2` | `sqlite3_wal_hook_arg2_callback` | — |
| `arg3` | `@` | Первый аргумент, передаваемый xCallback() |

**Тип результата LMX:** `@`.

```c
SQLITE_API void * sqlite3_wal_hook ( sqlite3 * , int ( * ) ( void * , sqlite3 * , const char * , int ) , void * )
```

* CAPI3REF: Перехватчик фиксации журнала упреждающей записи * METHOD: sqlite3 * * ^function [sqlite3_wal_hook()] используется для регистрации callback, который * вызывается каждый раз, когда данные фиксируются в базе данных в режиме wal. * * ^(callback вызывается SQLite после того, как произошла фиксация и * снята соответствующая lock записи в базе данных)^, поэтому реализация * может читать, записывать или [контрольную точку] базу данных по мере необходимости. * * ^Первый parameter, передаваемый в callback при ее вызове, * является копией третьего parameter, передаваемого в sqlite3_wal_hook() при * регистрации callback. ^Второй — это копия handle базы данных. * ^Третий parameter — это имя базы данных, в которую была записана запись — * либо "main", либо имя базы данных с именем [ATTACH]. ^Четвертый parameter * — это количество страниц в файле журнала упреждающей записи, * включая те, которые были только что зафиксированы. * * ^callback обычно должна возвращать [SQLITE_OK]. ^Если возвращается error code, * эта ошибка будет распространяться обратно через * базу кода SQLite, заставляя оператор, который спровоцировал callback, * сообщить об ошибке, хотя фиксация все равно произойдет. Если callback * возвращает [SQLITE_ROW] или [SQLITE_DONE] или если он возвращает значение *, которое не соответствует ни одному допустимому error code SQLite, результаты * не определены. * * ^Один handle базы данных может иметь не более одного callback * журнала упреждающей записи, зарегистрированного одновременно. ^Вызов [sqlite3_wal_hook()] * заменяет поведение по умолчанию или ранее зарегистрированный callback с упреждающей записью * в журнал. * * ^return value — это копия третьего parameter из * предыдущего вызова, если таковой имеется, или 0. * * ^Интерфейс [sqlite3_wal_autocheckpoint()] и * [прагма wal_autocheckpoint] вызывают [sqlite3_wal_hook()] и * перезаписывают любые предыдущие настройки [sqlite3_wal_hook()]. * * ^Если с помощью этой function установлен callback журнала упреждающей записи, то * [sqlite3_wal_checkpoint_v2()] или [PRAGMA wal_checkpoint] * ] следует периодически вызывать, чтобы файл журнала упреждающей записи * не рос без ограничений. * * ^Передача pointer NULL для callback полностью отключает автоматическое * создание контрольных точек. Чтобы снова включить поведение по умолчанию, вызовите * sqlite3_wal_autocheckpoint(db,1000) или используйте [PRAGMA wal_checkpoint].

**Нативный результат:** `void *`.

**Форма вызова [`sqlite3_wal_hook`](../db.lm2#L27650):**

```lm2
db\sql\sqlite3\wal_hook(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:10043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10043) · [sqlite3.h:10091](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10091) · [sqlite3.c:190904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190904) · [sqlite3.c:190906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190906)


<a id="method-capi_da662ed5374069b1"></a>
## `sqlite3_win32_set_directory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `type` | `ulong` | Identifier directory, которая устанавливается или сбрасывается |
| `zValue` | `@` | Новое значение устанавливаемой или сбрасываемой directory |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_win32_set_directory ( unsigned long type , void * zValue )
```

* CAPI3REF: Специальный интерфейс Win32 * * Эти интерфейсы доступны только в Windows. Интерфейс * [sqlite3_win32_set_directory] используется для установки значения, * связанного * с переменной [sqlite3_temp_directory] или [sqlite3_data_directory], на * zValue, в зависимости от значения parameter type. parameter zValue * должен быть NULL, чтобы предыдущее значение было освобождено через [sqlite3_free]; * значение, отличное от NULL, будет скопировано в memory, полученную из [sqlite3_malloc] * перед использованием. Интерфейс [sqlite3_win32_set_directory] возвращает * [SQLITE_OK] для обозначения успеха, [SQLITE_ERROR], если type не поддерживается, * или [SQLITE_NOMEM], если memory не удалось выделить. Значение переменной * [sqlite3_data_directory] предназначено для замены * текущего каталога на подплатформах Win32, где эта концепция * отсутствует, например. WinRT и UWP. Интерфейсы [sqlite3_win32_set_directory8] и * [sqlite3_win32_set_directory16] ведут себя точно так же, как интерфейс * sqlite3_win32_set_directory, за исключением того, что строковый parameter должен быть * UTF-8 или UTF-16,  соответственно.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_win32_set_directory`](../db.lm2#L28591):**

```lm2
db\sql\sqlite3\win32_set_directory(input_type input_zValue)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:6961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6961) · [sqlite3.h:6980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6980) · [sqlite3.c:7302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L7302) · [sqlite3.c:7303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L7303)


<a id="method-capi_ce2543d7f21944af"></a>
## `sqlite3_win32_set_directory16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `type` | `ulong` | Identifier directory, которая устанавливается или сбрасывается |
| `zValue` | `const_void_ptr` | Новое значение устанавливаемой или сбрасываемой directory |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_win32_set_directory16 ( unsigned long type , const void * zValue )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_win32_set_directory16`](../db.lm2#L28575):**

```lm2
db\sql\sqlite3\win32_set_directory16(input_type input_zValue)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:6985](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6985) · [sqlite3.c:50648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L50648) · [sqlite3.c:50649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L50649)


<a id="method-capi_244c77aa1bf150a4"></a>
## `sqlite3_win32_set_directory8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `type` | `ulong` | Identifier directory, которая устанавливается или сбрасывается |
| `zValue` | `const_char_ptr` | Новое значение устанавливаемой или сбрасываемой directory |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3_win32_set_directory8 ( unsigned long type , const char * zValue )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_win32_set_directory8`](../db.lm2#L28563):**

```lm2
db\sql\sqlite3\win32_set_directory8(input_type input_zValue)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:6984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6984) · [sqlite3.c:50604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L50604) · [sqlite3.c:50605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L50605)


<a id="method-capi_a4a5f269247467f5"></a>
## `sqlite3changegroup_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_changegroup` | — |
| `nData` | `int` | — |
| `pData` | `@` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3changegroup_add ( sqlite3_changegroup * , int nData , void * pData )
```

* CAPI3REF: Добавить набор изменений в группу изменений * METHOD: sqlite3_changegroup * * Добавьте все изменения в наборе изменений (или наборе исправлений) в buffer pData (размер * nData byte) в группу изменений. * * Если buffer содержит набор исправлений, то все предыдущие вызовы этой function * для того же object группы изменений также должны иметь указанные наборы исправлений. Или, если * buffer содержит набор изменений, то же самое должно быть и с более ранними вызовами этой * function. В противном случае возвращается SQLITE_ERROR и никакие изменения * в группу изменений не добавляются. * * Строки в наборе изменений и группе изменений идентифицируются * по значениям в их столбцах PRIMARY KEY . Считается, что изменение в наборе изменений * применяется к той же строке, что и изменение, уже присутствующее в группе изменений, если * две строки имеют один и тот же первичный ключ. * * Изменения в строках, которых еще нет в группе изменений, * просто копируются в нее. Или, если и новый набор изменений, и группа изменений * содержат изменения, применимые к одной строке, окончательное содержимое * группы изменений зависит от type каждого изменения следующим образом: * * <table border=1 style="margin-left:8ex;margin-right:8ex"> * <tr><th style="white-space:pre">Существующее изменение </th> * <th style="white-space:pre">Новое изменение </th> * <th>Выходное изменение * <tr><td>INSERT <td>INSERT <td> * Новое изменение игнорируется. Этого случая не происходит, если новый * набор изменений был записан сразу после того, как наборы изменений уже были * добавлены в группу изменений. * <tr><td>INSERT <td>UPDATE <td> *  Изменение INSERT остается в группе изменений. Значения в изменении * INSERT изменяются так, как если бы строка была вставлена ​​* существующим изменением, а затем обновлена ​​в соответствии с новым изменением. * <tr><td>INSERT <td>DELETE <td> * Существующий INSERT удален из группы изменений. DELETE * не добавлен. * <tr><td>UPDATE <td>INSERT <td> * Новое изменение игнорируется. Этого случая не происходит, если новый * набор изменений был записан сразу после того, как наборы изменений уже были * добавлены в группу изменений. * <tr><td>UPDATE <td>UPDATE <td> * Существующий UPDATE остается в группе изменений. В нее * вносятся поправки, так что сопутствующие значения выглядят так, как если бы строка была обновлена один раз * существующим изменением, а затем еще раз новым изменением. * <tr><td>UPDATE <td>DELETE <td> * Существующий UPDATE заменяется новым DELETE в * группе изменений. * <tr><td>DELETE <td>INSERT <td> * Если одно или несколько значений столбца в строке, вставленной * новым изменением, отличаются от значений в строке, удаленной * существующим изменением, существующий DELETE заменяется на UPDATE в * группе изменений. В противном случае, если вставленная строка * точно такая же, как удаленная, существующая строка DELETE просто отбрасывается. * <tr><td>DELETE <td>UPDATE <td> * Новое изменение игнорируется. Этого случая не происходит, если новый * набор изменений был записан сразу после того, как наборы изменений уже были * добавлены в группу изменений. * <tr><td>DELETE <td>DELETE <td> * Новое изменение игнорируется. Этого случая не происходит, если новый * набор изменений был записан сразу после того, как наборы изменений уже были * добавлены в группу изменений. * </table> * * Если новый набор изменений содержит изменения в таблице, которая уже присутствует * в группе изменений, то количество столбцов и положение * столбцов первичного ключа для таблицы должны быть согласованными. Если это не так *, эта function завершается сбоем с SQLITE_SCHEMA. За исключением случаев, когда object группы изменений * настроен со схемой базы данных с использованием * sqlite3changegroup_schema() API, , тогда можно комбинировать наборы изменений * с различным количеством столбцов для одной таблицы, при условии, что * они совместимы в остальном. * * Если входной набор изменений выглядит поврежденным и повреждение * обнаружено, возвращается SQLITE_CORRUPT. Или, если во время обработки * возникает нехватка memory, эта function возвращает SQLITE_NOMEM. * * Во всех случаях, если происходит ошибка, состояние окончательного содержимого * группы изменений не определено. Если ошибок не возникает, возвращается SQLITE_OK.

* Добавьте набор изменений, хранящийся в данный момент в buffer pData, размером nData byte,
* в группу изменений p.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3changegroup_add`](../db.lm2#L25499):**

```lm2
db\sql\sqlite3\sqlite3changegroup_add(input_arg1 input_nData input_pData)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:241864](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L241864) · [sqlite3.h:12553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12553) · [sqlite3.h:12634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12634)


<a id="method-capi_1b0af884a9d4dbc5"></a>
## `sqlite3changegroup_add_change`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_changegroup` | — |
| `arg2` | `@sqlite3_changeset_iter` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3changegroup_add_change ( sqlite3_changegroup * , sqlite3_changeset_iter * )
```

* CAPI3REF: добавление одного изменения в группу изменений. * METHOD: sqlite3_changegroup * * Эта function добавляет единственное изменение, указанное в настоящий момент iterator, * переданным в качестве второго argument object группы изменений. Правила * добавления изменения такие же, как описано для [sqlite3changegroup_add()]. * * Если изменение успешно добавлено в группу изменений, * возвращается SQLITE_OK. В противном случае возвращается error code SQLite. * * iterator должен указывать на допустимую запись при вызове этой function. * Если это не так, возвращается SQLITE_ERROR, и в * группу изменений не добавляется никаких изменений. Кроме того, iterator не должен быть * открыт с flag SQLITE_CHANGESETAPPLY_INVERT. В этом случае также * возвращается SQLITE_ERROR.

* Добавьте одно изменение в группу набора изменений.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3changegroup_add_change`](../db.lm2#L25551):**

```lm2
db\sql\sqlite3\sqlite3changegroup_add_change(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:241880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L241880) · [sqlite3.h:12636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12636) · [sqlite3.h:12653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12653)


<a id="method-capi_6db4532509aadad7"></a>
## `sqlite3changegroup_add_strm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_changegroup` | — |
| `xInput` | `sqlite3changegroup_add_strm_xInput_callback` | — |
| `pIn` | `@` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3changegroup_add_strm ( sqlite3_changegroup * , int ( * xInput ) ( void * pIn , void * pData , int * pnData ) , void * pIn )
```

* Потоковые версии changegroup_add().

**Нативный результат:** `int`.

**Форма вызова [`sqlite3changegroup_add_strm`](../db.lm2#L25585):**

```lm2
db\sql\sqlite3\sqlite3changegroup_add_strm(input_arg1 input_xInput input_pIn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:241914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L241914) · [sqlite3.h:13399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13399)


<a id="method-capi_ef390ffb8ee283be"></a>
## `sqlite3changegroup_change_begin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_changegroup` | — |
| `eOp` | `int` | — |
| `zTab` | `const_char_ptr` | — |
| `bIndirect` | `int` | — |
| `pzErr` | `@@char` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3changegroup_change_begin ( sqlite3_changegroup * , int eOp , const char * zTab , int bIndirect , char * * pzErr )
```

* CAPI3REF: Начало добавления изменения в группу изменений. * * Этот API используется совместно с другими API-интерфейсами sqlite3changegroup_change_xxx() * для добавления изменений в object группы изменений по одному. Чтобы добавить * одно изменение, вызывающая сторона должна: * * 1. Вызовите sqlite3changegroup_change_begin(), чтобы указать type * изменения (INSERT, UPDATE  или DELETE), затрагиваемую таблицу и следует ли * помечать изменение как косвенное. * * 2. Вызовите sqlite3changegroup_change_int64() или одну из других четырех * function значений — _null(), _double(), _text() или _blob() — один или * несколько раз, чтобы указать значения old.* и new.* для * создаваемого изменения. * * 3. Вызовите sqlite3changegroup_change_finish(), чтобы либо завершить добавление * изменения в группу, либо вообще отменить изменение. * * Первый argument этой function должен быть pointer на существующий * object группы изменений, к которому будет добавлено изменение. Второй argument * должен быть SQLITE_INSERT, SQLITE_UPDATE  или SQLITE_DELETE. Третий — это * имя таблицы, на которую влияет изменение, а четвертый — boolean * flag, определяющий, должно ли изменение быть помечено как "indirect" (если * bIndirect ненулевое значение) или не косвенно (если bIndirect равно нулю). * * После успешного вызова этой function эту function нельзя * вызывать снова для того же object группы изменений до тех пор, пока * не будет вызвана sqlite3changegroup_change_finish(). Это ошибка * SQLITE_MISUSE. * * object группы изменений, переданный в качестве первого argument, должен быть уже * настроен с использованием данных схемы для указанной таблицы. Его можно настроить * либо вызовом sqlite3changegroup_schema() с базой данных, * содержащей таблицу, либо sqlite3changegroup_add() с набором изменений, содержащим * таблицу. Если object группы изменений не был настроен со схемой для * указанной таблицы при вызове этой function, возвращается SQLITE_ERROR. * * В случае успеха возвращается SQLITE_OK. В противном случае при возникновении ошибки возвращается error code * SQLite. В этом случае, если argument pzErr не является NULL, * тогда (*pzErr) может быть установлен так, чтобы указывать на buffer, содержащий сообщение об ошибке на английском языке в формате utf-8 * с нулевым завершением. Ответственность * за освобождение этого buffer с помощью sqlite3_free() лежит на вызывающем object.

* Начните добавлять изменения в object группы изменений.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3changegroup_change_begin`](../db.lm2#L25368):**

```lm2
db\sql\sqlite3\sqlite3changegroup_change_begin(input_arg1 input_eOp input_zTab input_bIndirect input_pzErr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:242389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L242389) · [sqlite3.h:13492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13492) · [sqlite3.h:13536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13536)


<a id="method-capi_498376190cb29b1e"></a>
## `sqlite3changegroup_change_blob`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_changegroup` | — |
| `arg2` | `int` | — |
| `arg3` | `int` | — |
| `pVal` | `const_void_ptr` | — |
| `nVal` | `int` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3changegroup_change_blob ( sqlite3_changegroup * , int , int , const void * pVal , int nVal )
```

* CAPI3REF: добавление объекта в группу изменений * * Эта function аналогична sqlite3changegroup_change_int64(). Он конфигурирует * текущие накопленные изменения с помощью значения blob вместо integer 64-bit *. parameter pVal указывает на buffer, содержащий большой двоичный объект. parameter * nVal — размер blob в byte.

* Настройте изменение, которое в настоящее время находится в стадии разработки, с помощью значения большого двоичного объекта.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3changegroup_change_blob`](../db.lm2#L25427):**

```lm2
db\sql\sqlite3\sqlite3changegroup_change_blob(input_arg1 input_arg2 input_arg3 input_pVal input_nVal)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:242569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L242569) · [sqlite3.h:13614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13614) · [sqlite3.h:13622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13622)


<a id="method-capi_6901362ece7ab082"></a>
## `sqlite3changegroup_change_double`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_changegroup` | — |
| `arg2` | `int` | — |
| `arg3` | `int` | — |
| `arg4` | `double` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3changegroup_change_double ( sqlite3_changegroup * , int , int , double )
```

* CAPI3REF: добавьте double в группу изменений * * Эта function аналогична sqlite3changegroup_change_int64(). За исключением того, что * оно настраивает создаваемое в данный момент изменение с реальным значением * вместо integer 64-bit.

* Настройте изменение, которое в настоящее время находится в стадии разработки, с реальной ценностью.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3changegroup_change_double`](../db.lm2#L25446):**

```lm2
db\sql\sqlite3\sqlite3changegroup_change_double(input_arg1 input_arg2 input_arg3 input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:242521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L242521) · [sqlite3.h:13591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13591) · [sqlite3.h:13598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13598)


<a id="method-capi_3eb5bfbaa0183d53"></a>
## `sqlite3changegroup_change_finish`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_changegroup` | — |
| `bDiscard` | `int` | — |
| `pzErr` | `@@char` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3changegroup_change_finish ( sqlite3_changegroup * , int bDiscard , char * * pzErr )
```

* CAPI3REF: завершить добавление по одному изменений в группу изменений. * * Эту function можно вызвать только после успешного вызова * sqlite3changegroup_change_begin(). В противном случае это ошибка SQLITE_MISUSE. * * Если parameter bDiscard ненулевой, то текущее изменение просто * отбрасывается. В этом случае эта function всегда завершается успешно и возвращает SQLITE_OK *. * * Если parameter bDiscard равен нулю, то предпринимается попытка добавить * текущее изменение в группу изменений. Предполагая, что группа изменений настроена на * создание набора изменений (а не набора исправлений), для этого необходимо, чтобы: * * * Если изменение представляет собой INSERT или DELETE, то значение должно быть указано * для всех столбцов новой.* или старой.* record соответственно. * * * Если изменение представляет собой record UPDATE, то значения должны быть указаны * для столбцов PRIMARY KEY  старой.* record, но не должны указываться * для столбцов PRIMARY KEY  новой.* record. * * * Если изменение представляет собой record UPDATE, то для каждого столбца, отличного от PRIMARY KEY * , в старой record.*, для которого было указано значение, * значение также должно быть указано для того же столбца в новой record.*. * Аналогично, для каждого столбца, отличного от PK, в старой record.*, для которого * значение не указано, значение не должно быть указано для того же * столбца в новой record.*. * * * Все значения, указанные для столбцов PRIMARY KEY , не должны быть NULL. * * В противном случае это ошибка. * * Если группа изменений уже содержит изменение для той же строки (идентифицированное * столбцами PRIMARY KEY ), то текущее изменение объединяется с * существующим изменением таким же образом, как для sqlite3changegroup_add(). * * Для набора исправлений применяются все вышеперечисленные правила, за исключением того, что не имеет значения * предоставлены ли значения для столбцов record old.*, отличных от PK, * для изменений UPDATE или DELETE. Это означает, что код, используемый для создания * набора изменений с использованием API sqlite3changegroup_change_xxx(), также может * использоваться для создания наборов исправлений. * * Если вызов успешен, возвращается SQLITE_OK. В противном случае, * если возникает ошибка, возвращается error code SQLite. Если возвращается ошибка и * parameter pzErr не равен NULL, то (*pzErr) можно установить так, чтобы он указывал на buffer, * содержащий сообщение об ошибке на английском языке, заканчивающееся нулем, в кодировке utf-8. * Ответственность за освобождение buffer сообщений об ошибках в конечном итоге * с помощью sqlite3_free() лежит на вызывающей стороне.

* Завершить любое изменение, создаваемое в данный момент object группы изменений.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3changegroup_change_finish`](../db.lm2#L25517):**

```lm2
db\sql\sqlite3\sqlite3changegroup_change_finish(input_arg1 input_bDiscard input_pzErr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:242595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L242595) · [sqlite3.h:13626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13626) · [sqlite3.h:13675](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13675)


<a id="method-capi_5e60b5306dcf627a"></a>
## `sqlite3changegroup_change_int64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_changegroup` | — |
| `bNew` | `int` | — |
| `iCol` | `int` | — |
| `iVal` | `sqlite3_int64` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3changegroup_change_int64 ( sqlite3_changegroup * , int bNew , int iCol , sqlite3_int64 iVal )
```

* CAPI3REF: Добавьте битовое integer 64 в группу изменений. * * Эту function можно вызывать только между успешным вызовом * sqlite3changegroup_change_begin() и соответствующим * вызовом sqlite3changegroup_change_finish(). Если он вызывается в любое * другое время, это ошибка SQLITE_MISUSE. Вызов этой function * определяет integer значение 64, которое будет использоваться в текущем * изменении, добавляемом в object группы изменений, передаваемый в качестве первого argument. * * Второй parameter, bNew, указывает, должно ли значение быть частью * новой.* (если bNew не равно нулю) или старой.* (если bNew равно нулю) record * создаваемого изменения. Если это не соответствует type изменения, * указанному предыдущим вызовом sqlite3changegroup_change_begin() (т.е. * старому.* значению для изменения SQLITE_INSERT или новому.* значению * для SQLITE_DELETE), то возвращается SQLITE_ERROR. * * Третий parameter указывает столбец старой.* или новой.* record, частью которой * будет значение. Если указанная таблица имеет явный * первичный ключ, то это index столбца таблицы, пронумерованный от 0 в порядке, * указанном в операторе CREATE TABLE . Или, если в таблице используется * неявный ключ идентификатора строки, то столбец 0 является идентификатором строки, а явные столбцы * нумеруются, начиная с 1. Если parameter iCol меньше 0 или больше * index последнего столбца в таблице, возвращается SQLITE_RANGE. * * Четвертый parameter — это integer значение, которое будет использоваться как часть старой.* или * новой.* record. * * Если этот вызов успешен, возвращается SQLITE_OK. В противном случае, если возникает ошибка *, возвращается error code SQLite.

* Настройте изменение, находящееся в стадии разработки, с помощью integer значения.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3changegroup_change_int64`](../db.lm2#L25466):**

```lm2
db\sql\sqlite3\sqlite3changegroup_change_int64(input_arg1 input_bNew input_iCol input_iVal)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:242481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L242481) · [sqlite3.h:13544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13544) · [sqlite3.h:13575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13575)


<a id="method-capi_25d9f9da26106d93"></a>
## `sqlite3changegroup_change_null`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_changegroup` | — |
| `arg2` | `int` | — |
| `arg3` | `int` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3changegroup_change_null ( sqlite3_changegroup * , int , int )
```

* CAPI3REF: добавьте NULL в группу изменений * * Эта function аналогична sqlite3changegroup_change_int64(). За исключением того, что * оно настраивает разрабатываемое в настоящее время изменение со значением NULL * вместо битового integer 64.

* Настройте изменение, находящееся в стадии разработки, с нулевым значением.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3changegroup_change_null`](../db.lm2#L25385):**

```lm2
db\sql\sqlite3\sqlite3changegroup_change_null(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:242502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L242502) · [sqlite3.h:13582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13582) · [sqlite3.h:13589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13589)


<a id="method-capi_eb98eeb0137f011e"></a>
## `sqlite3changegroup_change_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_changegroup` | — |
| `arg2` | `int` | — |
| `arg3` | `int` | — |
| `pVal` | `const_char_ptr` | — |
| `nVal` | `int` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3changegroup_change_text ( sqlite3_changegroup * , int , int , const char * pVal , int nVal )
```

* CAPI3REF: добавление текстового значения в группу изменений * * Эта function аналогична sqlite3changegroup_change_int64(). Он конфигурирует * текущие накопленные изменения с помощью текстового значения вместо 64-битного * integer. parameter pVal указывает на buffer, содержащий текст, закодированный с помощью *utf-8. parameter nVal может быть либо размером текстового значения в byte, либо * в противном случае отрицательным значением, и в этом случае buffer, на который указывает pVal, предполагается, * заканчивающийся нулем.

* Настройте изменение, находящееся в стадии разработки, с помощью текстового значения.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3changegroup_change_text`](../db.lm2#L25406):**

```lm2
db\sql\sqlite3\sqlite3changegroup_change_text(input_arg1 input_arg2 input_arg3 input_pVal input_nVal)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:242542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L242542) · [sqlite3.h:13600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13600) · [sqlite3.h:13610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13610)


<a id="method-capi_4bb73412a4a2d046"></a>
## `sqlite3changegroup_config`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_changegroup` | — |
| `arg2` | `int` | — |
| `pArg` | `@` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3changegroup_config ( sqlite3_changegroup * , int , void * pArg )
```

* CAPI3REF: Настройте object группы изменений * * Настройте object группы изменений, передаваемый в качестве первого argument. * В настоящее время единственным допустимым значением второго parameter является * [SQLITE_CHANGEGROUP_CONFIG_PATCHSET].

* Настройте object группы изменений.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3changegroup_config`](../db.lm2#L25482):**

```lm2
db\sql\sqlite3\sqlite3changegroup_config(input_arg1 input_arg2 input_pArg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:241812](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L241812) · [sqlite3.h:13455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13455) · [sqlite3.h:13462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13462)


<a id="method-capi_437514c827c5037a"></a>
## `sqlite3changegroup_delete`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_changegroup` | — |

```c
SQLITE_API void sqlite3changegroup_delete ( sqlite3_changegroup * )
```

* CAPI3REF: удалить object группы изменений * DESTRUCTOR: sqlite3_changegroup

* Удалить object группы изменений.

**Нативный результат:** `void`.

**Форма вызова [`sqlite3changegroup_delete`](../db.lm2#L29063):**

```lm2
db\sql\sqlite3\sqlite3changegroup_delete(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:241944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L241944) · [sqlite3.h:12691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12691) · [sqlite3.h:12695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12695)


<a id="method-capi_727374fec09cac73"></a>
## `sqlite3changegroup_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pp` | `@@sqlite3_changegroup` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3changegroup_new ( sqlite3_changegroup * * pp )
```

* CAPI3REF: Создать новый object группы изменений * CONSTRUCTOR: sqlite3_changegroup * * object sqlite3_changegroup используется для объединения двух или более наборов изменений * (или наборов исправлений) в один набор изменений (или набор исправлений). Один object группы изменений* может объединять наборы изменений или наборы исправлений, но не оба сразу. Выходные данные * всегда имеют тот же format, что и входные. * * В случае успеха эта function возвращает SQLITE_OK и заполняет (*pp) pointer на новый object sqlite3_changegroup перед возвратом. Вызывающий * должен в конечном итоге освободить возвращенный object, вызвав * sqlite3changegroup_delete(). В случае возникновения ошибки возвращается error code SQLite * (т. е. SQLITE_NOMEM), а для *pp устанавливается значение NULL. * * Обычный шаблон использования object sqlite3_changegroup следующий: * * <ul> * <li> Он создается с помощью вызова sqlite3changegroup_new(). * * <li> Ноль или несколько наборов изменений (или наборов патчей) добавляются к object * путем вызова sqlite3changegroup_add(). * * <li> . Результат объединения всех входных наборов изменений получается * приложением посредством вызова sqlite3changegroup_output(). * * <li> The object удаляется с помощью вызова sqlite3changegroup_delete(). * </ul> * * Любое количество вызовов add() и output() может быть сделано между вызовами * new() и delete() и в любом порядке. * * Помимо обычных function sqlite3changegroup_add() и * sqlite3changegroup_output(), также доступны потоковые * версии sqlite3changegroup_add_strm() и sqlite3changegroup_output_strm().

* Выделите новый, пустой sqlite3_changegroup.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3changegroup_new`](../db.lm2#L28758):**

```lm2
db\sql\sqlite3\sqlite3changegroup_new(input_pp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:241796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L241796) · [sqlite3.h:12483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12483) · [sqlite3.h:12519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12519)


<a id="method-capi_ca3450039d05d6c3"></a>
## `sqlite3changegroup_output`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_changegroup` | — |
| `pnData` | `@int` | [out] Размер выходного buffer в bytes |
| `ppData` | `@@` | [out] Pointer на выходной buffer |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3changegroup_output ( sqlite3_changegroup * , int * pnData , void * * ppData )
```

* CAPI3REF: Получить составной набор изменений из группы изменений. * METHOD: sqlite3_changegroup * * Получить buffer, содержащий набор изменений (или набор исправлений), * представляющий текущее содержимое группы изменений. Если входные данные группы изменений * сами по себе были наборами изменений, то выходные данные являются набором изменений. Или, если входные данные * были наборами исправлений, выходные данные также являются набором исправлений. * * Как и в случае с выводом function sqlite3session_changeset() и * sqlite3session_patchset(), все изменения, относящиеся к одной * таблице, группируются вместе в выводе этой function. Таблицы отображаются * в том же порядке, что и для самого первого набора изменений, добавленного в группу изменений. * Если второй или последующие наборы изменений, добавленные в группу изменений, содержат * изменения для таблиц, которых нет в первом наборе изменений, они * добавляются в конец выходного набора изменений, опять же в том порядке, * в котором они впервые встречаются. * * При возникновении ошибки возвращается error code SQLite, а выходным * переменным (*pnData) и (*ppData) присваивается значение 0. В противном случае возвращается SQLITE_OK *, а выходным переменным присваиваются размер и * pointer на output buffer соответственно. В этом случае * ответственность за освобождение buffer лежит на вызывающем * вызове sqlite3_free().

* Получить buffer, содержащий набор изменений, представляющий конкатенацию
* из всех ревизий, добавленных в группу на данный момент.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3changegroup_output`](../db.lm2#L25535):**

```lm2
db\sql\sqlite3\sqlite3changegroup_output(input_arg1 input_pnData input_ppData)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:241902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L241902) · [sqlite3.h:12660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12660) · [sqlite3.h:12685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12685) · [sqlite3.c:13008](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13008) · [sqlite3.c:13009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13009)


<a id="method-capi_a92f59441818cabf"></a>
## `sqlite3changegroup_output_strm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_changegroup` | — |
| `xOutput` | `sqlite3changegroup_output_strm_xOutput_callback` | — |
| `pOut` | `@` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3changegroup_output_strm ( sqlite3_changegroup * , int ( * xOutput ) ( void * pOut , const void * pData , int nData ) , void * pOut )
```

* Потоковые версии changegroup_output().

**Нативный результат:** `int`.

**Форма вызова [`sqlite3changegroup_output_strm`](../db.lm2#L25600):**

```lm2
db\sql\sqlite3\sqlite3changegroup_output_strm(input_arg1 input_xOutput input_pOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:241933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L241933) · [sqlite3.h:13403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13403)


<a id="method-capi_b20764d7b0196c9b"></a>
## `sqlite3changegroup_schema`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_changegroup` | — |
| `arg2` | `@sqlite3` | Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним. |
| `zDb` | `const_char_ptr` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3changegroup_schema ( sqlite3_changegroup * , sqlite3 * , const char * zDb )
```

* CAPI3REF: добавление схемы в группу изменений. * METHOD: sqlite3_changegroup_schema * * Этот method может использоваться для опционального применения правила, согласно которому наборы изменений, * добавленные в handle группы изменений, должны соответствовать схеме базы данных zDb * ("main", "temp",  или имени присоединенной базы данных). Если * sqlite3changegroup_add() вызывается для добавления набора изменений, * несовместимого с настроенной схемой, возвращается SQLITE_SCHEMA, а object группы изменений * остается в неопределенном состоянии. * * Схема набора изменений считается совместимой со схемой базы данных * так же, как и для sqlite3changeset_apply(). В частности, для каждой * таблицы в наборе изменений существует таблица базы данных с: * * <ul> * <li> Именем, указанным в наборе изменений, * <li> как минимум с таким же количеством столбцов, как записано в наборе изменений, и * <li> столбцами первичного ключа в той же позиции, что записано в * наборе изменений. * </ul> * * Выходные данные object группы изменений всегда имеют ту же схему, что и * база данных, назначенная с помощью этой function. В тех случаях, когда наборы изменений, переданные * в sqlite3changegroup_add(), содержат меньше столбцов, чем соответствующая таблица * в схеме базы данных, они заполняются с использованием значений столбцов по умолчанию * из схемы базы данных. Это позволяет комбинировать * наборы изменений, которые имеют разное количество столбцов для одной таблицы * внутри группы изменений, при условии, что в остальном они совместимы.

* Предоставьте схему базы данных object группы изменений.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3changegroup_schema`](../db.lm2#L25570):**

```lm2
db\sql\sqlite3\sqlite3changegroup_schema(input_arg1 input_arg2 input_zDb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:241839](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L241839) · [sqlite3.h:12521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12521) · [sqlite3.h:12551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12551) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_a391710a1a3d9a07"></a>
## `sqlite3changeset_apply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | Применить изменение к "main" db этого handle |
| `nChangeset` | `int` | Размер changeset в bytes |
| `pChangeset` | `@` | Blob changeset |
| `xFilter` | `sqlite3changeset_apply_xFilter_callback` | — |
| `xConflict` | `sqlite3changeset_apply_xConflict_callback` | — |
| `pCtx` | `@` | Первый аргумент, передаваемый xConflict |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3changeset_apply ( sqlite3 * db , int nChangeset , void * pChangeset , int ( * xFilter ) ( void * pCtx , const char * zTab ) , int ( * xConflict ) ( void * pCtx , int eConflict , sqlite3_changeset_iter * p ) , void * pCtx )
```

* CAPI3REF: применить набор изменений к базе данных * * Применить набор изменений или набор исправлений к базе данных. Эти function пытаются * обновить базу данных "main", подключенную к обработке базы данных, с изменениями, найденными в * наборе изменений, переданном через второй и третий argument. * * Все изменения, сделанные этими function, заключаются в транзакцию точки сохранения. * Если возникает какая-либо другая ошибка (кроме сбоя ограничения при попытке * записи в целевую базу данных), то транзакция точки сохранения * откатывается, восстанавливая целевую базу данных в ее исходное состояние, и возвращается * error code SQLite. Кроме того, начиная с версии 3.51.0, * an error code и сообщение об ошибке, доступ к которым можно получить с помощью API * [sqlite3_errcode()] и [sqlite3_errmsg()] *, остаются в handle базы данных. * * Четвертый argument (xFilter), передаваемый этим function, — это "filter * callback". Можно передать NULL, и в этом случае все изменения в * наборе изменений будут применены к базе данных. Для sqlite3changeset_apply() и * sqlite3_changeset_apply_v2(), если это не NULL, то он вызывается один раз * для каждой таблицы, на которую внесено хотя бы одно изменение в наборе изменений. В этом * случае имя таблицы передается в качестве второго argument, а копия * pointer context передается в качестве шестого argument для apply() или apply_v2() * в качестве первого. Если "filter callback" возвращает ноль, то попытка * применить какие-либо изменения к таблице не предпринимается. В противном случае, если return value * не равно нулю, будут предприняты все изменения, связанные с таблицей. * * Для sqlite3_changeset_apply_v3() callback xFilter вызывается один раз * для каждого изменения. Вторым argument в этом случае является sqlite3_changeset_iter *, который можно запросить с помощью обычных API для получения подробной * информации о текущем изменении. Если в этом случае "filter callback" возвращает ноль, то * попытка применить текущее изменение не предпринимается. Если возвращается ненулевое значение, применяется изменение *. * * Для каждой таблицы, которая не исключена callback фильтра, эта function * проверяет, содержит ли целевая база данных совместимую таблицу. Таблица * считается совместимой, если выполняются все следующие условия: * * <ul> * <li>  Таблица имеет то же имя, что и имя, записанное в * наборе изменений, и * <li> Таблица имеет по крайней мере столько столбцов, сколько записано в * наборе изменений, и * <li> Таблица имеет столбцы первичного ключа в той же позиции, что * записано в наборе изменений. * </ul> * * Если совместимой таблицы нет, это не является ошибкой, но никакие * изменения, связанные с таблицей, не применяются. Предупреждающее сообщение выдается * через механизм sqlite3_log() с error code SQLITE_SCHEMA. Для каждой таблицы в наборе изменений выдается не более * одного такого предупреждения. * * Для каждого изменения, для которого существует совместимая таблица, предпринимается попытка * изменить содержимое таблицы в соответствии с каждым изменением UPDATE, INSERT  или DELETE *, которое не исключено callback фильтра. Если изменение невозможно * применить чисто, может быть вызвана function обработчика конфликтов, переданная в качестве пятого argument * в sqlite3changeset_apply(). Описание того, * когда именно вызывается обработчик конфликтов для каждого type изменений, приведено ниже. * * В отличие от argument xFilter, xConflict не может быть передан NULL. Результаты * передачи чего-либо, кроме допустимого pointer function, в качестве argument xConflict * не определены. * * Каждый раз, когда вызывается function обработчика конфликтов, она должна возвращать один * из [SQLITE_CHANGESET_OMIT], [SQLITE_CHANGESET_ABORT] или * [SQLITE_CHANGESET_REPLACE]. SQLITE_CHANGESET_REPLACE может быть возвращен только * если второй argument, переданный в обработчик конфликта, * является либо SQLITE_CHANGESET_DATA, либо SQLITE_CHANGESET_CONFLICT. Если обработчик конфликтов * возвращает недопустимое значение, все уже сделанные изменения откатываются, и * вызов sqlite3changeset_apply() возвращает SQLITE_MISUSE. Различные * действия выполняются sqlite3changeset_apply() в зависимости от значения, * возвращаемого каждым вызовом function обработчика конфликтов. Обратитесь к * документации по трем * [SQLITE_CHANGESET_OMIT|доступным return value] для получения подробной информации. * * <dl> * <dt>DELETE Changes<dd> * Для каждого изменения DELETE function проверяет, содержит ли целевая база данных * строку с тем же значением (или значениями) первичного ключа, что и * исходные значения строк, хранящиеся в наборе изменений. Если это так, и значения, * хранящиеся во всех столбцах, не являющихся первичными ключами, также совпадают со значениями, хранящимися в * наборе изменений, строка удаляется из целевой базы данных. * * Если найдена строка с совпадающими значениями первичного ключа, но одно или несколько * field непервичного ключа содержат значение, отличное от исходного * значения строки, сохраненного в наборе изменений, * вызывается function обработчика конфликтов с [SQLITE_CHANGESET_DATA] в качестве второго argument. Если * таблица базы данных имеет больше столбцов, чем записано в наборе изменений, * только значения этих field, не являющихся первичными ключами, сравниваются с * текущим содержимым базы данных - любые конечные столбцы таблицы базы данных * игнорируются. * * Если в базе данных не найдена строка с совпадающими значениями первичного ключа, * вызывается function обработчика конфликтов с [SQLITE_CHANGESET_NOTFOUND] *, переданным в качестве второго argument. * * Если предпринята попытка операции DELETE, но SQLite возвращает SQLITE_CONSTRAINT * (что может произойти только в случае нарушения ограничения внешнего ключа), * вызывается function обработчика конфликтов с [SQLITE_CHANGESET_CONSTRAINT] *, переданным в качестве второго argument. Сюда входит случай, когда попытка операции DELETE * предпринимается, поскольку более ранний вызов function обработчика конфликтов * вернул [SQLITE_CHANGESET_REPLACE]. * * <dt>INSERT Changes<dd> * Для каждого изменения INSERT * делается попытка вставить новую строку в база данных. Если строка набора изменений содержит меньше field, чем * таблица базы данных, конечные field заполняются значениями * по умолчанию. * * Если попытка вставки строки не удалась, поскольку база данных уже * содержит строку с теми же значениями первичного ключа, вызывается function обработчика конфликтов * со вторым argument, установленным в * [SQLITE_CHANGESET_CONFLICT]. * * Если попытка вставить строку не удалась из-за нарушения какого-либо другого ограничения * (например, не NULL или UNIQUE), function обработчика конфликтов * вызывается со вторым argument, установленным в [SQLITE_CHANGESET_CONSTRAINT]. * Сюда входит случай, когда операция INSERT повторяется, поскольку * более ранний вызов function обработчика конфликтов вернул * [SQLITE_CHANGESET_REPLACE]. * * <dt>UPDATE Changes<dd> * Для каждого изменения UPDATE function проверяет, содержит ли целевая база данных * строку с тем же значением (или значениями) первичного ключа, что и * исходные значения строк, хранящиеся в наборе изменений. Если это так, и значения *, хранящиеся во всех измененных столбцах непервичного ключа, также совпадают со значениями, * хранящимися в наборе изменений, строка обновляется в целевой базе данных. * * Если найдена строка с совпадающими значениями первичного ключа, но одно или несколько * измененных field непервичного ключа содержат значение, отличное от * исходного значения строки, хранящегося в наборе изменений, вызывается function обработчика конфликтов * с [SQLITE_CHANGESET_DATA] в качестве второго argument. Поскольку * изменения UPDATE содержат только значения для field, не являющихся первичными ключами, которые * подлежат изменению, только эти field должны соответствовать исходным значениям, * чтобы избежать callback обработчика конфликтов SQLITE_CHANGESET_DATA. * * Если в базе данных не найдена строка с совпадающими значениями первичного ключа, * вызывается function обработчика конфликтов с [SQLITE_CHANGESET_NOTFOUND] *, переданным в качестве второго argument. * * Если предпринята попытка операции UPDATE, но SQLite возвращает * SQLITE_CONSTRAINT, вызывается function обработчика конфликтов с * [SQLITE_CHANGESET_CONSTRAINT], переданным в качестве второго argument. * Сюда входит случай, когда операция UPDATE предпринята после * возврата более раннего вызова function обработчика конфликтов * [SQLITE_CHANGESET_REPLACE]. * </dl> * * . Безопасно выполнять операторы SQL, включая те, которые записывают * таблицу, к которой относится callback, из callback xConflict. * Это можно использовать для дальнейшей настройки стратегии разрешения * конфликтов приложения. * * Если выходные parameter (ppRebase) и (pnRebase) не NULL и * входные данные представляют собой набор изменений (а не набор исправлений), то sqlite3changeset_apply_v2() * может установить (*ppRebase) так, чтобы он указывал на "rebase", который можно использовать с * sqlite3_rebaser buffer API перед возвратом. В этом случае (*pnRebase)* устанавливается размер buffer в byte. Вызывающая сторона * несет ответственность за освобождение любого такого buffer с помощью sqlite3_free(). buffer * выделяется и заполняется только в том случае, если при применении набора исправлений * возник один или несколько конфликтов. Дополнительную информацию см. в комментариях к API sqlite3_rebaser *. * * Поведение sqlite3changeset_apply_v2() и его потокового эквивалента * можно изменить, передав комбинацию * [SQLITE_CHANGESETAPPLY_NOSAVEPOINT | поддерживаемые flag] в качестве девятого parameter. * * Обратите внимание, что sqlite3changeset_apply_v2() API  все еще является экспериментальным * и поэтому может быть изменен.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3changeset_apply`](../db.lm2#L27072):**

```lm2
db\sql\sqlite3\sqlite3changeset_apply(input_db input_nChangeset input_pChangeset input_xFilter input_xConflict input_pCtx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:12697](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12697) · [sqlite3.h:12867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12867) · [sqlite3.c:13189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13189) · [sqlite3.c:13190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13190) · [sqlite3.c:13191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13191) · [sqlite3.c:13201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13201)


<a id="method-capi_fb4bab4136f11582"></a>
## `sqlite3changeset_apply_strm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | Применить изменение к "main" db этого handle |
| `xInput` | `sqlite3changeset_apply_strm_xInput_callback` | Входная функция |
| `pIn` | `@` | Первый arg для xInput |
| `xFilter` | `sqlite3changeset_apply_strm_xFilter_callback` | — |
| `xConflict` | `sqlite3changeset_apply_strm_xConflict_callback` | — |
| `pCtx` | `@` | Первый аргумент, передаваемый xConflict |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3changeset_apply_strm ( sqlite3 * db , int ( * xInput ) ( void * pIn , void * pData , int * pnData ) , void * pIn , int ( * xFilter ) ( void * pCtx , const char * zTab ) , int ( * xConflict ) ( void * pCtx , int eConflict , sqlite3_changeset_iter * p ) , void * pCtx )
```

* CAPI3REF: Потоковые версии function API. * * Шесть потоковых function API xxx_strm()  служат целям, аналогичным * соответствующим непотоковым function API: * * <table border=1 style="margin-left:8ex;margin-right:8ex"> * <tr><th>Потоковая function<th>Непоточный эквивалент</th> * <tr><td>sqlite3changeset_apply_strm<td>[sqlite3changeset_apply] * <tr><td>sqlite3changeset_apply_strm_v2<td>[sqlite3changeset_apply_v2] * <tr><td>sqlite3changeset_concat_strm<td>[sqlite3changeset_concat] * <tr><td>sqlite3changeset_invert_strm<td>[sqlite3changeset_invert] * <tr><td>sqlite3changeset_start_strm<td>[sqlite3changeset_start] * <tr><td>sqlite3session_changeset_strm<td>[sqlite3session_changeset] * <tr><td>sqlite3session_patchset_strm<td>[sqlite3session_patchset] * </table> * * Непотоковые function, которые принимают наборы изменений (или наборы исправлений) в качестве входных данных * требуют, чтобы весь набор изменений хранился в одном buffer в memory. * Аналогично, те, которые возвращают набор изменений или патчей, делают это, * возвращая pointer на один большой buffer, выделенный с помощью sqlite3_malloc(). * Обычно это удобно. Однако если приложению, работающему в * среде с малым объемом memory, требуется обрабатывать очень большие наборы изменений, * большие непрерывные выделения memory могут стать обременительными. * * Чтобы избежать этой проблемы, вместо одного большого buffer входные данные * передаются потоковым function API посредством callback, которую * вызывает модуль сеансов для постепенного запроса входных данных * по мере необходимости. Во всех случаях пара parameter function API, таких как * * * int nChangeset, * void *pChangeset, * * * , заменяется на: * * * int (*xInput)(void *pIn, void *pData, int *pnData), * void *pIn, * * * Каждый раз, когда модуль сеансов вызывает callback xInput, первый передаваемый argument * является копией предоставленного pointer context pIn. Второй argument *, pData, указывает на размер buffer (*pnData) в byte. Предполагая, что ошибка * не возникает, method xInput должен скопировать до (*pnData) byte данных * в buffer и установить (*pnData) фактическое количество скопированных * byte перед возвратом SQLITE_OK. Если вход полностью исчерпан, (*pnData) * должен быть установлен в ноль, чтобы указать это. Или, в случае возникновения ошибки, должен быть возвращен error code SQLite*. Во всех случаях, если callback xInput возвращает * ошибку, вся обработка прекращается, и потоковая function API * возвращает копию error code вызывающему объекту. * * В случае sqlite3changeset_start_strm() callback xInput может быть * вызван модулем сеансов в любой момент времени существования * iterator. Если такой callback xInput возвращает ошибку, iterator * входит в состояние ошибки, в результате чего все последующие вызовы function iterator * немедленно завершаются с ошибкой с тем же error code, который был возвращен xInput. * * Аналогично, потоковые function API, которые возвращают наборы изменений (или наборы исправлений), * возвращают их частями с помощью callback, а не через * pointer на один большой buffer. В этом случае пара parameter, * таких как: * * * int *pnChangeset, * void **ppChangeset, * * * , заменяется на: * * * int (*xOutput)(void *pOut, const void *pData, int nData), * void *pOut * * *  callback xOutput вызывается ноль или более раз для возврата * данных в приложение. Первый parameter, передаваемый каждому вызову, представляет собой копию pointer * pOut, предоставленного приложением. Второй parameter, pData, * указывает на buffer размером nData в byte, содержащий фрагмент возвращаемых * выходных данных. Если callback xOutput успешно обрабатывает * предоставленные данные, он должен вернуть SQLITE_OK, указывая на успех. В противном случае * он должен вернуть какой-либо другой error code SQLite. В этом случае обработка * немедленно прекращается, и потоковая function API возвращает копию * error code xOutput приложению. * * Модуль сеансов никогда не вызывает callback xOutput, если для третьего parameter * установлено значение меньше или равное нулю. Кроме этого, * не предоставляется никаких гарантий относительно размера возвращаемых фрагментов данных.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3changeset_apply_strm`](../db.lm2#L27673):**

```lm2
db\sql\sqlite3\sqlite3changeset_apply_strm(input_db input_xInput input_pIn input_xFilter input_xConflict input_pCtx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:13225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13225) · [sqlite3.h:13315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13315) · [sqlite3.c:13637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13637) · [sqlite3.c:13649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13649) · [sqlite3.c:13639](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13639) · [sqlite3.c:13638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13638)


<a id="method-capi_9715fb4863f9bb44"></a>
## `sqlite3changeset_apply_v2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | Применить изменение к "main" db этого handle |
| `nChangeset` | `int` | Размер changeset в bytes |
| `pChangeset` | `@` | Blob changeset |
| `xFilter` | `sqlite3changeset_apply_v2_xFilter_callback` | — |
| `xConflict` | `sqlite3changeset_apply_v2_xConflict_callback` | — |
| `pCtx` | `@` | Первый аргумент, передаваемый xConflict |
| `ppRebase` | `@@` | — |
| `pnRebase` | `@int` | [out] Данные rebase |
| `flags` | `int` | Flags SESSION_CHANGESETAPPLY_* |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3changeset_apply_v2 ( sqlite3 * db , int nChangeset , void * pChangeset , int ( * xFilter ) ( void * pCtx , const char * zTab ) , int ( * xConflict ) ( void * pCtx , int eConflict , sqlite3_changeset_iter * p ) , void * pCtx , void * * ppRebase , int * pnRebase , int flags )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3changeset_apply_v2`](../db.lm2#L27022):**

```lm2
db\sql\sqlite3\sqlite3changeset_apply_v2(input_db input_nChangeset input_pChangeset input_xFilter input_xConflict input_pCtx input_ppRebase input_pnRebase input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:12882](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12882) · [sqlite3.c:13204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13204) · [sqlite3.c:13218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13218) · [sqlite3.c:13205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13205) · [sqlite3.c:13206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13206) · [sqlite3.c:13216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13216) · [sqlite3.c:13217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13217)


<a id="method-capi_b9b94555b853dfc4"></a>
## `sqlite3changeset_apply_v2_strm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | Применить изменение к "main" db этого handle |
| `xInput` | `sqlite3changeset_apply_v2_strm_xInput_callback` | Входная функция |
| `pIn` | `@` | Первый arg для xInput |
| `xFilter` | `sqlite3changeset_apply_v2_strm_xFilter_callback` | — |
| `xConflict` | `sqlite3changeset_apply_v2_strm_xConflict_callback` | — |
| `pCtx` | `@` | Первый аргумент, передаваемый xConflict |
| `ppRebase` | `@@` | — |
| `pnRebase` | `@int` | — |
| `flags` | `int` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3changeset_apply_v2_strm ( sqlite3 * db , int ( * xInput ) ( void * pIn , void * pData , int * pnData ) , void * pIn , int ( * xFilter ) ( void * pCtx , const char * zTab ) , int ( * xConflict ) ( void * pCtx , int eConflict , sqlite3_changeset_iter * p ) , void * pCtx , void * * ppRebase , int * pnRebase , int flags )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3changeset_apply_v2_strm`](../db.lm2#L27699):**

```lm2
db\sql\sqlite3\sqlite3changeset_apply_v2_strm(input_db input_xInput input_pIn input_xFilter input_xConflict input_pCtx input_ppRebase input_pnRebase input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:13330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13330) · [sqlite3.c:13652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13652) · [sqlite3.c:13664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13664) · [sqlite3.c:13654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13654) · [sqlite3.c:13653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13653)


<a id="method-capi_72c0973cb270bed6"></a>
## `sqlite3changeset_apply_v3`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | Применить изменение к "main" db этого handle |
| `nChangeset` | `int` | Размер changeset в bytes |
| `pChangeset` | `@` | Blob changeset |
| `xFilter` | `sqlite3changeset_apply_v3_xFilter_callback` | — |
| `xConflict` | `sqlite3changeset_apply_v3_xConflict_callback` | — |
| `pCtx` | `@` | Первый аргумент, передаваемый xConflict |
| `ppRebase` | `@@` | — |
| `pnRebase` | `@int` | [out] Данные rebase |
| `flags` | `int` | Flags SESSION_CHANGESETAPPLY_* |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3changeset_apply_v3 ( sqlite3 * db , int nChangeset , void * pChangeset , int ( * xFilter ) ( void * pCtx , sqlite3_changeset_iter * p ) , int ( * xConflict ) ( void * pCtx , int eConflict , sqlite3_changeset_iter * p ) , void * pCtx , void * * ppRebase , int * pnRebase , int flags )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3changeset_apply_v3`](../db.lm2#L27048):**

```lm2
db\sql\sqlite3\sqlite3changeset_apply_v3(input_db input_nChangeset input_pChangeset input_xFilter input_xConflict input_pCtx input_ppRebase input_pnRebase input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:12899](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12899) · [sqlite3.c:13221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13221) · [sqlite3.c:13235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13235) · [sqlite3.c:13222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13222) · [sqlite3.c:13223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13223) · [sqlite3.c:13233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13233) · [sqlite3.c:13234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13234)


<a id="method-capi_595edb9f3f6503cf"></a>
## `sqlite3changeset_apply_v3_strm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | Применить изменение к "main" db этого handle |
| `xInput` | `sqlite3changeset_apply_v3_strm_xInput_callback` | Входная функция |
| `pIn` | `@` | Первый arg для xInput |
| `xFilter` | `sqlite3changeset_apply_v3_strm_xFilter_callback` | — |
| `xConflict` | `sqlite3changeset_apply_v3_strm_xConflict_callback` | — |
| `pCtx` | `@` | Первый аргумент, передаваемый xConflict |
| `ppRebase` | `@@` | — |
| `pnRebase` | `@int` | — |
| `flags` | `int` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3changeset_apply_v3_strm ( sqlite3 * db , int ( * xInput ) ( void * pIn , void * pData , int * pnData ) , void * pIn , int ( * xFilter ) ( void * pCtx , sqlite3_changeset_iter * p ) , int ( * xConflict ) ( void * pCtx , int eConflict , sqlite3_changeset_iter * p ) , void * pCtx , void * * ppRebase , int * pnRebase , int flags )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3changeset_apply_v3_strm`](../db.lm2#L27725):**

```lm2
db\sql\sqlite3\sqlite3changeset_apply_v3_strm(input_db input_xInput input_pIn input_xFilter input_xConflict input_pCtx input_ppRebase input_pnRebase input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:13347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13347) · [sqlite3.c:13669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13669) · [sqlite3.c:13681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13681) · [sqlite3.c:13671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13671) · [sqlite3.c:13670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13670)


<a id="method-capi_a5b97924f2735d66"></a>
## `sqlite3changeset_concat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nA` | `int` | Число bytes в buffer pA |
| `pA` | `@` | Pointer на buffer с changeset A |
| `nB` | `int` | Число bytes в buffer pB |
| `pB` | `@` | Pointer на buffer с changeset B |
| `pnOut` | `@int` | [out] Число bytes в выходном changeset |
| `ppOut` | `@@` | [out] Buffer с выходным changeset |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3changeset_concat ( int nA , void * pA , int nB , void * pB , int * pnOut , void * * ppOut )
```

* CAPI3REF: Объединение двух object набора изменений * * Эта function используется для объединения двух наборов изменений, A и B, в * один набор изменений. Результатом является набор изменений, эквивалентный применению * набора изменений A с последующим набором изменений B. * * Эта function объединяет два входных набора изменений с помощью * object sqlite3_changegroup. Его вызов дает такие же результаты, как и следующий фрагмент кода: * * * sqlite3_changegroup *pGrp; * rc = sqlite3_changegroup_new(&pGrp); * if( rc==SQLITE_OK ) rc = sqlite3changegroup_add(pGrp, nA, pA); * if( rc==SQLITE_OK ) rc = sqlite3changegroup_add(pGrp, nB, pB); * if( rc==SQLITE_OK ){ * rc = sqlite3changegroup_output(pGrp, pnOut, ppOut); * }else{ * *ppOut = 0; * *pnOut = 0; * } * * * Подробности см. в документации sqlite3_changegroup ниже.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3changeset_concat`](../db.lm2#L25131):**

```lm2
db\sql\sqlite3\sqlite3changeset_concat(input_nA input_pA input_nB input_pB input_pnOut input_ppOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:12440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12440) · [sqlite3.h:12466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12466) · [sqlite3.c:12788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12788) · [sqlite3.c:12790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12790) · [sqlite3.c:12789](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12789) · [sqlite3.c:12791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12791) · [sqlite3.c:12792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12792) · [sqlite3.c:12793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12793)


<a id="method-capi_40efc865792e0cf3"></a>
## `sqlite3changeset_concat_strm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `xInputA` | `sqlite3changeset_concat_strm_xInputA_callback` | — |
| `pInA` | `@` | — |
| `xInputB` | `sqlite3changeset_concat_strm_xInputB_callback` | — |
| `pInB` | `@` | — |
| `xOutput` | `sqlite3changeset_concat_strm_xOutput_callback` | — |
| `pOut` | `@` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3changeset_concat_strm ( int ( * xInputA ) ( void * pIn , void * pData , int * pnData ) , void * pInA , int ( * xInputB ) ( void * pIn , void * pData , int * pnData ) , void * pInB , int ( * xOutput ) ( void * pOut , const void * pData , int nData ) , void * pOut )
```

* Потоковая версия sqlite3changeset_concat().

**Нативный результат:** `int`.

**Форма вызова [`sqlite3changeset_concat_strm`](../db.lm2#L28534):**

```lm2
db\sql\sqlite3\sqlite3changeset_concat_strm(input_xInputA input_pInA input_xInputB input_pInB input_xOutput input_pOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:241991](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L241991) · [sqlite3.h:13364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13364)


<a id="method-capi_f3e87d405b3a6145"></a>
## `sqlite3changeset_conflict`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pIter` | `@sqlite3_changeset_iter` | Iterator changeset |
| `iVal` | `int` | Номер column. |
| `ppValue` | `@@sqlite3_value` | [out] Значение из конфликтующей row. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3changeset_conflict ( sqlite3_changeset_iter * pIter , int iVal , sqlite3_value * * ppValue )
```

* CAPI3REF: получение конфликтующих значений строк из iterator набора изменений * METHOD: sqlite3_changeset_iter * *  Эту function следует использовать только с object iterator, переданными * callback обработчика конфликтов с помощью [sqlite3changeset_apply()] с помощью * [SQLITE_CHANGESET_DATA] или [SQLITE_CHANGESET_CONFLICT]. Если эта function * вызывается на любом другом iterator, возвращается [SQLITE_MISUSE], а *ppValue * устанавливается в NULL. * * argument iVal должен быть больше или равен 0 и меньше числа * столбцов в таблице, на которые влияет текущее изменение. В противном случае возвращается * [SQLITE_RANGE], а для *ppValue устанавливается значение NULL. * * В случае успеха эта function устанавливает *ppValue так, чтобы он указывал на защищенный * object sqlite3_value, содержащий значение iVal из * "conflicting row", связанного с текущим callback обработчика конфликтов *, и возвращает SQLITE_OK. * * Если возникает какая-либо другая ошибка (например, условие OOM), возвращается error code SQLite *, а для *ppValue устанавливается значение NULL.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3changeset_conflict`](../db.lm2#L25640):**

```lm2
db\sql\sqlite3\sqlite3changeset_conflict(input_pIter input_iVal input_ppValue)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:12330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12330) · [sqlite3.h:12352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12352) · [sqlite3.c:12675](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12675) · [sqlite3.c:12674](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12674) · [sqlite3.c:12676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12676)


<a id="method-capi_0aed3cbcfdb4f057"></a>
## `sqlite3changeset_finalize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pIter` | `@sqlite3_changeset_iter` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3changeset_finalize ( sqlite3_changeset_iter * pIter )
```

* CAPI3REF: Завершение iterator набора изменений * METHOD: sqlite3_changeset_iter * * Эта function используется для финализации iterator, выделенного с помощью * [sqlite3changeset_start()]. * * Эту function следует вызывать только для iterator, созданных с помощью function * [sqlite3changeset_start()]. Если приложение вызывает эту * function с iterator, переданным обработчику конфликтов * [sqlite3changeset_apply()], [SQLITE_MISUSE] , это немедленно возвращается, и * вызов не имеет никакого эффекта. * * Если при вызове function sqlite3changeset_xxx() * возникла ошибка (например, [SQLITE_CORRUPT] в [sqlite3changeset_next()] или * [SQLITE_NOMEM] в [sqlite3changeset_new()]), то эта function возвращает error code, * соответствующий этой ошибке. В противном случае * возвращается SQLITE_OK. Это сделано для того, чтобы разрешить следующий шаблон (псевдокод): * * * sqlite3changeset_start(); * while( SQLITE_ROW==sqlite3changeset_next() ){ * // Сделайте что-нибудь с изменением. * } * rc = sqlite3changeset_finalize(); * if( rc!=SQLITE_OK ){ * // Произошла ошибка * } *

* Завершить iterator, выделенный с помощью sqlite3changeset_start().
*
* Эту function нельзя вызывать на iterator, переданных обработчику конфликтов.
* callback changeset_apply().

**Нативный результат:** `int`.

**Форма вызова [`sqlite3changeset_finalize`](../db.lm2#L29077):**

```lm2
db\sql\sqlite3\sqlite3changeset_finalize(input_pIter)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:239203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L239203) · [sqlite3.h:12375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12375) · [sqlite3.h:12405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12405)


<a id="method-capi_8c73455c3306ad9a"></a>
## `sqlite3changeset_fk_conflicts`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pIter` | `@sqlite3_changeset_iter` | Iterator changeset |
| `pnOut` | `@int` | [out] Число нарушений FK |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3changeset_fk_conflicts ( sqlite3_changeset_iter * pIter , int * pnOut )
```

* CAPI3REF: определение количества нарушений ограничений внешнего ключа * METHOD: sqlite3_changeset_iter * * Эта function может быть вызвана только с iterator, переданным в callback обработчика конфликтов * SQLITE_CHANGESET_FOREIGN_KEY. В этом случае * она устанавливает выходную переменную в общее количество известных * нарушений внешнего ключа в целевой базе данных и возвращает SQLITE_OK. * * Во всех остальных случаях эта function возвращает SQLITE_MISUSE.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3changeset_fk_conflicts`](../db.lm2#L25678):**

```lm2
db\sql\sqlite3\sqlite3changeset_fk_conflicts(input_pIter input_pnOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:12358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12358) · [sqlite3.h:12369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12369) · [sqlite3.c:12691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12691) · [sqlite3.c:12692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12692)


<a id="method-capi_96d4744114fe1b7c"></a>
## `sqlite3changeset_invert`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nIn` | `int` | Число входных bytes |
| `pIn` | `const_void_ptr` | Входной changeset |
| `pnOut` | `@int` | [out] Число bytes в выходном changeset |
| `ppOut` | `@@` | [out] Инверсия input. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3changeset_invert ( int nIn , const void * pIn , int * pnOut , void * * ppOut )
```

* CAPI3REF: инвертировать набор изменений * * Эта function используется для "invert" object набора изменений. Применение инвертированного * набора изменений к базе данных отменяет эффект применения неинвертированного * набора изменений. В частности: * * <ul> * <li> Каждое изменение DELETE заменяется на INSERT, и * <li> Каждое изменение INSERT заменяется на DELETE, и * <li> Для каждого изменения UPDATE значения old.* и new.* меняются местами. * </ul> * * Эта function не меняет порядок появления изменений в * наборе изменений. Оно просто меняет смысл каждого отдельного изменения. * * В случае успеха pointer на buffer, содержащий инвертированный набор изменений, * сохраняется в *ppOut, размер того же buffer сохраняется в *pnOut, и * возвращается SQLITE_OK. В случае возникновения ошибки *pnOut и *ppOut * обнуляются и возвращается error code SQLite. * * Вызывающая сторона несет ответственность за вызов sqlite3_free() * по pointer *ppOut, чтобы освободить выделение buffer после успешного * вызова этой function. * * предупреждение/TODO: В настоящее время эта function предполагает, что входные данные являются действительным * набором изменений. Если это не так, результаты не определены.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3changeset_invert`](../db.lm2#L25078):**

```lm2
db\sql\sqlite3\sqlite3changeset_invert(input_nIn input_pIn input_pnOut input_ppOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:12407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12407) · [sqlite3.h:12435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12435) · [sqlite3.c:239390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L239390) · [sqlite3.c:12757](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12757) · [sqlite3.c:239392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L239392) · [sqlite3.c:12758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12758)


<a id="method-capi_093543dbe7a05d04"></a>
## `sqlite3changeset_invert_strm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `xInput` | `sqlite3changeset_invert_strm_xInput_callback` | — |
| `pIn` | `@` | — |
| `xOutput` | `sqlite3changeset_invert_strm_xOutput_callback` | — |
| `pOut` | `@` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3changeset_invert_strm ( int ( * xInput ) ( void * pIn , void * pData , int * pnData ) , void * pIn , int ( * xOutput ) ( void * pOut , const void * pData , int nData ) , void * pOut )
```

* Потоковая версия sqlite3changeset_invert().

**Нативный результат:** `int`.

**Форма вызова [`sqlite3changeset_invert_strm`](../db.lm2#L28551):**

```lm2
db\sql\sqlite3\sqlite3changeset_invert_strm(input_xInput input_pIn input_xOutput input_pOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:239405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L239405) · [sqlite3.h:13372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13372)


<a id="method-capi_0d910832d2763d2b"></a>
## `sqlite3changeset_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pIter` | `@sqlite3_changeset_iter` | Iterator changeset |
| `iVal` | `int` | Номер column. |
| `ppValue` | `@@sqlite3_value` | [out] Новое value либо NULL pointer. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3changeset_new ( sqlite3_changeset_iter * pIter , int iVal , sqlite3_value * * ppValue )
```

* CAPI3REF: Получить новые.* Значения из iterator набора изменений * METHOD: sqlite3_changeset_iter * * argument pIter, передаваемый этой function, может быть либо iterator, * переданным обработчику конфликтов с помощью [sqlite3changeset_apply()], либо iterator, * созданным с помощью [sqlite3changeset_start()]. В последнем случае последний * вызов [sqlite3changeset_next()] должен был вернуть SQLITE_ROW. * Более того, его можно вызвать только в том случае, если type изменения, на который в данный момент * указывает iterator, — это [SQLITE_UPDATE] или [SQLITE_INSERT]. В противном случае * эта function возвращает [SQLITE_MISUSE] и устанавливает для *ppValue значение NULL. * * argument iVal должен быть больше или равен 0 и меньше числа * столбцов в таблице, на которые влияет текущее изменение. В противном случае возвращается * [SQLITE_RANGE], а для *ppValue устанавливается значение NULL. * * В случае успеха эта function устанавливает *ppValue так, чтобы он указывал на защищенный * object sqlite3_value, содержащий значение iVal из вектора * новых значений строк, сохраненных как часть изменения UPDATE или INSERT, и * возвращает SQLITE_OK. Если изменение представляет собой UPDATE и не включает * новое значение для запрошенного столбца, для *ppValue устанавливается значение NULL и возвращается * SQLITE_OK. Название function происходит от того, что * это похоже на столбцы "new.*", доступные для обновления или удаления * триггеров. * * Если возникает какая-либо другая ошибка (например, условие OOM), возвращается error code SQLite *, а для *ppValue устанавливается значение NULL.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3changeset_new`](../db.lm2#L25651):**

```lm2
db\sql\sqlite3\sqlite3changeset_new(input_pIter input_iVal input_ppValue)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:12296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12296) · [sqlite3.h:12324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12324) · [sqlite3.c:12647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12647) · [sqlite3.c:12646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12646) · [sqlite3.c:12648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12648)


<a id="method-capi_4cdd98d5f127deb5"></a>
## `sqlite3changeset_next`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pIter` | `@sqlite3_changeset_iter` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3changeset_next ( sqlite3_changeset_iter * pIter )
```

* CAPI3REF: Улучшенный iterator набора изменений * METHOD: sqlite3_changeset_iter * * Эту function можно использовать только с iterator, созданными function * [sqlite3changeset_start()]. Если он вызывается на iterator, переданном *, возвращается callback обработчика конфликтов с помощью [sqlite3changeset_apply()], SQLITE_MISUSE * ], и вызов не имеет никакого эффекта. * * Сразу после того, как iterator создан sqlite3changeset_start(), он * не указывает на какие-либо изменения в наборе изменений. Предполагая, что набор изменений * не пуст, первый вызов этой function перемещает iterator так, чтобы он * указывал на первое изменение в наборе изменений. Каждый последующий вызов * продвигает iterator, указывая на следующее изменение в наборе изменений (если таковое имеется). Если * ошибок не происходит и iterator указывает на допустимое изменение после того, как вызов * sqlite3changeset_next() продвинул его вперед, возвращается SQLITE_ROW. * В противном случае, если все изменения в наборе изменений уже были посещены, * возвращается SQLITE_DONE. * * При возникновении ошибки возвращается error code SQLite. Возможные error code * включают SQLITE_CORRUPT (если buffer набора изменений поврежден) или * SQLITE_NOMEM.

* Переместить iterator, созданный sqlite3changeset_start(), на следующий
* изменение в наборе изменений. Эта function может возвращать SQLITE_ROW, SQLITE_DONE
*  или SQLITE_CORRUPT.
*
* Эту function нельзя вызывать на iterator, переданных обработчику конфликтов.
* callback changeset_apply().

**Нативный результат:** `int`.

**Форма вызова [`sqlite3changeset_next`](../db.lm2#L29086):**

```lm2
db\sql\sqlite3\sqlite3changeset_next(input_pIter)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:239046](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L239046) · [sqlite3.h:12168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12168) · [sqlite3.h:12191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12191)


<a id="method-capi_2f9dc49f665bcca0"></a>
## `sqlite3changeset_old`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pIter` | `@sqlite3_changeset_iter` | Iterator changeset |
| `iVal` | `int` | Номер column. |
| `ppValue` | `@@sqlite3_value` | [out] Прежнее value либо NULL pointer. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3changeset_old ( sqlite3_changeset_iter * pIter , int iVal , sqlite3_value * * ppValue )
```

* CAPI3REF: Получить старые значения.* Значения из iterator набора изменений * METHOD: sqlite3_changeset_iter * * argument pIter, передаваемый этой function, может быть либо iterator, * переданным обработчику конфликтов с помощью [sqlite3changeset_apply()], либо iterator, * созданным с помощью [sqlite3changeset_start()]. В последнем случае последний * вызов [sqlite3changeset_next()] должен был вернуть SQLITE_ROW. * Более того, его можно вызвать только в том случае, если type изменения, на который в данный момент * указывает iterator, — это [SQLITE_DELETE] или [SQLITE_UPDATE]. В противном случае * эта function возвращает [SQLITE_MISUSE] и устанавливает для *ppValue значение NULL. * * argument iVal должен быть больше или равен 0 и меньше числа * столбцов в таблице, на которые влияет текущее изменение. В противном случае возвращается * [SQLITE_RANGE], а для *ppValue устанавливается значение NULL. * * В случае успеха эта function устанавливает *ppValue так, чтобы он указывал на защищенный * object sqlite3_value, содержащий значение iVal из вектора * исходных значений строк, сохраненных как часть изменения UPDATE или DELETE, и * возвращает SQLITE_OK. Название function связано с тем, что этот * похож на столбцы "old.*", доступные для обновления или удаления триггеров. * * Если возникает какая-либо другая ошибка (например, условие OOM), возвращается error code SQLite *, а для *ppValue устанавливается значение NULL.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3changeset_old`](../db.lm2#L25662):**

```lm2
db\sql\sqlite3\sqlite3changeset_old(input_pIter input_iVal input_ppValue)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:12265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12265) · [sqlite3.h:12290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12290) · [sqlite3.c:12613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12613) · [sqlite3.c:12612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12612) · [sqlite3.c:12614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12614)


<a id="method-capi_f38f3cbff0d2debf"></a>
## `sqlite3changeset_op`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pIter` | `@sqlite3_changeset_iter` | Объект iterator |
| `pzTab` | `const_char_ptr_ptr` | [out] Pointer на имя table. |
| `pnCol` | `@int` | [out] Число columns в table. |
| `pOp` | `@int` | [out] SQLITE_INSERT, DELETE или UPDATE. |
| `pbIndirect` | `@int` | [out] True для изменения 'indirect'. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3changeset_op ( sqlite3_changeset_iter * pIter , const char * * pzTab , int * pnCol , int * pOp , int * pbIndirect )
```

* CAPI3REF: получение текущей операции из iterator набора изменений * METHOD: sqlite3_changeset_iter * * argument pIter, передаваемый этой function, может быть либо iterator, * переданным обработчику конфликтов с помощью [sqlite3changeset_apply()], либо iterator, * созданным с помощью [sqlite3changeset_start()]. В последнем случае последний * вызов [sqlite3changeset_next()] должен был вернуть [SQLITE_ROW]. Если это * не так, эта function возвращает [SQLITE_MISUSE]. * * argument pOp, pnCol  и pzTab не могут быть NULL. При возврате три * выходных значения устанавливаются с помощью этих pointer: * * *pOp устанавливается в одно из [SQLITE_INSERT], [SQLITE_DELETE] or [SQLITE_UPDATE] * в зависимости от type изменения, на которое в данный момент указывает iterator; * * *pnCol устанавливает количество столбцов в таблице, на которые повлияло изменение; и * * *pzTab указывает на завершающуюся нулем string в кодировке utf-8, содержащую * имя таблицы, на которую влияет текущее изменение. buffer остается * действительным до тех пор, пока на iterator не будет вызвана sqlite3changeset_next() или пока не вернется function обработчика конфликтов. * * Если pbIndirect не является NULL, то для *pbIndirect устанавливается значение true (1), если изменение * является косвенным изменением, или false (0) в противном случае. См. документацию * [sqlite3session_indirect()] для описания прямых и косвенных * изменений. * * Если ошибок не происходит, возвращается SQLITE_OK. Если ошибка все же возникает, возвращается error code * SQLite. В этом случае значениям выходных переменных * нельзя доверять.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3changeset_op`](../db.lm2#L25622):**

```lm2
db\sql\sqlite3\sqlite3changeset_op(input_pIter input_pzTab input_pnCol input_pOp input_pbIndirect)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:12193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12193) · [sqlite3.h:12225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12225) · [sqlite3.c:12547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12547) · [sqlite3.c:12550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12550) · [sqlite3.c:12551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12551) · [sqlite3.c:12549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12549) · [sqlite3.c:12548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12548)


<a id="method-capi_5af7c2d3301e164d"></a>
## `sqlite3changeset_pk`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pIter` | `@sqlite3_changeset_iter` | Объект iterator |
| `pabPK` | `@@uchar` | [out] Array boolean: true для columns первичного ключа (PK). |
| `pnCol` | `@int` | [out] Число entries в output array. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3changeset_pk ( sqlite3_changeset_iter * pIter , unsigned char * * pabPK , int * pnCol )
```

* CAPI3REF: получение определения первичного ключа таблицы * METHOD: sqlite3_changeset_iter * * Для каждой измененной таблицы набор изменений включает следующее: * * <ul> * <li> Количество столбцов в таблице и * <li> Какие из этих столбцов составляют таблицы PRIMARY KEY. * </ul> * * Эта function используется для определения того, какие столбцы составляют PRIMARY KEY of * таблица, измененная изменением, на которое в данный момент указывает iterator pIter. * В случае успеха *pabPK будет указывать на array записей nCol, где * nCol — количество столбцов в таблице. Элементам *pabPK присваивается значение * 0x01, если соответствующий столбец является частью первичного ключа таблицы, или * 0x00, если это не так. * * Если argument pnCol не равен NULL, то *pnCol устанавливается равным количеству столбцов * в таблице. * * Если эта function вызывается, когда iterator не указывает на допустимую * запись, возвращается SQLITE_MISUSE и выходные переменные обнуляются. В противном случае возвращается * SQLITE_OK и выходные переменные заполняются, как описано * выше.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3changeset_pk`](../db.lm2#L25695):**

```lm2
db\sql\sqlite3\sqlite3changeset_pk(input_pIter input_pabPK input_pnCol)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:12233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12233) · [sqlite3.h:12259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12259) · [sqlite3.c:12581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12581) · [sqlite3.c:12582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12582) · [sqlite3.c:12583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12583)


<a id="method-capi_a616881b876f3ef7"></a>
## `sqlite3changeset_start`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pp` | `@@sqlite3_changeset_iter` | [out] Новый handle changeset iterator |
| `nChangeset` | `int` | Размер changeset blob в bytes |
| `pChangeset` | `@` | Pointer на blob с changeset |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3changeset_start ( sqlite3_changeset_iter * * pp , int nChangeset , void * pChangeset )
```

* CAPI3REF: Создайте iterator для обхода набора изменений. * CONSTRUCTOR: sqlite3_changeset_iter * * Создайте iterator, используемый для перебора содержимого набора изменений. * В случае успеха *pp устанавливается так, чтобы указывать на handle iterator, и возвращается SQLITE_OK *. В противном случае, если возникает ошибка, *pp устанавливается в ноль и возвращается error code * SQLite. * * Следующие function могут использоваться для продвижения и запроса * iterator набора изменений, созданного этой function: * * <ul> * <li> [sqlite3changeset_next()] * <li> [sqlite3changeset_op()] * <li> [sqlite3changeset_new()] * <li> [sqlite3changeset_old()] * </ul> * *  В конечном итоге вызывающая сторона несет ответственность за уничтожение iterator * путем его передачи в [sqlite3changeset_finalize()]. buffer, содержащий * набор изменений (pChangeset), должен оставаться действительным до тех пор, пока * iterator не будет уничтожен. * * Предполагая, что большой двоичный объект набора изменений был создан одной из function * [sqlite3session_changeset()], [sqlite3changeset_concat()] or * [sqlite3changeset_invert()], все изменения в наборе изменений *, применимые к одной таблице, группируются вместе. Это означает, что когда * приложение выполняет итерацию по набору изменений, используя iterator, созданный * этой function, все изменения, относящиеся к одной таблице, посещаются * последовательно. Нет никаких шансов, что iterator посетит изменение *, которое применяется к таблице X, затем одно для таблицы Y, а затем посетит * другое изменение для таблицы X. * * Поведение sqlite3changeset_start_v2() и его потокового эквивалента * можно изменить, передав комбинацию * [SQLITE_CHANGESETSTART_INVERT | поддерживаемые flag] в качестве четвертого parameter. * * Обратите внимание, что sqlite3changeset_start_v2() API  все еще является экспериментальным * и поэтому может быть изменен.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3changeset_start`](../db.lm2#L25232):**

```lm2
db\sql\sqlite3\sqlite3changeset_start(input_pp input_nChangeset input_pChangeset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:12101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12101) · [sqlite3.h:12142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12142) · [sqlite3.c:12465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12465) · [sqlite3.c:12466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12466) · [sqlite3.c:12464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12464)


<a id="method-capi_74ecb37d53d2478e"></a>
## `sqlite3changeset_start_strm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pp` | `@@sqlite3_changeset_iter` | [out] Handle changeset iterator |
| `xInput` | `sqlite3changeset_start_strm_xInput_callback` | — |
| `pIn` | `@` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3changeset_start_strm ( sqlite3_changeset_iter * * pp , int ( * xInput ) ( void * pIn , void * pData , int * pnData ) , void * pIn )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3changeset_start_strm`](../db.lm2#L25262):**

```lm2
db\sql\sqlite3\sqlite3changeset_start_strm(input_pp input_xInput input_pIn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:13378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13378) · [sqlite3.c:238509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L238509)


<a id="method-capi_7beb97cc4d50636a"></a>
## `sqlite3changeset_start_v2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pp` | `@@sqlite3_changeset_iter` | [out] Новый handle changeset iterator |
| `nChangeset` | `int` | Размер changeset blob в bytes |
| `pChangeset` | `@` | Pointer на blob с changeset |
| `flags` | `int` | Flags SESSION_CHANGESETSTART_* |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3changeset_start_v2 ( sqlite3_changeset_iter * * pp , int nChangeset , void * pChangeset , int flags )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3changeset_start_v2`](../db.lm2#L25248):**

```lm2
db\sql\sqlite3\sqlite3changeset_start_v2(input_pp input_nChangeset input_pChangeset input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:12147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12147) · [sqlite3.c:12472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12472) · [sqlite3.c:12470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12470) · [sqlite3.c:12471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12471) · [sqlite3.c:12469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12469)


<a id="method-capi_59fcfe3a3f1a6abd"></a>
## `sqlite3changeset_start_v2_strm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pp` | `@@sqlite3_changeset_iter` | [out] Handle changeset iterator |
| `xInput` | `sqlite3changeset_start_v2_strm_xInput_callback` | — |
| `pIn` | `@` | — |
| `flags` | `int` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3changeset_start_v2_strm ( sqlite3_changeset_iter * * pp , int ( * xInput ) ( void * pIn , void * pData , int * pnData ) , void * pIn , int flags )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3changeset_start_v2_strm`](../db.lm2#L25278):**

```lm2
db\sql\sqlite3\sqlite3changeset_start_v2_strm(input_pp input_xInput input_pIn input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:13383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13383) · [sqlite3.c:238516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L238516)


<a id="method-capi_f2a3208cfcb6b88d"></a>
## `sqlite3rebaser_configure`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_rebaser` | — |
| `nRebase` | `int` | — |
| `pRebase` | `const_void_ptr` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3rebaser_configure ( sqlite3_rebaser * , int nRebase , const void * pRebase )
```

* CAPI3REF: Настройте object перебазирования набора изменений. * EXPERIMENTAL * * Настройте object перебазирования набора изменений для перебазирования наборов изменений * в соответствии с разрешениями конфликтов, описанными buffer pRebase (размер nRebase * byte), который должен быть получен в результате предыдущего вызова * sqlite3changeset_apply_v2().

* Вызовите это один или несколько раз, чтобы настроить ребазер.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3rebaser_configure`](../db.lm2#L27177):**

```lm2
db\sql\sqlite3\sqlite3rebaser_configure(input_arg1 input_nRebase input_pRebase)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:242300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L242300) · [sqlite3.h:13181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13181) · [sqlite3.h:13190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13190)


<a id="method-capi_b0291872bd99dc07"></a>
## `sqlite3rebaser_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ppNew` | `@@sqlite3_rebaser` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3rebaser_create ( sqlite3_rebaser * * ppNew )
```

* CAPI3REF: Создайте object ребазера набора изменений. * EXPERIMENTAL * * Выделите новый object ребазера набора изменений. В случае успеха установите (*ppNew), чтобы * указать на новый object и вернуть SQLITE_OK. В противном случае, если возникает ошибка *, верните error code SQLite (например, SQLITE_NOMEM) и установите (*ppNew) * на NULL.

* Создайте новый object перебазирования.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3rebaser_create`](../db.lm2#L28771):**

```lm2
db\sql\sqlite3\sqlite3rebaser_create(input_ppNew)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:242283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L242283) · [sqlite3.h:13170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13170) · [sqlite3.h:13179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13179)


<a id="method-capi_a2f6946f1d136e90"></a>
## `sqlite3rebaser_delete`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@sqlite3_rebaser` | — |

```c
SQLITE_API void sqlite3rebaser_delete ( sqlite3_rebaser * p )
```

* CAPI3REF: Удалить object ребазера набора изменений. * EXPERIMENTAL * * Удалите object ребазера набора изменений и все связанные ресурсы. Для * каждого успешного вызова * sqlite3rebaser_create() должен быть один вызов этой function.

* Уничтожить object ребазера

**Нативный результат:** `void`.

**Форма вызова [`sqlite3rebaser_delete`](../db.lm2#L29234):**

```lm2
db\sql\sqlite3\sqlite3rebaser_delete(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:242357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L242357) · [sqlite3.h:13215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13215) · [sqlite3.h:13223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13223)


<a id="method-capi_deb542c4af9d8b92"></a>
## `sqlite3rebaser_rebase`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_rebaser` | — |
| `nIn` | `int` | — |
| `pIn` | `const_void_ptr` | — |
| `pnOut` | `@int` | — |
| `ppOut` | `@@` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3rebaser_rebase ( sqlite3_rebaser * , int nIn , const void * pIn , int * pnOut , void * * ppOut )
```

* CAPI3REF: Перебазировать набор изменений * EXPERIMENTAL * * argument pIn должен указывать на buffer, содержащий набор изменений размером * nIn в byte. Эта function выделяет и заполняет buffer копией * набора изменений, перебазированного в соответствии с конфигурацией * object rebaser, переданного в качестве первого argument. В случае успеха (*ppOut) * устанавливается так, чтобы указывать на новый buffer, содержащий перебазированный набор изменений, а * (*pnOut) — на его размер в byte, и возвращается SQLITE_OK. Вызвавшая сторона несет ответственность за освобождение нового buffer с помощью * sqlite3_free(). В противном случае, если возникает ошибка, (*ppOut) и (*pnOut) * устанавливаются в ноль и возвращается error code SQLite.

* Перебазируйте набор изменений в соответствии с текущей конфигурацией ребазера.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3rebaser_rebase`](../db.lm2#L27199):**

```lm2
db\sql\sqlite3\sqlite3rebaser_rebase(input_arg1 input_nIn input_pIn input_pnOut input_ppOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:242317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L242317) · [sqlite3.h:13195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13195) · [sqlite3.h:13209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13209)


<a id="method-capi_beeccb619a412569"></a>
## `sqlite3rebaser_rebase_strm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pRebaser` | `@sqlite3_rebaser` | — |
| `xInput` | `sqlite3rebaser_rebase_strm_xInput_callback` | — |
| `pIn` | `@` | — |
| `xOutput` | `sqlite3rebaser_rebase_strm_xOutput_callback` | — |
| `pOut` | `@` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3rebaser_rebase_strm ( sqlite3_rebaser * pRebaser , int ( * xInput ) ( void * pIn , void * pData , int * pnData ) , void * pIn , int ( * xOutput ) ( void * pOut , const void * pData , int nData ) , void * pOut )
```

* Перебазируйте набор изменений в соответствии с текущей конфигурацией ребазера.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3rebaser_rebase_strm`](../db.lm2#L27218):**

```lm2
db\sql\sqlite3\sqlite3rebaser_rebase_strm(input_pRebaser input_xInput input_pIn input_xOutput input_pOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:242336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L242336) · [sqlite3.h:13407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13407)


<a id="method-capi_4626439567666dd2"></a>
## `sqlite3session_attach`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pSession` | `@sqlite3_session` | Объект session |
| `zTab` | `const_char_ptr` | Имя table |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3session_attach ( sqlite3_session * pSession , const char * zTab )
```

* CAPI3REF: присоединение таблицы к object сеанса * METHOD: sqlite3_session * * Если argument zTab не равен NULL, то это имя таблицы, * прикрепляемой к object сеанса, передаваемое в качестве первого argument. Все последующие изменения *, внесенные в таблицу, пока object сеанса включен, будут записаны. См. * документацию для [sqlite3session_changeset()] для получения более подробной информации. * * Или, если argument zTab равен NULL, то изменения записываются для всех таблиц * в базе данных. Если в базу данных добавляются дополнительные таблицы (путем * выполнения операторов "CREATE TABLE") после выполнения этого вызова, изменения для * новых таблиц также записываются. * * Изменения могут быть записаны только для таблиц, в которых PRIMARY KEY  явно * определен как часть оператора CREATE TABLE . Не имеет значения, является ли * PRIMARY KEY  "INTEGER PRIMARY KEY" (псевдоним строки) или нет. PRIMARY * KEY  может состоять из одного столбца или быть составным ключом. * * Это не ошибка, если именованная таблица не существует в базе данных. Также * это не ошибка, если именованная таблица не имеет PRIMARY KEY. Однако * никакие изменения не будут записаны ни в одном из этих сценариев. * * Изменения не записываются для отдельных строк, значения NULL которых хранятся * в одном или нескольких столбцах PRIMARY KEY . * * SQLITE_OK возвращается, если вызов завершается без ошибок. Или, если возникает ошибка *, возвращается error code SQLite (например, SQLITE_NOMEM). * * <h3>Special sqlite_stat1 Handling</h3> * * Начиная с версии SQLite 3.22.0, , таблица "sqlite_stat1" является исключением из * некоторых правил, приведенных выше. В SQLite схема sqlite_stat1 выглядит так: * * CREATE TABLE sqlite_stat1(tbl,idx,stat) * * * Несмотря на то, что sqlite_stat1 не имеет PRIMARY KEY, , изменения * записываются для него так, как будто PRIMARY KEY is (tbl,idx). Дополнительно изменения * записываются для строк, для которых (idx IS NULL)  имеет значение true. Однако для таких * строк в наборе изменений или * наборе исправлений хранится большой двоичный object нулевой длины (значение SQL X'') вместо значения NULL. Это позволяет * манипулировать такими наборами изменений с помощью устаревших реализаций sqlite3changeset_invert(), * concat() и им подобных. * * function sqlite3changeset_apply() автоматически преобразует * большой двоичный object нулевой длины обратно в значение NULL при обновлении * таблицы sqlite_stat1. Однако если приложение вызывает sqlite3changeset_new(), * sqlite3changeset_old() or sqlite3changeset_conflict непосредственно в iterator набора изменений * (в том числе в iterator набора изменений, переданном в callback * обработчика конфликтов), тогда возвращается значение X''. Приложение * должно само преобразовать X'' в NULL, если это необходимо. * * Устаревшие версии (версии модуля сеансов старше 3.22.0)  не могут * фиксировать изменения, внесенные в таблицу sqlite_stat1. Устаревшие версии function * sqlite3changeset_apply() молча игнорируют любые изменения в * таблице sqlite_stat1, которые являются частью набора изменений или набора исправлений.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3session_attach`](../db.lm2#L27287):**

```lm2
db\sql\sqlite3\sqlite3session_attach(input_pSession input_zTab)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:11765](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11765) · [sqlite3.h:11823](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11823) · [sqlite3.c:12145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12145) · [sqlite3.c:12146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12146)


<a id="method-capi_089aeb07975260ce"></a>
## `sqlite3session_changeset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pSession` | `@sqlite3_session` | Объект session |
| `pnChangeset` | `@int` | [out] Размер buffer по *ppChangeset |
| `ppChangeset` | `@@` | [out] Buffer с changeset |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3session_changeset ( sqlite3_session * pSession , int * pnChangeset , void * * ppChangeset )
```

* CAPI3REF: создать набор изменений из object сеанса * METHOD: sqlite3_session * * Получить набор изменений, содержащий изменения в таблицах, прикрепленных к * object сеанса, переданному в качестве первого argument. В случае успеха * установите *ppChangeset для указания на buffer, содержащий набор изменений * и *pnChangeset для размера набора изменений в byte перед возвратом * SQLITE_OK. В случае возникновения ошибки установите для *ppChangeset и *pnChangeset значение * ноль и верните error code SQLite. * * Набор изменений состоит из нуля или более изменений INSERT, UPDATE  и/или DELETE, * каждое из которых представляет собой изменение отдельной строки прикрепленной таблицы. Изменение INSERT * содержит значения каждого field новой строки базы данных. DELETE * содержит исходные значения каждого field удаленной строки базы данных. Изменение * UPDATE содержит исходные значения каждого field обновленной * строки базы данных, а также обновленные значения для каждого обновленного * столбца, не являющегося первичным ключом. Изменение UPDATE не может представлять изменение, которое * изменяет значения столбцов первичного ключа. Если такое изменение сделано, оно * представлено в наборе изменений как DELETE, за которым следует INSERT. * * Изменения не записываются для строк, значения NULL которых хранятся в одном или * нескольких столбцах PRIMARY KEY . Если такая строка вставлена ​​или удалена, * соответствующее изменение не присутствует в наборах изменений, возвращаемых этой * function. Если существующая строка с одним или несколькими значениями NULL, хранящимися в * PRIMARY KEY columns, обновляется так, что все столбцы PRIMARY KEY  не являются NULL, * в наборе изменений появляется только INSERT. Аналогично, если существующая строка * со значениями, отличными от NULL PRIMARY KEY , обновляется так, что для одного или нескольких ее столбцов * PRIMARY KEY  установлено значение NULL, результирующий набор изменений содержит только * DELETE изменение. * * Содержимое набора изменений можно просмотреть с помощью iterator, созданного * с помощью [sqlite3changeset_start()] API. A. Набор изменений может быть применен * к базе данных с совместимой схемой с помощью [sqlite3changeset_apply()] * API. * * . В наборе изменений, сгенерированном этой function, все изменения, * относящиеся к одной таблице, группируются вместе. Другими словами, при итерации * набора изменений или при применении набора изменений к базе данных все изменения, * относящиеся к одной таблице, обрабатываются перед переходом к следующей таблице. Таблицы * сортируются в том же порядке, в котором они были прикреплены (или автоматически прикреплены) * к object sqlite3_session. Порядок, в котором сохраняются изменения, * относящиеся к одной таблице, не определен. * * После успешного вызова этой function * вызывающая сторона несет ответственность за освобождение buffer, который *ppChangeset указывает на использование * [sqlite3_free()]. * * <h3>Changeset Generation</h3> * * После того, как таблица присоединена к object сеанса, object сеанса * записывает значения первичного ключа всех новых строк, вставленных в таблицу. * Он также записывает исходный первичный ключ и другие значения столбцов всех * удаленных или обновленных строк. Для каждого уникального значения первичного ключа данные * записываются только один раз — при первой вставке строки с указанным первичным ключом, * обновлении или удалении за время существования сеанса. * * Из предыдущего абзаца есть одно исключение: при вставке, * обновлении или удалении строки, если один или несколько столбцов ее первичного ключа содержат * значение NULL, запись об изменении не производится. * * Таким образом, object сеанса накапливает два type записей - те, которые * состоят только из значений первичного ключа (создаются, когда пользователь вставляет * новую запись), и те, которые состоят из значений первичного ключа и * исходных значений других столбцов таблицы (создаются, когда пользователи удаляют * или обновляют запись). * * При вызове этой function запрошенный набор изменений создается с использованием * как накопленных записей, так и текущего содержимого файла базы данных. В частности: * * <ul> * <li> Для каждой записи, сгенерированной вставкой, в базе данных * запрашивается строка с совпадающим первичным ключом. Если он найден, в набор изменений добавляется изменение INSERT *. Если такая строка не найдена, в набор изменений не добавляется * изменение. * * <li> Для каждой записи, созданной в результате обновления или удаления, в базе данных * запрашивается строка с совпадающим первичным ключом. Если такая строка * найдена и одно или несколько field, не являющихся первичными ключами, были * изменены по сравнению с их исходными значениями, в * набор изменений добавляется изменение UPDATE. Или, если такая строка не найдена в таблице, в набор изменений добавляется изменение DELETE *. Если в базе данных есть строка с совпадающим * первичным ключом, но все field содержат исходные * значения, в набор изменений не добавляется никаких изменений. * </ul> * * Это означает, среди прочего, что если строка вставлена, а затем * удалена, пока object сеанса активен, ни вставка, ни удаление * не будут присутствовать в наборе изменений. Или, если строка удалена, а затем * строка с теми же значениями первичного ключа вставлена, пока object сеанса * активен, результирующий набор изменений будет содержать изменение UPDATE вместо * DELETE и INSERT. * * Когда object сеанса отключен (см. [sqlite3session_enable()] API), * it) не накапливает записи при вставке, обновлении или удалении строк. * Это может иметь некоторые нелогичные последствия, если в одну строку * записывается более одного раза во время сеанса. Например, если строка * вставлена, когда object сеанса включен, а затем удалена, пока * тот же object сеанса отключен, запись INSERT не появится в * наборе изменений, даже если удаление произошло, пока сеанс был отключен. * Или, если одно field строки обновляется при включенном сеансе, а * затем другое field той же строки обновляется при отключенном сеансе, * результирующий набор изменений будет содержать изменение UPDATE, которое обновляет * оба field.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3session_changeset`](../db.lm2#L27372):**

```lm2
db\sql\sqlite3\sqlite3session_changeset(input_pSession input_pnChangeset input_ppChangeset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:11847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11847) · [sqlite3.h:11953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11953) · [sqlite3.c:12275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12275) · [sqlite3.c:12276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12276) · [sqlite3.c:12277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12277)


<a id="method-capi_a1d51bebcc7916a6"></a>
## `sqlite3session_changeset_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pSession` | `@sqlite3_session` | — |

**Тип результата LMX:** `sqlite3_int64`.

```c
SQLITE_API sqlite3_int64 sqlite3session_changeset_size ( sqlite3_session * pSession )
```

* CAPI3REF: возвращает верхний предел размера набора изменений * METHOD: sqlite3_session * * По умолчанию эта function всегда возвращает 0. Чтобы он возвращал * полезный результат, object sqlite3_session должен быть сконфигурирован * для включения этого API с помощью sqlite3session_object_config() с * глаголом SQLITE_SESSION_OBJCONFIG_SIZE. * * Если эта function включена, она возвращает верхний предел в byte для размера * набора изменений, который мог бы быть создан, если бы был * вызван sqlite3session_changeset(). Окончательный размер набора изменений может быть равен или меньше размера * в byte, возвращаемого этой function.

* Возвращает максимальный размер вывода sqlite3session_changeset().

**Нативный результат:** `sqlite3_int64`.

**Форма вызова [`sqlite3session_changeset_size`](../db.lm2#L29260):**

```lm2
db\sql\sqlite3\sqlite3session_changeset_size(input_pSession)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:238440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L238440) · [sqlite3.h:11959](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11959) · [sqlite3.h:11973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11973)


<a id="method-capi_8a43cb2b277f5b6a"></a>
## `sqlite3session_changeset_strm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pSession` | `@sqlite3_session` | — |
| `xOutput` | `sqlite3session_changeset_strm_xOutput_callback` | — |
| `pOut` | `@` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3session_changeset_strm ( sqlite3_session * pSession , int ( * xOutput ) ( void * pOut , const void * pData , int nData ) , void * pOut )
```

* Потоковая версия sqlite3session_changeset().

**Нативный результат:** `int`.

**Форма вызова [`sqlite3session_changeset_strm`](../db.lm2#L27404):**

```lm2
db\sql\sqlite3\sqlite3session_changeset_strm(input_pSession input_xOutput input_pOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:238309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L238309) · [sqlite3.h:13389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13389)


<a id="method-capi_ec6ed651229c9f77"></a>
## `sqlite3session_config`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `op` | `int` | — |
| `pArg` | `@` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3session_config ( int op , void * pArg )
```

* CAPI3REF: Настройка глобальных parameter * * Интерфейс sqlite3session_config() используется для внесения глобальных конфигурационных * изменений в модуль сеансов с целью настройки его под конкретные нужды * приложения. * * Интерфейс sqlite3session_config() не является потокобезопасным. Если он вызывается * в то время, как любой другой thread находится внутри любого другого method сеанса, * результаты не определены. Более того, если он вызывается после создания любых object, связанных с сеансами *, результаты также не определены. * * Первый argument function sqlite3session_config() должен быть одной из * констант SQLITE_SESSION_CONFIG_XXX, определенных ниже. * Интерпретация значения (void*), передаваемого в качестве второго parameter, и * эффект вызова этой function зависит от значения * первого parameter. * * <dl> * <dt>SQLITE_SESSION_CONFIG_STRMSIZE<dd> * По умолчанию интерфейсы потоковой передачи модуля сеансов пытаются вводить * и выводить данные порциями примерно 1 KiB. Этот операнд может использоваться * для установки и запроса значения этого parameter конфигурации. pointer *, передаваемый в качестве второго argument, должен указывать на значение type (int). * Если это значение больше, чем 0, оно используется в качестве нового размера фрагмента * потоковых данных как для ввода, так и для вывода. Перед возвратом значение (int), * на которое указывает pArg, устанавливается на конечное значение размера фрагмента интерфейса потоковой передачи *. * </dl> * * Эта function возвращает SQLITE_OK в случае успеха или error code SQLite * в противном случае.

* Глобальная конфигурация

**Нативный результат:** `int`.

**Форма вызова [`sqlite3session_config`](../db.lm2#L25108):**

```lm2
db\sql\sqlite3\sqlite3session_config(input_op input_pArg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:242368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L242368) · [sqlite3.h:13415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13415) · [sqlite3.h:13448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13448)


<a id="method-capi_7962fd7e9d2a92a1"></a>
## `sqlite3session_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | Handle database |
| `zDb` | `const_char_ptr` | Имя database, например "main". |
| `ppSession` | `@@sqlite3_session` | [out] Новый session object. |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3session_create ( sqlite3 * db , const char * zDb , sqlite3_session * * ppSession )
```

* CAPI3REF: Создать новый object сеанса * CONSTRUCTOR: sqlite3_session * * Создать новый object сеанса, прикрепленный к handle базы данных db. В случае успеха * pointer на новый object записывается в *ppSession и * возвращается SQLITE_OK. В случае возникновения ошибки для *ppSession устанавливается значение NULL и возвращается error code SQLite * (например, SQLITE_NOMEM). * * Возможно создание нескольких object сеанса, прикрепленных к одному * handle базы данных. * * object сеанса, созданные с помощью этой function, должны быть удалены с помощью function * [sqlite3session_delete()] до того, как handle базы данных, к которому они * присоединены, сам закроется. Если handle базы данных закрыт до * удаления object сеанса, то результаты вызова любой function модуля сеанса *, включая [sqlite3session_delete()] для object сеанса *, не определены. * * Поскольку модуль сеанса использует [sqlite3_preupdate_hook()] API, it *, приложение не может зарегистрировать ловушку предварительного обновления * для handle базы данных, к которому прикреплен один или несколько object сеанса. Также * невозможно создать object сеанса, прикрепленный к handle базы данных, * для которого уже определен крючок предварительного обновления. Результаты попытки * любой из этих вещей не определены. * * object сеанса будет использоваться для создания наборов изменений для таблиц в * базе данных zDb, где zDb — это либо "main", либо "temp", либо имя * присоединенной базы данных. Это не ошибка, если база данных zDb не присоединена * к базе данных при создании object сеанса.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3session_create`](../db.lm2#L26231):**

```lm2
db\sql\sqlite3\sqlite3session_create(input_db input_zDb input_ppSession)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:11617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11617) · [sqlite3.h:11648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11648) · [sqlite3.c:11970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11970) · [sqlite3.c:11972](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11972) · [sqlite3.c:11971](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11971)


<a id="method-capi_d2ffd7ed60140f23"></a>
## `sqlite3session_delete`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pSession` | `@sqlite3_session` | — |

```c
SQLITE_API void sqlite3session_delete ( sqlite3_session * pSession )
```

* CAPI3REF: удалить object сеанса * DESTRUCTOR: sqlite3_session * * Удалить object сеанса, ранее выделенный с помощью * [sqlite3session_create()]. После удаления object сеанса * результаты попытки использования pSession с любой другой function модуля сеанса * не определены. * * object сеанса должны быть удалены до закрытия handle базы данных, к которому они * прикреплены. Подробности см. в документации * [sqlite3session_create()].

* Удалить object сеанса, ранее выделенный с помощью sqlite3session_create().

**Нативный результат:** `void`.

**Форма вызова [`sqlite3session_delete`](../db.lm2#L29279):**

```lm2
db\sql\sqlite3\sqlite3session_delete(input_pSession)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:237476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L237476) · [sqlite3.h:11654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11654) · [sqlite3.h:11667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11667)


<a id="method-capi_8bca689cbb705c6e"></a>
## `sqlite3session_diff`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pSession` | `@sqlite3_session` | — |
| `zFromDb` | `const_char_ptr` | — |
| `zTbl` | `const_char_ptr` | — |
| `pzErrMsg` | `@@char` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3session_diff ( sqlite3_session * pSession , const char * zFromDb , const char * zTbl , char * * pzErrMsg )
```

* CAPI3REF: загрузка разницы между таблицами в сеанс * METHOD: sqlite3_session * * Если он еще не прикреплен к object сеанса, переданному в качестве первого * argument, эта function присоединяет таблицу zTbl таким же образом, как * function [sqlite3session_attach()]. Если zTbl не существует или * не имеет первичного ключа, эта function неактивна (но не возвращает * ошибку). * * argument zFromDb должен быть именем базы данных ("main", "temp" etc.) * прикрепленным к тому же handle базы данных, что и object сеанса, который содержит * таблицу, совместимую с таблицей, прикрепленной к сеансу с помощью этой function. * Таблица считается совместимой, если она: * * <ul> * <li>  имеет одинаковое имя, * <li> имеет одинаковый набор столбцов, объявленных в том же порядке, и * <li> имеет одинаковое определение PRIMARY KEY . * </ul> * * Если таблицы несовместимы, возвращается SQLITE_SCHEMA. Если таблицы * совместимы, но не содержат столбцов PRIMARY KEY , это не является ошибкой, * но никакие изменения в object сеанса не добавляются. Как и в случае с другими сеансовыми * API, таблицы без ключей PRIMARY просто игнорируются. * * Эта function добавляет набор изменений к object сеанса, который можно * использовать для обновления таблицы в базе данных zFrom (назовем ее "from-table") * так, чтобы ее содержимое было таким же, как таблица, прикрепленная к object сеанса * (назовем ее "to-table"). В частности: * * <ul> * <li> Для каждой строки (первичного ключа), которая существует в таблице to, но не в * таблице from, к object сеанса добавляется record INSERT. * * <li> Для каждой строки (первичного ключа), которая существует в таблице to, но не в * таблице from, к object сеанса добавляется record DELETE. * * <li> Для каждой строки (первичного ключа), которая существует в обеих таблицах, но содержит * разные значения, отличные от PK, в * сеанс добавляется record UPDATE. * </ul> * * Чтобы уточнить: если эта function вызывается, а затем создается набор изменений * с использованием [sqlite3session_changeset()], то после применения этого набора изменений к * базе данных zFrom содержимое двух совместимых таблиц будет * идентичным. * * Если вызов этой function не является пустым, как описано выше, это * ошибка, если база данных zFrom не существует или не содержит требуемой * совместимой таблицы. * * Если операция прошла успешно, возвращается SQLITE_OK. В противном случае error code SQLite*. В этом случае, если argument pzErrMsg не равен NULL, *pzErrMsg * , можно установить его так, чтобы он указывал на buffer, содержащий * сообщение об ошибке на английском языке. Ответственность за освобождение этого buffer с помощью * sqlite3_free() лежит на вызывающем object.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3session_diff`](../db.lm2#L27307):**

```lm2
db\sql\sqlite3\sqlite3session_diff(input_pSession input_zFromDb input_zTbl input_pzErrMsg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:11975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11975) · [sqlite3.h:12033](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12033)


<a id="method-capi_8144953da61c8de2"></a>
## `sqlite3session_enable`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pSession` | `@sqlite3_session` | — |
| `bEnable` | `int` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3session_enable ( sqlite3_session * pSession , int bEnable )
```

* CAPI3REF: включить или отключить object сеанса * METHOD: sqlite3_session * * Включить или отключить record изменений object сеанса. Если * включено, object сеанса записывает изменения, внесенные в базу данных. При * отключении - нет. Вновь созданный object сеанса включен. * Обратитесь к документации по [sqlite3session_changeset()] для получения более подробной * информации о том, как включение и отключение object сеанса влияет * на возможные наборы изменений. * * Передача нуля в эту function отключает сеанс. Передача значения * больше нуля включает это. Передача значения меньше нуля является * недействующей операцией и может использоваться для запроса текущего состояния сеанса. * * return value указывает окончательное состояние object сеанса: 0, если * сеанс отключен, или 1, если он включен.

* Включите или отключите object сеанса, переданный в качестве первого argument.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3session_enable`](../db.lm2#L27322):**

```lm2
db\sql\sqlite3\sqlite3session_enable(input_pSession input_bEnable)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:238349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L238349) · [sqlite3.h:11715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11715) · [sqlite3.h:11733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11733)


<a id="method-capi_d54dc8c78a1edcd3"></a>
## `sqlite3session_indirect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pSession` | `@sqlite3_session` | — |
| `bIndirect` | `int` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3session_indirect ( sqlite3_session * pSession , int bIndirect )
```

* CAPI3REF: установка или снятие flag косвенного изменения * METHOD: sqlite3_session * * Каждое изменение, записанное object сеанса, помечается как прямое или * косвенное. Изменение помечается как косвенное, если: * * <ul> * <li> flag object сеанса "indirect" устанавливается при * внесении изменения, или * <li> Изменение вносится триггером SQL или действием внешнего ключа *, а не непосредственно в результате оператора SQL пользователя. * </ul> * * Если на одну строку влияет более чем одна операция в течение сеанса, * тогда изменение считается косвенным, если все операции соответствуют критериям * для косвенного изменения, указанным выше, или прямым в противном случае. * * Эта function используется для установки, очистки или запроса косвенного * flag object сеанса. Если второй argument, переданный в эту function, равен нулю, то косвенный flag * сбрасывается. Если оно больше нуля, устанавливается косвенный flag *. Передача значения меньше нуля не изменяет * текущее значение косвенного flag и может использоваться для запроса текущего состояния * косвенного flag для указанного object сеанса. * * return value указывает окончательное состояние косвенного flag: 0, если * он сброшен, или 1, если он установлен.

* Включите или отключите object сеанса, переданный в качестве первого argument.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3session_indirect`](../db.lm2#L27337):**

```lm2
db\sql\sqlite3\sqlite3session_indirect(input_pSession input_bIndirect)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:238363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L238363) · [sqlite3.h:11735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11735) · [sqlite3.h:11763](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11763)


<a id="method-capi_cbcc6ec156c6ab6c"></a>
## `sqlite3session_isempty`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pSession` | `@sqlite3_session` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3session_isempty ( sqlite3_session * pSession )
```

* CAPI3REF: Проверьте, записаны ли в наборе изменений какие-либо изменения. * * Возвращает ненулевое значение, если никакие изменения в присоединенных таблицах не были записаны * object сеанса, переданным в качестве первого argument. В противном случае, если было записано одно или * несколько изменений, верните ноль. * * Даже если эта function возвращает ноль, возможно, что вызов * [sqlite3session_changeset()] для handle сеанса все равно может вернуть * набор изменений, не содержащий никаких изменений. Это может произойти, когда строка в * присоединенной таблице изменяется, а затем позднее * восстанавливаются исходные значения. Однако, если эта function возвращает ненулевое значение, то * гарантировано, что вызов sqlite3session_changeset() вернет * набор изменений, содержащий нулевые изменения.

* Возвращает true, если в отслеживаемых таблицах не было зарегистрировано никаких изменений.
* object сеанса, переданным в качестве единственного argument.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3session_isempty`](../db.lm2#L29247):**

```lm2
db\sql\sqlite3\sqlite3session_isempty(input_pSession)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:238377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L238377) · [sqlite3.h:12076](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12076) · [sqlite3.h:12091](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12091)


<a id="method-capi_bc6c53a119a941c5"></a>
## `sqlite3session_memory_used`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pSession` | `@sqlite3_session` | — |

**Тип результата LMX:** `sqlite3_int64`.

```c
SQLITE_API sqlite3_int64 sqlite3session_memory_used ( sqlite3_session * pSession )
```

* CAPI3REF: Запрос объема динамической memory, используемой object сеанса. * * Этот API возвращает общий объем динамической memory в byte, * используемый в данный момент object сеанса, переданным в качестве единственного argument.

* Возвращает объем используемой heap memory.

**Нативный результат:** `sqlite3_int64`.

**Форма вызова [`sqlite3session_memory_used`](../db.lm2#L29267):**

```lm2
db\sql\sqlite3\sqlite3session_memory_used(input_pSession)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:238394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L238394) · [sqlite3.h:12093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12093) · [sqlite3.h:12099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12099)


<a id="method-capi_566fc9d9dd64a5f0"></a>
## `sqlite3session_object_config`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@sqlite3_session` | — |
| `op` | `int` | — |
| `pArg` | `@` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3session_object_config ( sqlite3_session * , int op , void * pArg )
```

* CAPI3REF: Настройка object сеанса * METHOD: sqlite3_session * * Этот method используется для настройки object сеанса * после его создания. В настоящее время единственными допустимыми значениями второго parameter являются * [SQLITE_SESSION_OBJCONFIG_SIZE] и [SQLITE_SESSION_OBJCONFIG_ROWID]. *

* Настройте object сеанса, передаваемый в качестве первого argument.

**Нативный результат:** `int`.

**Форма вызова [`sqlite3session_object_config`](../db.lm2#L27354):**

```lm2
db\sql\sqlite3\sqlite3session_object_config(input_arg1 input_op input_pArg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:238401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L238401) · [sqlite3.h:11669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11669) · [sqlite3.h:11678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11678)


<a id="method-capi_ebcad9c7f9975360"></a>
## `sqlite3session_patchset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pSession` | `@sqlite3_session` | Объект session |
| `pnPatchset` | `@int` | [out] Размер buffer по *ppPatchset |
| `ppPatchset` | `@@` | [out] Buffer с patchset |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3session_patchset ( sqlite3_session * pSession , int * pnPatchset , void * * ppPatchset )
```

* CAPI3REF: Создание набора исправлений из object сеанса * METHOD: sqlite3_session * *  Различия между набором исправлений и набором изменений заключаются в следующем: * * record <ul> * <li> DELETE  состоят только из field первичного ключа. * Исходные значения других field опускаются. * <li> Исходные значения всех измененных field исключаются из record * UPDATE. * </ul> * * Большой двоичный object набора исправлений может использоваться с актуальными версиями всех * sqlite3changeset_xxx API  function, за исключением sqlite3changeset_invert(), * которая возвращает SQLITE_CORRUPT, если ему передан набор исправлений. Аналогично, * попытка использовать большой двоичный object набора исправлений со старыми версиями API * sqlite3changeset_xxx также вызывает ошибку SQLITE_CORRUPT. * * Поскольку field "old.*", не относящиеся к первичному ключу, опущены, * конфликты SQLITE_CHANGESET_DATA не могут быть обнаружены или сообщены, если набор исправлений * передается в sqlite3changeset_apply() API. . Другие type конфликтов работают * так же, как и для наборов изменений. * * Изменения внутри патчсета упорядочиваются так же, как и для наборов изменений, * сгенерированных function sqlite3session_changeset() (т.е. все изменения для * одной таблицы группируются вместе, таблицы отображаются в том порядке, в котором * они были прикреплены к object сеанса).

**Нативный результат:** `int`.

**Форма вызова [`sqlite3session_patchset`](../db.lm2#L27389):**

```lm2
db\sql\sqlite3\sqlite3session_patchset(input_pSession input_pnPatchset input_ppPatchset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:12041](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12041) · [sqlite3.h:12070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12070) · [sqlite3.c:12392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12392) · [sqlite3.c:12393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12393) · [sqlite3.c:12394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12394)


<a id="method-capi_faa40046c9489353"></a>
## `sqlite3session_patchset_strm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pSession` | `@sqlite3_session` | — |
| `xOutput` | `sqlite3session_patchset_strm_xOutput_callback` | — |
| `pOut` | `@` | — |

**Тип результата LMX:** `int`.

```c
SQLITE_API int sqlite3session_patchset_strm ( sqlite3_session * pSession , int ( * xOutput ) ( void * pOut , const void * pData , int nData ) , void * pOut )
```

* Потоковая версия sqlite3session_patchset().

**Нативный результат:** `int`.

**Форма вызова [`sqlite3session_patchset_strm`](../db.lm2#L27419):**

```lm2
db\sql\sqlite3\sqlite3session_patchset_strm(input_pSession input_xOutput input_pOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.c:238321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L238321) · [sqlite3.h:13394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13394)


<a id="method-capi_93208dd99399029e"></a>
## `sqlite3session_table_filter`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pSession` | `@sqlite3_session` | Объект session |
| `xFilter` | `sqlite3session_table_filter_xFilter_callback` | — |
| `pCtx` | `@` | Первый аргумент, передаваемый xFilter |

```c
SQLITE_API void sqlite3session_table_filter ( sqlite3_session * pSession , int ( * xFilter ) ( void * pCtx , const char * zTab ) , void * pCtx )
```

* CAPI3REF: Установите фильтр таблицы для object сеанса. * METHOD: sqlite3_session * * Второй argument (xFilter) — это "filter callback". Для изменений строк * в таблицах, которые не привязаны к object Session, вызывается фильтр *, чтобы определить, следует ли отслеживать изменения в строках таблицы или нет. * Если xFilter возвращает 0, изменения не отслеживаются. Обратите внимание, что после * присоединения таблицы xFilter больше не будет вызываться.

**Нативный результат:** `void`.

**Форма вызова [`sqlite3session_table_filter`](../db.lm2#L27436):**

```lm2
db\sql\sqlite3\sqlite3session_table_filter(input_pSession input_xFilter input_pCtx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite3.h:11828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11828) · [sqlite3.h:11838](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11838) · [sqlite3.c:12165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12165) · [sqlite3.c:12160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12160)
