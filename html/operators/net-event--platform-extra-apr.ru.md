# APR

[Все группы операторов](../operators.ru.md) · [Сетевые события](net-event.ru.md)

Группа: `net\event`.

<a id="library-platform-extra-apr"></a>
## APR

Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. Хеш-таблицы принадлежат пулу.

[Справка библиотеки](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/platform_extra_apr.lm3) · [Каталог операций](../../docs/core_catalog/catalog/platform_extra_apr.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `apr_poll.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\event\apr_poll`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L300) | Poll the descriptors in the poll structure `APR_DECLARE ( apr_status_t ) apr_poll ( apr_pollfd_t * aprset , apr_int32_t numsock , apr_int32_t * nsds , apr_interval_time_t timeout )` |
| [`net\event\apr_poll_method_defname`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L314) | `APR_DECLARE ( const char * ) apr_poll_method_defname ( void )` |
| [`net\event\apr_pollcb_add`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L378) | Add a socket or file descriptor to a pollcb `APR_DECLARE ( apr_status_t ) apr_pollcb_add ( apr_pollcb_t * pollcb , apr_pollfd_t * descriptor )` |
| [`net\event\apr_pollcb_create`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L333) | Set up a pollcb object `APR_DECLARE ( apr_status_t ) apr_pollcb_create ( apr_pollcb_t * * pollcb , apr_uint32_t size , apr_pool_t * p , apr_uint32_t flags )` |
| [`net\event\apr_pollcb_create_ex`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L355) | Set up a pollcb object `APR_DECLARE ( apr_status_t ) apr_pollcb_create_ex ( apr_pollcb_t * * pollcb , apr_uint32_t size , apr_pool_t * p , apr_uint32_t flags , apr_pollset_method_e method )` |
| [`net\event\apr_pollcb_method_name`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L437) | `APR_DECLARE ( const char * ) apr_pollcb_method_name ( apr_pollcb_t * pollcb )` |
| [`net\event\apr_pollcb_poll`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L420) | Block for activity on the descriptor(s) in a pollcb `APR_DECLARE ( apr_status_t ) apr_pollcb_poll ( apr_pollcb_t * pollcb , apr_interval_time_t timeout , apr_pollcb_cb_t func , void * baton )` |
| [`net\event\apr_pollcb_remove`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L389) | Remove a descriptor from a pollcb `APR_DECLARE ( apr_status_t ) apr_pollcb_remove ( apr_pollcb_t * pollcb , apr_pollfd_t * descriptor )` |
| [`net\event\apr_pollcb_wakeup`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L431) | Interrupt the blocked apr\_pollcb\_poll() call. `APR_DECLARE ( apr_status_t ) apr_pollcb_wakeup ( apr_pollcb_t * pollcb )` |
| [`net\event\apr_pollset_add`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L229) | Add a socket or file descriptor to a pollset `APR_DECLARE ( apr_status_t ) apr_pollset_add ( apr_pollset_t * pollset , const apr_pollfd_t * descriptor )` |
| [`net\event\apr_pollset_create`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L154) | Set up a pollset object `APR_DECLARE ( apr_status_t ) apr_pollset_create ( apr_pollset_t * * pollset , apr_uint32_t size , apr_pool_t * p , apr_uint32_t flags )` |
| [`net\event\apr_pollset_create_ex`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L191) | Set up a pollset object `APR_DECLARE ( apr_status_t ) apr_pollset_create_ex ( apr_pollset_t * * pollset , apr_uint32_t size , apr_pool_t * p , apr_uint32_t flags , apr_pollset_method_e method )` |
| [`net\event\apr_pollset_destroy`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L201) | Destroy a pollset object `APR_DECLARE ( apr_status_t ) apr_pollset_destroy ( apr_pollset_t * pollset )` |
| [`net\event\apr_pollset_method_name`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L308) | `APR_DECLARE ( const char * ) apr_pollset_method_name ( apr_pollset_t * pollset )` |
| [`net\event\apr_pollset_poll`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L271) | Block for activity on the descriptor(s) in a pollset `APR_DECLARE ( apr_status_t ) apr_pollset_poll ( apr_pollset_t * pollset , apr_interval_time_t timeout , apr_int32_t * num , const apr_pollfd_t * * descriptors )` |
| [`net\event\apr_pollset_remove`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L250) | Remove a descriptor from a pollset `APR_DECLARE ( apr_status_t ) apr_pollset_remove ( apr_pollset_t * pollset , const apr_pollfd_t * descriptor )` |
| [`net\event\apr_pollset_wakeup`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L282) | Interrupt the blocked apr\_pollset\_poll() call. `APR_DECLARE ( apr_status_t ) apr_pollset_wakeup ( apr_pollset_t * pollset )` |

#### `apr_support.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\event\apr_wait_for_io_or_timeout`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_support.h#L48) | Wait for IO to occur or timeout. `apr_status_t apr_wait_for_io_or_timeout ( apr_file_t * f , apr_socket_t * s , int for_read )` |

[Все группы операторов](../operators.ru.md) · [Сетевые события](net-event.ru.md)
