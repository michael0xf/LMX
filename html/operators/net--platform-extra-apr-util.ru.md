# APR-util

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

Группа: `net`.

<a id="library-platform-extra-apr-util"></a>
## APR-util

Дополнительные утилиты APR, включая Base64 с явным расчётом выходного буфера.

[Справка библиотеки](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) · [Каталог операций](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\apr_uri_parse`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L159) | Parse a given URI, fill in all supplied fields of a apr\_uri\_t structure. `APU_DECLARE ( apr_status_t ) apr_uri_parse ( apr_pool_t * p , const char * uri , apr_uri_t * uptr )` |
| [`net\apr_uri_parse_hostinfo`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L169) | Special case for CONNECT parsing: it comes with the hostinfo part only `APU_DECLARE ( apr_status_t ) apr_uri_parse_hostinfo ( apr_pool_t * p , const char * hostinfo , apr_uri_t * uptr )` |
| [`net\apr_uri_port_of_scheme`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L127) | `APU_DECLARE ( apr_port_t ) apr_uri_port_of_scheme ( const char * scheme_str )` |
| [`net\apr_uri_unparse`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L146) | Unparse a apr\_uri\_t structure to an URI string. `APU_DECLARE ( char * ) apr_uri_unparse ( apr_pool_t * p , const apr_uri_t * uptr , unsigned flags )` |

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
