# Redis

[Все группы операторов](../operators.ru.md)

Группа: `db\redis`.

## Библиотеки

- [hiredis](#library-databases-hiredis)
- [APR-util](#library-platform-extra-apr-util)

<a id="library-databases-hiredis"></a>
## hiredis

Форматирование Redis/RESP, пошаговый разбор и операции соединения. Значения ответов, контексты и буферы команд имеют разные функции освобождения.

[Справка библиотеки](../../docs/core_catalog/bindings/databases_hiredis.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/databases_hiredis.lm3) · [Каталог операций](../../docs/core_catalog/catalog/databases_hiredis.lmx)

### Пример

Сериализация команды PING из одного аргумента и проверка точного числа байтов RESP.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_databases_hiredis\capi_4a84191e1a0e863d(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `target` | A writable sds output slot initialized to native null; receives an owned allocated command. |
| `argc` | `1` — Argument count. |
| `argv` | A native pointer array containing one zero-terminated string PING. |
| `argvlen` | A readable native size\_t array \[4\] giving the exact argument byte length. |

Условия примера:

- Release the returned command with redisFreeSdsCommand after inspecting it. The example does not open a Redis connection.

В проверке примера ожидается: `14`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/databases_hiredis.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `hiredis/adapters/ae.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\redis\redisAeAddRead`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/ae.h#L59) | `static void redisAeAddRead ( void * privdata )` |
| [`db\redis\redisAeAddWrite`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/ae.h#L77) | `static void redisAeAddWrite ( void * privdata )` |
| [`db\redis\redisAeAttach`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/ae.h#L102) | `static int redisAeAttach ( aeEventLoop * loop , redisAsyncContext * ac )` |
| [`db\redis\redisAeCleanup`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/ae.h#L95) | `static void redisAeCleanup ( void * privdata )` |
| [`db\redis\redisAeDelRead`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/ae.h#L68) | `static void redisAeDelRead ( void * privdata )` |
| [`db\redis\redisAeDelWrite`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/ae.h#L86) | `static void redisAeDelWrite ( void * privdata )` |
| [`db\redis\redisAeReadEvent`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/ae.h#L45) | `static void redisAeReadEvent ( aeEventLoop * el , int fd , void * privdata , int mask )` |
| [`db\redis\redisAeWriteEvent`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/ae.h#L52) | `static void redisAeWriteEvent ( aeEventLoop * el , int fd , void * privdata , int mask )` |

#### `hiredis/adapters/glib.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\redis\redis_source_add_read`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/glib.h#L17) | `static void redis_source_add_read ( gpointer data )` |
| [`db\redis\redis_source_add_write`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/glib.h#L35) | `static void redis_source_add_write ( gpointer data )` |
| [`db\redis\redis_source_check`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/glib.h#L81) | `static gboolean redis_source_check ( GSource * source )` |
| [`db\redis\redis_source_cleanup`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/glib.h#L53) | `static void redis_source_cleanup ( gpointer data )` |
| [`db\redis\redis_source_del_read`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/glib.h#L26) | `static void redis_source_del_read ( gpointer data )` |
| [`db\redis\redis_source_del_write`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/glib.h#L44) | `static void redis_source_del_write ( gpointer data )` |
| [`db\redis\redis_source_dispatch`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/glib.h#L88) | `static gboolean redis_source_dispatch ( GSource * source , GSourceFunc callback , gpointer user_data )` |
| [`db\redis\redis_source_finalize`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/glib.h#L112) | `static void redis_source_finalize ( GSource * source )` |
| [`db\redis\redis_source_new`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/glib.h#L123) | `static GSource * redis_source_new ( redisAsyncContext * ac )` |
| [`db\redis\redis_source_prepare`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/glib.h#L72) | `static gboolean redis_source_prepare ( GSource * source , gint * timeout_ )` |

#### `hiredis/adapters/ivykis.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\redis\redisIvykisAddRead`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/ivykis.h#L22) | `static void redisIvykisAddRead ( void * privdata )` |
| [`db\redis\redisIvykisAddWrite`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/ivykis.h#L32) | `static void redisIvykisAddWrite ( void * privdata )` |
| [`db\redis\redisIvykisAttach`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/ivykis.h#L49) | `static int redisIvykisAttach ( redisAsyncContext * ac )` |
| [`db\redis\redisIvykisCleanup`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/ivykis.h#L42) | `static void redisIvykisCleanup ( void * privdata )` |
| [`db\redis\redisIvykisDelRead`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/ivykis.h#L27) | `static void redisIvykisDelRead ( void * privdata )` |
| [`db\redis\redisIvykisDelWrite`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/ivykis.h#L37) | `static void redisIvykisDelWrite ( void * privdata )` |
| [`db\redis\redisIvykisReadEvent`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/ivykis.h#L12) | `static void redisIvykisReadEvent ( void * arg )` |
| [`db\redis\redisIvykisWriteEvent`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/ivykis.h#L17) | `static void redisIvykisWriteEvent ( void * arg )` |

#### `hiredis/adapters/libev.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\redis\redisLibevAddRead`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libev.h#L67) | `static void redisLibevAddRead ( void * privdata )` |
| [`db\redis\redisLibevAddWrite`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libev.h#L89) | `static void redisLibevAddWrite ( void * privdata )` |
| [`db\redis\redisLibevAttach`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libev.h#L151) | `static int redisLibevAttach ( EV_P_ redisAsyncContext * ac )` |
| [`db\redis\redisLibevCleanup`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libev.h#L119) | `static void redisLibevCleanup ( void * privdata )` |
| [`db\redis\redisLibevDelRead`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libev.h#L78) | `static void redisLibevDelRead ( void * privdata )` |
| [`db\redis\redisLibevDelWrite`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libev.h#L100) | `static void redisLibevDelWrite ( void * privdata )` |
| [`db\redis\redisLibevReadEvent`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libev.h#L47) | `static void redisLibevReadEvent ( EV_P_ ev_io * watcher , int revents )` |
| [`db\redis\redisLibevSetTimeout`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libev.h#L136) | `static void redisLibevSetTimeout ( void * privdata , struct timeval tv )` |
| [`db\redis\redisLibevStopTimer`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libev.h#L111) | `static void redisLibevStopTimer ( void * privdata )` |
| [`db\redis\redisLibevTimeout`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libev.h#L127) | `static void redisLibevTimeout ( EV_P_ ev_timer * timer , int revents )` |
| [`db\redis\redisLibevWriteEvent`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libev.h#L57) | `static void redisLibevWriteEvent ( EV_P_ ev_io * watcher , int revents )` |

#### `hiredis/adapters/libevent.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\redis\redisLibeventAddRead`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libevent.h#L106) | `static void redisLibeventAddRead ( void * privdata )` |
| [`db\redis\redisLibeventAddWrite`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libevent.h#L114) | `static void redisLibeventAddWrite ( void * privdata )` |
| [`db\redis\redisLibeventAttach`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libevent.h#L146) | `static int redisLibeventAttach ( redisAsyncContext * ac , struct event_base * base )` |
| [`db\redis\redisLibeventCleanup`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libevent.h#L122) | `static void redisLibeventCleanup ( void * privdata )` |
| [`db\redis\redisLibeventDelRead`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libevent.h#L110) | `static void redisLibeventDelRead ( void * privdata )` |
| [`db\redis\redisLibeventDelWrite`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libevent.h#L118) | `static void redisLibeventDelWrite ( void * privdata )` |
| [`db\redis\redisLibeventDestroy`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libevent.h#L49) | `static void redisLibeventDestroy ( redisLibeventEvents * e )` |
| [`db\redis\redisLibeventHandler`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libevent.h#L53) | `static void redisLibeventHandler ( evutil_socket_t fd , short event , void * arg )` |
| [`db\redis\redisLibeventSetTimeout`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libevent.h#L138) | `static void redisLibeventSetTimeout ( void * privdata , struct timeval tv )` |
| [`db\redis\redisLibeventUpdate`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libevent.h#L82) | `static void redisLibeventUpdate ( void * privdata , short flag , int isRemove )` |

#### `hiredis/adapters/libhv.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\redis\redisLibhvAddRead`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libhv.h#L25) | `static void redisLibhvAddRead ( void * privdata )` |
| [`db\redis\redisLibhvAddWrite`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libhv.h#L35) | `static void redisLibhvAddWrite ( void * privdata )` |
| [`db\redis\redisLibhvAttach`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libhv.h#L87) | `static int redisLibhvAttach ( redisAsyncContext * ac , hloop_t * loop )` |
| [`db\redis\redisLibhvCleanup`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libhv.h#L45) | `static void redisLibhvCleanup ( void * privdata )` |
| [`db\redis\redisLibhvDelRead`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libhv.h#L30) | `static void redisLibhvDelRead ( void * privdata )` |
| [`db\redis\redisLibhvDelWrite`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libhv.h#L40) | `static void redisLibhvDelWrite ( void * privdata )` |
| [`db\redis\redisLibhvHandleEvents`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libhv.h#L13) | `static void redisLibhvHandleEvents ( hio_t * io )` |
| [`db\redis\redisLibhvSetTimeout`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libhv.h#L62) | `static void redisLibhvSetTimeout ( void * privdata , struct timeval tv )` |
| [`db\redis\redisLibhvTimeout`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libhv.h#L57) | `static void redisLibhvTimeout ( htimer_t * timer )` |

#### `hiredis/adapters/libsdevent.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\redis\redisLibsdeventAddRead`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libsdevent.h#L66) | `static void redisLibsdeventAddRead ( void * userdata )` |
| [`db\redis\redisLibsdeventAddWrite`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libsdevent.h#L94) | `static void redisLibsdeventAddWrite ( void * userdata )` |
| [`db\redis\redisLibsdeventAttach`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libsdevent.h#L147) | `static int redisLibsdeventAttach ( redisAsyncContext * ac , struct sd_event * event )` |
| [`db\redis\redisLibsdeventCleanup`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libsdevent.h#L122) | `static void redisLibsdeventCleanup ( void * userdata )` |
| [`db\redis\redisLibsdeventDelRead`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libsdevent.h#L82) | `static void redisLibsdeventDelRead ( void * userdata )` |
| [`db\redis\redisLibsdeventDelWrite`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libsdevent.h#L110) | `static void redisLibsdeventDelWrite ( void * userdata )` |
| [`db\redis\redisLibsdeventDestroy`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libsdevent.h#L20) | `static void redisLibsdeventDestroy ( redisLibsdeventEvents * e )` |
| [`db\redis\redisLibsdeventHandler`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libsdevent.h#L39) | `static int redisLibsdeventHandler ( sd_event_source * s , int fd , uint32_t event , void * userdata )` |
| [`db\redis\redisLibsdeventSetTimeout`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libsdevent.h#L136) | `static void redisLibsdeventSetTimeout ( void * userdata , struct timeval tv )` |
| [`db\redis\redisLibsdeventTimeoutHandler`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libsdevent.h#L31) | `static int redisLibsdeventTimeoutHandler ( sd_event_source * s , uint64_t usec , void * userdata )` |

#### `hiredis/adapters/libuv.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\redis\on_handle_close`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libuv.h#L91) | `static void on_handle_close ( uv_handle_t * handle )` |
| [`db\redis\on_timer_close`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libuv.h#L81) | `static void on_timer_close ( uv_handle_t * handle )` |
| [`db\redis\redisLibuvAddRead`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libuv.h#L30) | `static void redisLibuvAddRead ( void * privdata )` |
| [`db\redis\redisLibuvAddWrite`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libuv.h#L56) | `static void redisLibuvAddWrite ( void * privdata )` |
| [`db\redis\redisLibuvAttach`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libuv.h#L141) | `static int redisLibuvAttach ( redisAsyncContext * ac , uv_loop_t * loop )` |
| [`db\redis\redisLibuvCleanup`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libuv.h#L130) | `static void redisLibuvCleanup ( void * privdata )` |
| [`db\redis\redisLibuvDelRead`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libuv.h#L43) | `static void redisLibuvDelRead ( void * privdata )` |
| [`db\redis\redisLibuvDelWrite`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libuv.h#L69) | `static void redisLibuvDelWrite ( void * privdata )` |
| [`db\redis\redisLibuvPoll`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libuv.h#L17) | `static void redisLibuvPoll ( uv_poll_t * handle , int status , int events )` |
| [`db\redis\redisLibuvSetTimeout`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libuv.h#L114) | `static void redisLibuvSetTimeout ( void * privdata , struct timeval tv )` |
| [`db\redis\redisLibuvTimeout`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/libuv.h#L105) | `static void redisLibuvTimeout ( uv_timer_t * timer , int status )` |

#### `hiredis/adapters/macosx.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\redis\freeRedisRunLoop`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/macosx.h#L48) | `static int freeRedisRunLoop ( RedisRunLoop * redisRunLoop )` |
| [`db\redis\redisMacOSAddRead`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/macosx.h#L63) | `static void redisMacOSAddRead ( void * privdata )` |
| [`db\redis\redisMacOSAddWrite`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/macosx.h#L73) | `static void redisMacOSAddWrite ( void * privdata )` |
| [`db\redis\redisMacOSAsyncCallback`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/macosx.h#L88) | `static void redisMacOSAsyncCallback ( CFSocketRef __unused s , CFSocketCallBackType callbackType , CFDataRef __unused address , const void __unused * data , void * info )` |
| [`db\redis\redisMacOSAttach`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/macosx.h#L105) | `static int redisMacOSAttach ( redisAsyncContext * redisAsyncCtx , CFRunLoopRef runLoop )` |
| [`db\redis\redisMacOSCleanup`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/macosx.h#L83) | `static void redisMacOSCleanup ( void * privdata )` |
| [`db\redis\redisMacOSDelRead`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/macosx.h#L68) | `static void redisMacOSDelRead ( void * privdata )` |
| [`db\redis\redisMacOSDelWrite`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/macosx.h#L78) | `static void redisMacOSDelWrite ( void * privdata )` |

#### `hiredis/adapters/poll.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\redis\redisPollAddRead`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/poll.h#L129) | `static void redisPollAddRead ( void * data )` |
| [`db\redis\redisPollAddWrite`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/poll.h#L139) | `static void redisPollAddWrite ( void * data )` |
| [`db\redis\redisPollAttach`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/poll.h#L166) | `static int redisPollAttach ( redisAsyncContext * ac )` |
| [`db\redis\redisPollCleanup`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/poll.h#L149) | `static void redisPollCleanup ( void * data )` |
| [`db\redis\redisPollDelRead`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/poll.h#L134) | `static void redisPollDelRead ( void * data )` |
| [`db\redis\redisPollDelWrite`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/poll.h#L144) | `static void redisPollDelWrite ( void * data )` |
| [`db\redis\redisPollGetNow`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/poll.h#L34) | `static double redisPollGetNow ( void )` |
| [`db\redis\redisPollScheduleTimer`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/poll.h#L159) | `static void redisPollScheduleTimer ( void * data , struct timeval tv )` |
| [`db\redis\redisPollTick`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/poll.h#L52) | `static int redisPollTick ( redisAsyncContext * ac , double timeout )` |
| [`db\redis\redisPollTimevalToDouble`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/poll.h#L28) | `static double redisPollTimevalToDouble ( struct timeval * tv )` |

#### `hiredis/adapters/redismoduleapi.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\redis\redisModuleAddRead`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/redismoduleapi.h#L36) | `static inline void redisModuleAddRead ( void * privdata )` |
| [`db\redis\redisModuleAddWrite`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/redismoduleapi.h#L52) | `static inline void redisModuleAddWrite ( void * privdata )` |
| [`db\redis\redisModuleAttach`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/redismoduleapi.h#L113) | `static inline int redisModuleAttach ( redisAsyncContext * ac , RedisModuleCtx * module_ctx )` |
| [`db\redis\redisModuleCleanup`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/redismoduleapi.h#L76) | `static inline void redisModuleCleanup ( void * privdata )` |
| [`db\redis\redisModuleCompatibilityCheck`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/redismoduleapi.h#L103) | `static inline int redisModuleCompatibilityCheck ( void )` |
| [`db\redis\redisModuleDelRead`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/redismoduleapi.h#L44) | `static inline void redisModuleDelRead ( void * privdata )` |
| [`db\redis\redisModuleDelWrite`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/redismoduleapi.h#L60) | `static inline void redisModuleDelWrite ( void * privdata )` |
| [`db\redis\redisModuleReadEvent`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/redismoduleapi.h#L20) | `static inline void redisModuleReadEvent ( int fd , void * privdata , int mask )` |
| [`db\redis\redisModuleSetTimeout`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/redismoduleapi.h#L92) | `static inline void redisModuleSetTimeout ( void * privdata , struct timeval tv )` |
| [`db\redis\redisModuleStopTimer`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/redismoduleapi.h#L68) | `static inline void redisModuleStopTimer ( void * privdata )` |
| [`db\redis\redisModuleTimeout`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/redismoduleapi.h#L84) | `static inline void redisModuleTimeout ( RedisModuleCtx * ctx , void * privdata )` |
| [`db\redis\redisModuleWriteEvent`](../../third_party/lmx_c99_compact/vendor/hiredis/adapters/redismoduleapi.h#L28) | `static inline void redisModuleWriteEvent ( int fd , void * privdata , int mask )` |

#### `hiredis/alloc.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\redis\hi_calloc`](../../third_party/lmx_c99_compact/vendor/hiredis/alloc.h#L85) | `void * hi_calloc ( size_t nmemb , size_t size )` |
| [`db\redis\hi_free`](../../third_party/lmx_c99_compact/vendor/hiredis/alloc.h#L88) | `void hi_free ( void * ptr )` |
| [`db\redis\hi_malloc`](../../third_party/lmx_c99_compact/vendor/hiredis/alloc.h#L84) | `void * hi_malloc ( size_t size )` |
| [`db\redis\hi_realloc`](../../third_party/lmx_c99_compact/vendor/hiredis/alloc.h#L86) | `void * hi_realloc ( void * ptr , size_t size )` |
| [`db\redis\hi_strdup`](../../third_party/lmx_c99_compact/vendor/hiredis/alloc.h#L87) | `char * hi_strdup ( const char * str )` |
| [`db\redis\hiredisResetAllocators`](../../third_party/lmx_c99_compact/vendor/hiredis/alloc.h#L51) | `void hiredisResetAllocators ( void )` |
| [`db\redis\hiredisSetAllocators`](../../third_party/lmx_c99_compact/vendor/hiredis/alloc.h#L50) | `hiredisAllocFuncs hiredisSetAllocators ( hiredisAllocFuncs * ha )` |

#### `hiredis/async.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\redis\redisAsyncCommand`](../../third_party/lmx_c99_compact/vendor/hiredis/async.h#L144) | `int redisAsyncCommand ( redisAsyncContext * ac , redisCallbackFn * fn , void * privdata , const char * format , ... )` |
| [`db\redis\redisAsyncCommandArgv`](../../third_party/lmx_c99_compact/vendor/hiredis/async.h#L145) | `int redisAsyncCommandArgv ( redisAsyncContext * ac , redisCallbackFn * fn , void * privdata , int argc , const char * * argv , const size_t * argvlen )` |
| [`db\redis\redisAsyncConnect`](../../third_party/lmx_c99_compact/vendor/hiredis/async.h#L120) | `redisAsyncContext * redisAsyncConnect ( const char * ip , int port )` |
| [`db\redis\redisAsyncConnectBind`](../../third_party/lmx_c99_compact/vendor/hiredis/async.h#L121) | `redisAsyncContext * redisAsyncConnectBind ( const char * ip , int port , const char * source_addr )` |
| [`db\redis\redisAsyncConnectBindWithReuse`](../../third_party/lmx_c99_compact/vendor/hiredis/async.h#L122) | `redisAsyncContext * redisAsyncConnectBindWithReuse ( const char * ip , int port , const char * source_addr )` |
| [`db\redis\redisAsyncConnectUnix`](../../third_party/lmx_c99_compact/vendor/hiredis/async.h#L124) | `redisAsyncContext * redisAsyncConnectUnix ( const char * path )` |
| [`db\redis\redisAsyncConnectWithOptions`](../../third_party/lmx_c99_compact/vendor/hiredis/async.h#L119) | `redisAsyncContext * redisAsyncConnectWithOptions ( const redisOptions * options )` |
| [`db\redis\redisAsyncDisconnect`](../../third_party/lmx_c99_compact/vendor/hiredis/async.h#L131) | `void redisAsyncDisconnect ( redisAsyncContext * ac )` |
| [`db\redis\redisAsyncFormattedCommand`](../../third_party/lmx_c99_compact/vendor/hiredis/async.h#L146) | `int redisAsyncFormattedCommand ( redisAsyncContext * ac , redisCallbackFn * fn , void * privdata , const char * cmd , size_t len )` |
| [`db\redis\redisAsyncFree`](../../third_party/lmx_c99_compact/vendor/hiredis/async.h#L132) | `void redisAsyncFree ( redisAsyncContext * ac )` |
| [`db\redis\redisAsyncHandleRead`](../../third_party/lmx_c99_compact/vendor/hiredis/async.h#L135) | `void redisAsyncHandleRead ( redisAsyncContext * ac )` |
| [`db\redis\redisAsyncHandleTimeout`](../../third_party/lmx_c99_compact/vendor/hiredis/async.h#L137) | `void redisAsyncHandleTimeout ( redisAsyncContext * ac )` |
| [`db\redis\redisAsyncHandleWrite`](../../third_party/lmx_c99_compact/vendor/hiredis/async.h#L136) | `void redisAsyncHandleWrite ( redisAsyncContext * ac )` |
| [`db\redis\redisAsyncRead`](../../third_party/lmx_c99_compact/vendor/hiredis/async.h#L138) | `void redisAsyncRead ( redisAsyncContext * ac )` |
| [`db\redis\redisAsyncSetConnectCallback`](../../third_party/lmx_c99_compact/vendor/hiredis/async.h#L125) | `int redisAsyncSetConnectCallback ( redisAsyncContext * ac , redisConnectCallback * fn )` |
| [`db\redis\redisAsyncSetConnectCallbackNC`](../../third_party/lmx_c99_compact/vendor/hiredis/async.h#L126) | `int redisAsyncSetConnectCallbackNC ( redisAsyncContext * ac , redisConnectCallbackNC * fn )` |
| [`db\redis\redisAsyncSetDisconnectCallback`](../../third_party/lmx_c99_compact/vendor/hiredis/async.h#L127) | `int redisAsyncSetDisconnectCallback ( redisAsyncContext * ac , redisDisconnectCallback * fn )` |
| [`db\redis\redisAsyncSetPushCallback`](../../third_party/lmx_c99_compact/vendor/hiredis/async.h#L129) | `redisAsyncPushFn * redisAsyncSetPushCallback ( redisAsyncContext * ac , redisAsyncPushFn * fn )` |
| [`db\redis\redisAsyncSetTimeout`](../../third_party/lmx_c99_compact/vendor/hiredis/async.h#L130) | `int redisAsyncSetTimeout ( redisAsyncContext * ac , struct timeval tv )` |
| [`db\redis\redisAsyncWrite`](../../third_party/lmx_c99_compact/vendor/hiredis/async.h#L139) | `void redisAsyncWrite ( redisAsyncContext * ac )` |
| [`db\redis\redisvAsyncCommand`](../../third_party/lmx_c99_compact/vendor/hiredis/async.h#L143) | `int redisvAsyncCommand ( redisAsyncContext * ac , redisCallbackFn * fn , void * privdata , const char * format , va_list ap )` |

#### `hiredis/dict.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\redis\dictAdd`](../../third_party/lmx_c99_compact/vendor/hiredis/dict.h#L117) | `static int dictAdd ( dict * ht , void * key , void * val )` |
| [`db\redis\dictCreate`](../../third_party/lmx_c99_compact/vendor/hiredis/dict.h#L115) | `static dict * dictCreate ( dictType * type , void * privDataPtr )` |
| [`db\redis\dictDelete`](../../third_party/lmx_c99_compact/vendor/hiredis/dict.h#L119) | `static int dictDelete ( dict * ht , const void * key )` |
| [`db\redis\dictExpand`](../../third_party/lmx_c99_compact/vendor/hiredis/dict.h#L116) | `static int dictExpand ( dict * ht , unsigned long size )` |
| [`db\redis\dictFind`](../../third_party/lmx_c99_compact/vendor/hiredis/dict.h#L121) | `static dictEntry * dictFind ( dict * ht , const void * key )` |
| [`db\redis\dictGenHashFunction`](../../third_party/lmx_c99_compact/vendor/hiredis/dict.h#L114) | `static unsigned int dictGenHashFunction ( const unsigned char * buf , int len )` |
| [`db\redis\dictInitIterator`](../../third_party/lmx_c99_compact/vendor/hiredis/dict.h#L122) | `static void dictInitIterator ( dictIterator * iter , dict * ht )` |
| [`db\redis\dictNext`](../../third_party/lmx_c99_compact/vendor/hiredis/dict.h#L123) | `static dictEntry * dictNext ( dictIterator * iter )` |
| [`db\redis\dictRelease`](../../third_party/lmx_c99_compact/vendor/hiredis/dict.h#L120) | `static void dictRelease ( dict * ht )` |
| [`db\redis\dictReplace`](../../third_party/lmx_c99_compact/vendor/hiredis/dict.h#L118) | `static int dictReplace ( dict * ht , void * key , void * val )` |

#### `hiredis/ffc.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\redis\ffc_from_chars_double`](../../third_party/lmx_c99_compact/vendor/hiredis/ffc.h#L254) | `ffc_result ffc_from_chars_double ( const char * start , const char * end , double * out )` |
| [`db\redis\ffc_from_chars_double_options`](../../third_party/lmx_c99_compact/vendor/hiredis/ffc.h#L255) | `ffc_result ffc_from_chars_double_options ( const char * start , const char * end , double * out , ffc_parse_options options )` |
| [`db\redis\ffc_from_chars_float`](../../third_party/lmx_c99_compact/vendor/hiredis/ffc.h#L263) | `ffc_result ffc_from_chars_float ( const char * start , const char * end , float * out )` |
| [`db\redis\ffc_from_chars_float_options`](../../third_party/lmx_c99_compact/vendor/hiredis/ffc.h#L264) | `ffc_result ffc_from_chars_float_options ( const char * start , const char * end , float * out , ffc_parse_options options )` |
| [`db\redis\ffc_parse_double`](../../third_party/lmx_c99_compact/vendor/hiredis/ffc.h#L211) | `ffc_result ffc_parse_double ( size_t len , const char * input , double * out )` |
| [`db\redis\ffc_parse_double_simple`](../../third_party/lmx_c99_compact/vendor/hiredis/ffc.h#L210) | `double ffc_parse_double_simple ( size_t len , const char * input , ffc_outcome * outcome )` |
| [`db\redis\ffc_parse_float`](../../third_party/lmx_c99_compact/vendor/hiredis/ffc.h#L262) | `ffc_result ffc_parse_float ( size_t len , const char * s , float * out )` |
| [`db\redis\ffc_parse_float_simple`](../../third_party/lmx_c99_compact/vendor/hiredis/ffc.h#L261) | `float ffc_parse_float_simple ( size_t len , const char * s , ffc_outcome * outcome )` |
| [`db\redis\ffc_parse_i32`](../../third_party/lmx_c99_compact/vendor/hiredis/ffc.h#L268) | `ffc_result ffc_parse_i32 ( size_t len , const char * input , int base , int32_t * out )` |
| [`db\redis\ffc_parse_i32_simple`](../../third_party/lmx_c99_compact/vendor/hiredis/ffc.h#L277) | `int32_t ffc_parse_i32_simple ( size_t len , const char * input , int base , ffc_outcome * outcome )` |
| [`db\redis\ffc_parse_i64`](../../third_party/lmx_c99_compact/vendor/hiredis/ffc.h#L266) | `ffc_result ffc_parse_i64 ( size_t len , const char * input , int base , int64_t * out )` |
| [`db\redis\ffc_parse_i64_simple`](../../third_party/lmx_c99_compact/vendor/hiredis/ffc.h#L275) | `int64_t ffc_parse_i64_simple ( size_t len , const char * input , int base , ffc_outcome * outcome )` |
| [`db\redis\ffc_parse_json_number`](../../third_party/lmx_c99_compact/vendor/hiredis/ffc.h#L304) | `ffc_result ffc_parse_json_number ( const char * start , const char * end , ffc_json_number * out )` |
| [`db\redis\ffc_parse_options_default`](../../third_party/lmx_c99_compact/vendor/hiredis/ffc.h#L185) | `ffc_parse_options ffc_parse_options_default ( void )` |
| [`db\redis\ffc_parse_u32`](../../third_party/lmx_c99_compact/vendor/hiredis/ffc.h#L269) | `ffc_result ffc_parse_u32 ( size_t len , const char * input , int base , uint32_t * out )` |
| [`db\redis\ffc_parse_u32_simple`](../../third_party/lmx_c99_compact/vendor/hiredis/ffc.h#L278) | `uint32_t ffc_parse_u32_simple ( size_t len , const char * input , int base , ffc_outcome * outcome )` |
| [`db\redis\ffc_parse_u64`](../../third_party/lmx_c99_compact/vendor/hiredis/ffc.h#L267) | `ffc_result ffc_parse_u64 ( size_t len , const char * input , int base , uint64_t * out )` |
| [`db\redis\ffc_parse_u64_simple`](../../third_party/lmx_c99_compact/vendor/hiredis/ffc.h#L276) | `uint64_t ffc_parse_u64_simple ( size_t len , const char * input , int base , ffc_outcome * outcome )` |

#### `hiredis/hiredis.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\redis\freeReplyObject`](../../third_party/lmx_c99_compact/vendor/hiredis/hiredis.h#L137) | `void freeReplyObject ( void * reply )` |
| [`db\redis\redisAppendCommand`](../../third_party/lmx_c99_compact/vendor/hiredis/hiredis.h#L347) | `int redisAppendCommand ( redisContext * c , const char * format , ... )` |
| [`db\redis\redisAppendCommandArgv`](../../third_party/lmx_c99_compact/vendor/hiredis/hiredis.h#L348) | `int redisAppendCommandArgv ( redisContext * c , int argc , const char * * argv , const size_t * argvlen )` |
| [`db\redis\redisAppendFormattedCommand`](../../third_party/lmx_c99_compact/vendor/hiredis/hiredis.h#L342) | `int redisAppendFormattedCommand ( redisContext * c , const char * cmd , size_t len )` |
| [`db\redis\redisBufferRead`](../../third_party/lmx_c99_compact/vendor/hiredis/hiredis.h#L330) | `int redisBufferRead ( redisContext * c )` |
| [`db\redis\redisBufferWrite`](../../third_party/lmx_c99_compact/vendor/hiredis/hiredis.h#L331) | `int redisBufferWrite ( redisContext * c , int * done )` |
| [`db\redis\redisCommand`](../../third_party/lmx_c99_compact/vendor/hiredis/hiredis.h#L356) | `void * redisCommand ( redisContext * c , const char * format , ... )` |
| [`db\redis\redisCommandArgv`](../../third_party/lmx_c99_compact/vendor/hiredis/hiredis.h#L357) | `void * redisCommandArgv ( redisContext * c , int argc , const char * * argv , const size_t * argvlen )` |
| [`db\redis\redisConnect`](../../third_party/lmx_c99_compact/vendor/hiredis/hiredis.h#L300) | `redisContext * redisConnect ( const char * ip , int port )` |
| [`db\redis\redisConnectBindNonBlock`](../../third_party/lmx_c99_compact/vendor/hiredis/hiredis.h#L303) | `redisContext * redisConnectBindNonBlock ( const char * ip , int port , const char * source_addr )` |
| [`db\redis\redisConnectBindNonBlockWithReuse`](../../third_party/lmx_c99_compact/vendor/hiredis/hiredis.h#L305) | `redisContext * redisConnectBindNonBlockWithReuse ( const char * ip , int port , const char * source_addr )` |
| [`db\redis\redisConnectFd`](../../third_party/lmx_c99_compact/vendor/hiredis/hiredis.h#L310) | `redisContext * redisConnectFd ( redisFD fd )` |
| [`db\redis\redisConnectNonBlock`](../../third_party/lmx_c99_compact/vendor/hiredis/hiredis.h#L302) | `redisContext * redisConnectNonBlock ( const char * ip , int port )` |
| [`db\redis\redisConnectUnix`](../../third_party/lmx_c99_compact/vendor/hiredis/hiredis.h#L307) | `redisContext * redisConnectUnix ( const char * path )` |
| [`db\redis\redisConnectUnixNonBlock`](../../third_party/lmx_c99_compact/vendor/hiredis/hiredis.h#L309) | `redisContext * redisConnectUnixNonBlock ( const char * path )` |
| [`db\redis\redisConnectUnixWithTimeout`](../../third_party/lmx_c99_compact/vendor/hiredis/hiredis.h#L308) | `redisContext * redisConnectUnixWithTimeout ( const char * path , const struct timeval tv )` |
| [`db\redis\redisConnectWithOptions`](../../third_party/lmx_c99_compact/vendor/hiredis/hiredis.h#L299) | `redisContext * redisConnectWithOptions ( const redisOptions * options )` |
| [`db\redis\redisConnectWithTimeout`](../../third_party/lmx_c99_compact/vendor/hiredis/hiredis.h#L301) | `redisContext * redisConnectWithTimeout ( const char * ip , int port , const struct timeval tv )` |
| [`db\redis\redisEnableKeepAlive`](../../third_party/lmx_c99_compact/vendor/hiredis/hiredis.h#L325) | `int redisEnableKeepAlive ( redisContext * c )` |
| [`db\redis\redisEnableKeepAliveWithInterval`](../../third_party/lmx_c99_compact/vendor/hiredis/hiredis.h#L326) | `int redisEnableKeepAliveWithInterval ( redisContext * c , int interval )` |
| [`db\redis\redisFormatCommand`](../../third_party/lmx_c99_compact/vendor/hiredis/hiredis.h#L141) | `int redisFormatCommand ( char * * target , const char * format , ... )` |
| [`db\redis\redisFormatCommandArgv`](../../third_party/lmx_c99_compact/vendor/hiredis/hiredis.h#L142) | `long long redisFormatCommandArgv ( char * * target , int argc , const char * * argv , const size_t * argvlen )` |
| [`db\redis\redisFormatSdsCommandArgv`](../../third_party/lmx_c99_compact/vendor/hiredis/hiredis.h#L143) | `long long redisFormatSdsCommandArgv ( sds * target , int argc , const char * * argv , const size_t * argvlen )` |
| [`db\redis\redisFree`](../../third_party/lmx_c99_compact/vendor/hiredis/hiredis.h#L328) | `void redisFree ( redisContext * c )` |
| [`db\redis\redisFreeCommand`](../../third_party/lmx_c99_compact/vendor/hiredis/hiredis.h#L144) | `void redisFreeCommand ( char * cmd )` |
| [`db\redis\redisFreeKeepFd`](../../third_party/lmx_c99_compact/vendor/hiredis/hiredis.h#L329) | `redisFD redisFreeKeepFd ( redisContext * c )` |
| [`db\redis\redisFreeSdsCommand`](../../third_party/lmx_c99_compact/vendor/hiredis/hiredis.h#L145) | `void redisFreeSdsCommand ( sds cmd )` |
| [`db\redis\redisGetReply`](../../third_party/lmx_c99_compact/vendor/hiredis/hiredis.h#L337) | `int redisGetReply ( redisContext * c , void * * reply )` |
| [`db\redis\redisGetReplyFromReader`](../../third_party/lmx_c99_compact/vendor/hiredis/hiredis.h#L338) | `int redisGetReplyFromReader ( redisContext * c , void * * reply )` |
| [`db\redis\redisReaderCreate`](../../third_party/lmx_c99_compact/vendor/hiredis/hiredis.h#L134) | `redisReader * redisReaderCreate ( void )` |
| [`db\redis\redisReconnect`](../../third_party/lmx_c99_compact/vendor/hiredis/hiredis.h#L321) | Reconnect the given context using the saved information. `int redisReconnect ( redisContext * c )` |
| [`db\redis\redisSetPushCallback`](../../third_party/lmx_c99_compact/vendor/hiredis/hiredis.h#L323) | `redisPushFn * redisSetPushCallback ( redisContext * c , redisPushFn * fn )` |
| [`db\redis\redisSetTcpUserTimeout`](../../third_party/lmx_c99_compact/vendor/hiredis/hiredis.h#L327) | `int redisSetTcpUserTimeout ( redisContext * c , unsigned int timeout )` |
| [`db\redis\redisSetTimeout`](../../third_party/lmx_c99_compact/vendor/hiredis/hiredis.h#L324) | `int redisSetTimeout ( redisContext * c , const struct timeval tv )` |
| [`db\redis\redisvAppendCommand`](../../third_party/lmx_c99_compact/vendor/hiredis/hiredis.h#L346) | `int redisvAppendCommand ( redisContext * c , const char * format , va_list ap )` |
| [`db\redis\redisvCommand`](../../third_party/lmx_c99_compact/vendor/hiredis/hiredis.h#L355) | `void * redisvCommand ( redisContext * c , const char * format , va_list ap )` |
| [`db\redis\redisvFormatCommand`](../../third_party/lmx_c99_compact/vendor/hiredis/hiredis.h#L140) | `int redisvFormatCommand ( char * * target , const char * format , va_list ap )` |

#### `hiredis/hiredis_ssl.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\redis\redisCreateSSLContext`](../../third_party/lmx_c99_compact/vendor/hiredis/hiredis_ssl.h#L140) | `redisSSLContext * redisCreateSSLContext ( const char * cacert_filename , const char * capath , const char * cert_filename , const char * private_key_filename , const char * server_name , redisSSLContextError * error )` |
| [`db\redis\redisCreateSSLContextWithOptions`](../../third_party/lmx_c99_compact/vendor/hiredis/hiredis_ssl.h#L153) | Helper function to initialize an OpenSSL context that can be used to initiate SSL connections. `redisSSLContext * redisCreateSSLContextWithOptions ( redisSSLOptions * options , redisSSLContextError * error )` |
| [`db\redis\redisFreeSSLContext`](../../third_party/lmx_c99_compact/vendor/hiredis/hiredis_ssl.h#L159) | Free a previously created OpenSSL context. `void redisFreeSSLContext ( redisSSLContext * redis_ssl_ctx )` |
| [`db\redis\redisInitOpenSSL`](../../third_party/lmx_c99_compact/vendor/hiredis/hiredis_ssl.h#L115) | Helper function to initialize the OpenSSL library. `int redisInitOpenSSL ( void )` |
| [`db\redis\redisInitiateSSL`](../../third_party/lmx_c99_compact/vendor/hiredis/hiredis_ssl.h#L175) | Initiate SSL/TLS negotiation on a provided OpenSSL SSL object. `int redisInitiateSSL ( redisContext * c , struct ssl_st * ssl )` |
| [`db\redis\redisInitiateSSLWithContext`](../../third_party/lmx_c99_compact/vendor/hiredis/hiredis_ssl.h#L169) | Initiate SSL on an existing redisContext. `int redisInitiateSSLWithContext ( redisContext * c , redisSSLContext * redis_ssl_ctx )` |
| [`db\redis\redisSSLContextGetError`](../../third_party/lmx_c99_compact/vendor/hiredis/hiredis_ssl.h#L106) | `const char * redisSSLContextGetError ( redisSSLContextError error )` |

#### `hiredis/net.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\redis\redisCheckConnectDone`](../../third_party/lmx_c99_compact/vendor/hiredis/net.h#L52) | `int redisCheckConnectDone ( redisContext * c , int * completed )` |
| [`db\redis\redisCheckSocketError`](../../third_party/lmx_c99_compact/vendor/hiredis/net.h#L44) | `int redisCheckSocketError ( redisContext * c )` |
| [`db\redis\redisContextConnectBindTcp`](../../third_party/lmx_c99_compact/vendor/hiredis/net.h#L47) | `int redisContextConnectBindTcp ( redisContext * c , const char * addr , int port , const struct timeval * timeout , const char * source_addr )` |
| [`db\redis\redisContextConnectTcp`](../../third_party/lmx_c99_compact/vendor/hiredis/net.h#L46) | `int redisContextConnectTcp ( redisContext * c , const char * addr , int port , const struct timeval * timeout )` |
| [`db\redis\redisContextConnectUnix`](../../third_party/lmx_c99_compact/vendor/hiredis/net.h#L50) | `int redisContextConnectUnix ( redisContext * c , const char * path , const struct timeval * timeout )` |
| [`db\redis\redisContextSetTcpUserTimeout`](../../third_party/lmx_c99_compact/vendor/hiredis/net.h#L55) | `int redisContextSetTcpUserTimeout ( redisContext * c , unsigned int timeout )` |
| [`db\redis\redisContextSetTimeout`](../../third_party/lmx_c99_compact/vendor/hiredis/net.h#L45) | `int redisContextSetTimeout ( redisContext * c , const struct timeval tv )` |
| [`db\redis\redisKeepAlive`](../../third_party/lmx_c99_compact/vendor/hiredis/net.h#L51) | `int redisKeepAlive ( redisContext * c , int interval )` |
| [`db\redis\redisNetClose`](../../third_party/lmx_c99_compact/vendor/hiredis/net.h#L40) | `void redisNetClose ( redisContext * c )` |
| [`db\redis\redisNetRead`](../../third_party/lmx_c99_compact/vendor/hiredis/net.h#L41) | `ssize_t redisNetRead ( redisContext * c , char * buf , size_t bufcap )` |
| [`db\redis\redisNetWrite`](../../third_party/lmx_c99_compact/vendor/hiredis/net.h#L42) | `ssize_t redisNetWrite ( redisContext * c )` |
| [`db\redis\redisSetTcpNoDelay`](../../third_party/lmx_c99_compact/vendor/hiredis/net.h#L54) | `int redisSetTcpNoDelay ( redisContext * c )` |

#### `hiredis/read.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\redis\redisReaderCreateWithFunctions`](../../third_party/lmx_c99_compact/vendor/hiredis/read.h#L121) | `redisReader * redisReaderCreateWithFunctions ( redisReplyObjectFunctions * fn )` |
| [`db\redis\redisReaderFeed`](../../third_party/lmx_c99_compact/vendor/hiredis/read.h#L123) | `int redisReaderFeed ( redisReader * r , const char * buf , size_t len )` |
| [`db\redis\redisReaderFree`](../../third_party/lmx_c99_compact/vendor/hiredis/read.h#L122) | `void redisReaderFree ( redisReader * r )` |
| [`db\redis\redisReaderGetReply`](../../third_party/lmx_c99_compact/vendor/hiredis/read.h#L124) | `int redisReaderGetReply ( redisReader * r , void * * reply )` |

#### `hiredis/sds.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\redis\sdsAllocPtr`](../../third_party/lmx_c99_compact/vendor/hiredis/sds.h#L270) | `void * sdsAllocPtr ( sds s )` |
| [`db\redis\sdsAllocSize`](../../third_party/lmx_c99_compact/vendor/hiredis/sds.h#L269) | `size_t sdsAllocSize ( sds s )` |
| [`db\redis\sdsIncrLen`](../../third_party/lmx_c99_compact/vendor/hiredis/sds.h#L267) | `void sdsIncrLen ( sds s , int incr )` |
| [`db\redis\sdsMakeRoomFor`](../../third_party/lmx_c99_compact/vendor/hiredis/sds.h#L266) | `sds sdsMakeRoomFor ( sds s , size_t addlen )` |
| [`db\redis\sdsRemoveFreeSpace`](../../third_party/lmx_c99_compact/vendor/hiredis/sds.h#L268) | `sds sdsRemoveFreeSpace ( sds s )` |
| [`db\redis\sdsTest`](../../third_party/lmx_c99_compact/vendor/hiredis/sds.h#L281) | `int sdsTest ( int argc , char * argv [ ] )` |
| [`db\redis\sds_free`](../../third_party/lmx_c99_compact/vendor/hiredis/sds.h#L278) | `void sds_free ( void * ptr )` |
| [`db\redis\sds_malloc`](../../third_party/lmx_c99_compact/vendor/hiredis/sds.h#L276) | `void * sds_malloc ( size_t size )` |
| [`db\redis\sds_realloc`](../../third_party/lmx_c99_compact/vendor/hiredis/sds.h#L277) | `void * sds_realloc ( void * ptr , size_t size )` |
| [`db\redis\sdsalloc`](../../third_party/lmx_c99_compact/vendor/hiredis/sds.h#L190) | sdsalloc() = sdsavail() + sdslen() `static inline size_t sdsalloc ( const sds s )` |
| [`db\redis\sdsavail`](../../third_party/lmx_c99_compact/vendor/hiredis/sds.h#L114) | `static inline size_t sdsavail ( const sds s )` |
| [`db\redis\sdscat`](../../third_party/lmx_c99_compact/vendor/hiredis/sds.h#L235) | `sds sdscat ( sds s , const char * t )` |
| [`db\redis\sdscatfmt`](../../third_party/lmx_c99_compact/vendor/hiredis/sds.h#L248) | `sds sdscatfmt ( sds s , char const * fmt , ... )` |
| [`db\redis\sdscatlen`](../../third_party/lmx_c99_compact/vendor/hiredis/sds.h#L234) | `sds sdscatlen ( sds s , const void * t , size_t len )` |
| [`db\redis\sdscatprintf`](../../third_party/lmx_c99_compact/vendor/hiredis/sds.h#L242) | `sds sdscatprintf ( sds s , const char * fmt , ... ) __attribute__ ( ( format ( printf , 2 , 3 ) ) )` |
| [`db\redis\sdscatrepr`](../../third_party/lmx_c99_compact/vendor/hiredis/sds.h#L259) | `sds sdscatrepr ( sds s , const char * p , size_t len )` |
| [`db\redis\sdscatsds`](../../third_party/lmx_c99_compact/vendor/hiredis/sds.h#L236) | `sds sdscatsds ( sds s , const sds t )` |
| [`db\redis\sdscatvprintf`](../../third_party/lmx_c99_compact/vendor/hiredis/sds.h#L240) | `sds sdscatvprintf ( sds s , const char * fmt , va_list ap )` |
| [`db\redis\sdsclear`](../../third_party/lmx_c99_compact/vendor/hiredis/sds.h#L252) | `void sdsclear ( sds s )` |
| [`db\redis\sdscmp`](../../third_party/lmx_c99_compact/vendor/hiredis/sds.h#L253) | `int sdscmp ( const sds s1 , const sds s2 )` |
| [`db\redis\sdscpy`](../../third_party/lmx_c99_compact/vendor/hiredis/sds.h#L238) | `sds sdscpy ( sds s , const char * t )` |
| [`db\redis\sdscpylen`](../../third_party/lmx_c99_compact/vendor/hiredis/sds.h#L237) | `sds sdscpylen ( sds s , const char * t , size_t len )` |
| [`db\redis\sdsdup`](../../third_party/lmx_c99_compact/vendor/hiredis/sds.h#L231) | `sds sdsdup ( const sds s )` |
| [`db\redis\sdsempty`](../../third_party/lmx_c99_compact/vendor/hiredis/sds.h#L230) | `sds sdsempty ( void )` |
| [`db\redis\sdsfree`](../../third_party/lmx_c99_compact/vendor/hiredis/sds.h#L232) | `void sdsfree ( sds s )` |
| [`db\redis\sdsfreesplitres`](../../third_party/lmx_c99_compact/vendor/hiredis/sds.h#L255) | `void sdsfreesplitres ( sds * tokens , int count )` |
| [`db\redis\sdsfromlonglong`](../../third_party/lmx_c99_compact/vendor/hiredis/sds.h#L258) | `sds sdsfromlonglong ( long long value )` |
| [`db\redis\sdsgrowzero`](../../third_party/lmx_c99_compact/vendor/hiredis/sds.h#L233) | `sds sdsgrowzero ( sds s , size_t len )` |
| [`db\redis\sdsinclen`](../../third_party/lmx_c99_compact/vendor/hiredis/sds.h#L164) | `static inline void sdsinclen ( sds s , size_t inc )` |
| [`db\redis\sdsjoin`](../../third_party/lmx_c99_compact/vendor/hiredis/sds.h#L262) | `sds sdsjoin ( char * * argv , int argc , char * sep )` |
| [`db\redis\sdsjoinsds`](../../third_party/lmx_c99_compact/vendor/hiredis/sds.h#L263) | `sds sdsjoinsds ( sds * argv , int argc , const char * sep , size_t seplen )` |
| [`db\redis\sdslen`](../../third_party/lmx_c99_compact/vendor/hiredis/sds.h#L97) | `static inline size_t sdslen ( const sds s )` |
| [`db\redis\sdsmapchars`](../../third_party/lmx_c99_compact/vendor/hiredis/sds.h#L261) | `sds sdsmapchars ( sds s , const char * from , const char * to , size_t setlen )` |
| [`db\redis\sdsnew`](../../third_party/lmx_c99_compact/vendor/hiredis/sds.h#L229) | `sds sdsnew ( const char * init )` |
| [`db\redis\sdsnewlen`](../../third_party/lmx_c99_compact/vendor/hiredis/sds.h#L228) | `sds sdsnewlen ( const void * init , size_t initlen )` |
| [`db\redis\sdsrange`](../../third_party/lmx_c99_compact/vendor/hiredis/sds.h#L250) | `int sdsrange ( sds s , ssize_t start , ssize_t end )` |
| [`db\redis\sdssetalloc`](../../third_party/lmx_c99_compact/vendor/hiredis/sds.h#L207) | `static inline void sdssetalloc ( sds s , size_t newlen )` |
| [`db\redis\sdssetlen`](../../third_party/lmx_c99_compact/vendor/hiredis/sds.h#L140) | `static inline void sdssetlen ( sds s , size_t newlen )` |
| [`db\redis\sdssplitargs`](../../third_party/lmx_c99_compact/vendor/hiredis/sds.h#L260) | `sds * sdssplitargs ( const char * line , int * argc )` |
| [`db\redis\sdssplitlen`](../../third_party/lmx_c99_compact/vendor/hiredis/sds.h#L254) | `sds * sdssplitlen ( const char * s , int len , const char * sep , int seplen , int * count )` |
| [`db\redis\sdstolower`](../../third_party/lmx_c99_compact/vendor/hiredis/sds.h#L256) | `void sdstolower ( sds s )` |
| [`db\redis\sdstoupper`](../../third_party/lmx_c99_compact/vendor/hiredis/sds.h#L257) | `void sdstoupper ( sds s )` |
| [`db\redis\sdstrim`](../../third_party/lmx_c99_compact/vendor/hiredis/sds.h#L249) | `sds sdstrim ( sds s , const char * cset )` |
| [`db\redis\sdsupdatelen`](../../third_party/lmx_c99_compact/vendor/hiredis/sds.h#L251) | `void sdsupdatelen ( sds s )` |

#### `hiredis/sockcompat.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\redis\win32_bind`](../../third_party/lmx_c99_compact/vendor/hiredis/sockcompat.h#L65) | `int win32_bind ( SOCKET sockfd , const struct sockaddr * addr , socklen_t addrlen )` |
| [`db\redis\win32_close`](../../third_party/lmx_c99_compact/vendor/hiredis/sockcompat.h#L69) | `int win32_close ( SOCKET fd )` |
| [`db\redis\win32_connect`](../../third_party/lmx_c99_compact/vendor/hiredis/sockcompat.h#L66) | `int win32_connect ( SOCKET sockfd , const struct sockaddr * addr , socklen_t addrlen )` |
| [`db\redis\win32_freeaddrinfo`](../../third_party/lmx_c99_compact/vendor/hiredis/sockcompat.h#L62) | `void win32_freeaddrinfo ( struct addrinfo * res )` |
| [`db\redis\win32_gai_strerror`](../../third_party/lmx_c99_compact/vendor/hiredis/sockcompat.h#L61) | `const char * win32_gai_strerror ( int errcode )` |
| [`db\redis\win32_getaddrinfo`](../../third_party/lmx_c99_compact/vendor/hiredis/sockcompat.h#L60) | `int win32_getaddrinfo ( const char * node , const char * service , const struct addrinfo * hints , struct addrinfo * * res )` |
| [`db\redis\win32_getsockopt`](../../third_party/lmx_c99_compact/vendor/hiredis/sockcompat.h#L67) | `int win32_getsockopt ( SOCKET sockfd , int level , int optname , void * optval , socklen_t * optlen )` |
| [`db\redis\win32_ioctl`](../../third_party/lmx_c99_compact/vendor/hiredis/sockcompat.h#L64) | `int win32_ioctl ( SOCKET fd , unsigned long request , unsigned long * argp )` |
| [`db\redis\win32_poll`](../../third_party/lmx_c99_compact/vendor/hiredis/sockcompat.h#L73) | `int win32_poll ( struct pollfd * fds , nfds_t nfds , int timeout )` |
| [`db\redis\win32_recv`](../../third_party/lmx_c99_compact/vendor/hiredis/sockcompat.h#L70) | `ssize_t win32_recv ( SOCKET sockfd , void * buf , size_t len , int flags )` |
| [`db\redis\win32_redisKeepAlive`](../../third_party/lmx_c99_compact/vendor/hiredis/sockcompat.h#L75) | `int win32_redisKeepAlive ( SOCKET sockfd , int interval_ms )` |
| [`db\redis\win32_send`](../../third_party/lmx_c99_compact/vendor/hiredis/sockcompat.h#L71) | `ssize_t win32_send ( SOCKET sockfd , const void * buf , size_t len , int flags )` |
| [`db\redis\win32_setsockopt`](../../third_party/lmx_c99_compact/vendor/hiredis/sockcompat.h#L68) | `int win32_setsockopt ( SOCKET sockfd , int level , int optname , const void * optval , socklen_t optlen )` |
| [`db\redis\win32_socket`](../../third_party/lmx_c99_compact/vendor/hiredis/sockcompat.h#L63) | `SOCKET win32_socket ( int domain , int type , int protocol )` |

#### `hiredis/win32.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\redis\c99_snprintf`](../../third_party/lmx_c99_compact/vendor/hiredis/win32.h#L38) | `__inline int c99_snprintf ( char * str , size_t size , const char * format , ... )` |
| [`db\redis\c99_vsnprintf`](../../third_party/lmx_c99_compact/vendor/hiredis/win32.h#L26) | `__inline int c99_vsnprintf ( char * str , size_t size , const char * format , va_list ap )` |

<a id="library-platform-extra-apr-util"></a>
## APR-util

Дополнительные утилиты APR, включая Base64 с явным расчётом выходного буфера.

[Справка библиотеки](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) · [Каталог операций](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\redis\apr_redis_add_server`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L184) | Adds a server to a client object `APU_DECLARE ( apr_status_t ) apr_redis_add_server ( apr_redis_t * rc , apr_redis_server_t * server )` |
| [`db\redis\apr_redis_create`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L246) | Creates a new redisd client object `APU_DECLARE ( apr_status_t ) apr_redis_create ( apr_pool_t * p , apr_uint16_t max_servers , apr_uint32_t flags , apr_redis_t * * rc )` |
| [`db\redis\apr_redis_decr`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L346) | `APU_DECLARE ( apr_status_t ) apr_redis_decr ( apr_redis_t * rc , const char * key , apr_int32_t inc , apr_uint32_t * new_value )` |
| [`db\redis\apr_redis_delete`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L304) | Deletes a key from a server `APU_DECLARE ( apr_status_t ) apr_redis_delete ( apr_redis_t * rc , const char * key , apr_uint32_t timeout )` |
| [`db\redis\apr_redis_disable_server`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L213) | `APU_DECLARE ( apr_status_t ) apr_redis_disable_server ( apr_redis_t * rc , apr_redis_server_t * rs )` |
| [`db\redis\apr_redis_enable_server`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L204) | Enables a Server for use again `APU_DECLARE ( apr_status_t ) apr_redis_enable_server ( apr_redis_t * rc , apr_redis_server_t * rs )` |
| [`db\redis\apr_redis_find_server`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L195) | Finds a Server object based on a hostname/port pair `APU_DECLARE ( apr_redis_server_t * ) apr_redis_find_server ( apr_redis_t * rc , const char * host , apr_port_t port )` |
| [`db\redis\apr_redis_find_server_hash`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L166) | Picks a server based on a hash `APU_DECLARE ( apr_redis_server_t * ) apr_redis_find_server_hash ( apr_redis_t * rc , const apr_uint32_t hash )` |
| [`db\redis\apr_redis_find_server_hash_default`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L172) | server selection compatible with the standard Perl Client. `APU_DECLARE ( apr_redis_server_t * ) apr_redis_find_server_hash_default ( void * baton , apr_redis_t * rc , const apr_uint32_t hash )` |
| [`db\redis\apr_redis_getp`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L261) | Gets a value from the server, allocating the value out of p `APU_DECLARE ( apr_status_t ) apr_redis_getp ( apr_redis_t * rc , apr_pool_t * p , const char * key , char * * baton , apr_size_t * len , apr_uint16_t * flags )` |
| [`db\redis\apr_redis_hash`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L141) | Creates a crc32 hash used to split keys between servers `APU_DECLARE ( apr_uint32_t ) apr_redis_hash ( apr_redis_t * rc , const char * data , const apr_size_t data_len )` |
| [`db\redis\apr_redis_hash_crc32`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L148) | `APU_DECLARE ( apr_uint32_t ) apr_redis_hash_crc32 ( void * baton , const char * data , const apr_size_t data_len )` |
| [`db\redis\apr_redis_hash_default`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L155) | hash compatible with the standard Perl Client. `APU_DECLARE ( apr_uint32_t ) apr_redis_hash_default ( void * baton , const char * data , const apr_size_t data_len )` |
| [`db\redis\apr_redis_incr`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L335) | `APU_DECLARE ( apr_status_t ) apr_redis_incr ( apr_redis_t * rc , const char * key , apr_int32_t inc , apr_uint32_t * new_value )` |
| [`db\redis\apr_redis_info`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L324) | Query a server's INFO `APU_DECLARE ( apr_status_t ) apr_redis_info ( apr_redis_server_t * rs , apr_pool_t * p , char * * baton )` |
| [`db\redis\apr_redis_multgetp`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L368) | Gets multiple values from the server, allocating the values out of p `APU_DECLARE ( apr_status_t ) apr_redis_multgetp ( apr_redis_t * rc , apr_pool_t * temp_pool , apr_pool_t * data_pool , apr_hash_t * values )` |
| [`db\redis\apr_redis_ping`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L356) | `APU_DECLARE ( apr_status_t ) apr_redis_ping ( apr_redis_server_t * rs )` |
| [`db\redis\apr_redis_server_create`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L230) | Creates a new Server Object `APU_DECLARE ( apr_status_t ) apr_redis_server_create ( apr_pool_t * p , const char * host , apr_port_t port , apr_uint32_t min , apr_uint32_t smax , apr_uint32_t max , apr_uint32_t ttl , apr_uint32_t rwto , apr_redis_server_t * * ns )` |
| [`db\redis\apr_redis_set`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L276) | Sets a value by key on the server `APU_DECLARE ( apr_status_t ) apr_redis_set ( apr_redis_t * rc , const char * key , char * baton , const apr_size_t data_size , apr_uint16_t flags )` |
| [`db\redis\apr_redis_setex`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L291) | Sets a value by key on the server `APU_DECLARE ( apr_status_t ) apr_redis_setex ( apr_redis_t * rc , const char * key , char * baton , const apr_size_t data_size , apr_uint32_t timeout , apr_uint16_t flags )` |
| [`db\redis\apr_redis_stats`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L449) | Query a server for statistics `APU_DECLARE ( apr_status_t ) apr_redis_stats ( apr_redis_server_t * rs , apr_pool_t * p , apr_redis_stats_t * * stats )` |
| [`db\redis\apr_redis_version`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L314) | Query a server's version `APU_DECLARE ( apr_status_t ) apr_redis_version ( apr_redis_server_t * rs , apr_pool_t * p , char * * baton )` |

[Все группы операторов](../operators.ru.md)
