# Обнаружение сетевых служб

[Все группы операторов](../operators.ru.md)

Группа: `net\discovery`.

<a id="library-network-extra-mdns"></a>
## mdns

Операции пакетов Multicast DNS используют сетевой порядок байтов и безопасно читают значения фиксированной ширины без требования выравнивания.

[Справка библиотеки](../../docs/core_catalog/bindings/network_extra_mdns.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/network_extra_mdns.lm3) · [Каталог операций](../../docs/core_catalog/catalog/network_extra_mdns.lmx)

### Пример

Чтение DNS-байтов 0x12, 0x34 как целого 4660.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_network_extra_mdns\capi_37a84d2fbf02d1ca(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_data` | An admitted readable two-byte region containing 18 then 52; this pointer need not be aligned to uint16\_t. |

Условия примера:

- The input region remains readable for the call and is not retained or modified.

В проверке примера ожидается: `4660`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/network_extra_mdns.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\discovery\mdns_announce_multicast`](../../third_party/lmx_c99_compact/vendor/mdns/mdns.h#L291) | `static inline int mdns_announce_multicast ( int sock , void * buffer , size_t capacity , mdns_record_t answer , const mdns_record_t * authority , size_t authority_count , const mdns_record_t * additional , size_t additional_count )` |
| [`net\discovery\mdns_answer_add_question_unicast`](../../third_party/lmx_c99_compact/vendor/mdns/mdns.h#L1195) | `static inline void * mdns_answer_add_question_unicast ( void * buffer , size_t capacity , void * data , mdns_record_type_t record_type , const char * name , size_t name_length , mdns_string_table_t * string_table )` |
| [`net\discovery\mdns_answer_add_record`](../../third_party/lmx_c99_compact/vendor/mdns/mdns.h#L1229) | `static inline void * mdns_answer_add_record ( void * buffer , size_t capacity , void * data , mdns_record_t record , mdns_string_table_t * string_table )` |
| [`net\discovery\mdns_answer_add_record_header`](../../third_party/lmx_c99_compact/vendor/mdns/mdns.h#L1212) | `static inline void * mdns_answer_add_record_header ( void * buffer , size_t capacity , void * data , mdns_record_t record , mdns_string_table_t * string_table )` |
| [`net\discovery\mdns_answer_add_txt_record`](../../third_party/lmx_c99_compact/vendor/mdns/mdns.h#L1299) | `static inline void * mdns_answer_add_txt_record ( void * buffer , size_t capacity , void * data , const mdns_record_t * records , size_t record_count , uint16_t rclass , uint32_t ttl , mdns_string_table_t * string_table )` |
| [`net\discovery\mdns_answer_get_record_count`](../../third_party/lmx_c99_compact/vendor/mdns/mdns.h#L1349) | `static inline uint16_t mdns_answer_get_record_count ( const mdns_record_t * records , size_t record_count )` |
| [`net\discovery\mdns_answer_multicast_rclass_ttl`](../../third_party/lmx_c99_compact/vendor/mdns/mdns.h#L1427) | `static inline int mdns_answer_multicast_rclass_ttl ( int sock , void * buffer , size_t capacity , mdns_record_t answer , const mdns_record_t * authority , size_t authority_count , const mdns_record_t * additional , size_t additional_count , uint16_t rclass , uint32_t ttl )` |
| [`net\discovery\mdns_discovery_recv`](../../third_party/lmx_c99_compact/vendor/mdns/mdns.h#L232) | `static inline size_t mdns_discovery_recv ( int sock , void * buffer , size_t capacity , mdns_record_callback_fn callback , void * user_data )` |
| [`net\discovery\mdns_discovery_send`](../../third_party/lmx_c99_compact/vendor/mdns/mdns.h#L226) | `static inline int mdns_discovery_send ( int sock )` |
| [`net\discovery\mdns_get_next_substring`](../../third_party/lmx_c99_compact/vendor/mdns/mdns.h#L529) | `static inline mdns_string_pair_t mdns_get_next_substring ( const void * rawdata , size_t size , size_t offset )` |
| [`net\discovery\mdns_goodbye_multicast`](../../third_party/lmx_c99_compact/vendor/mdns/mdns.h#L298) | `static inline int mdns_goodbye_multicast ( int sock , void * buffer , size_t capacity , mdns_record_t answer , const mdns_record_t * authority , size_t authority_count , const mdns_record_t * additional , size_t additional_count )` |
| [`net\discovery\mdns_htonl`](../../third_party/lmx_c99_compact/vendor/mdns/mdns.h#L380) | `static inline void * mdns_htonl ( void * data , uint32_t val )` |
| [`net\discovery\mdns_htons`](../../third_party/lmx_c99_compact/vendor/mdns/mdns.h#L373) | `static inline void * mdns_htons ( void * data , uint16_t val )` |
| [`net\discovery\mdns_is_string_ref`](../../third_party/lmx_c99_compact/vendor/mdns/mdns.h#L524) | `static inline int mdns_is_string_ref ( uint8_t val )` |
| [`net\discovery\mdns_multicast_send`](../../third_party/lmx_c99_compact/vendor/mdns/mdns.h#L819) | `static inline int mdns_multicast_send ( int sock , const void * buffer , size_t size )` |
| [`net\discovery\mdns_multiquery_send`](../../third_party/lmx_c99_compact/vendor/mdns/mdns.h#L254) | `static inline int mdns_multiquery_send ( int sock , const mdns_query_t * query , size_t count , void * buffer , size_t capacity , uint16_t query_id )` |
| [`net\discovery\mdns_ntohl`](../../third_party/lmx_c99_compact/vendor/mdns/mdns.h#L366) | `static inline uint32_t mdns_ntohl ( const void * data )` |
| [`net\discovery\mdns_ntohs`](../../third_party/lmx_c99_compact/vendor/mdns/mdns.h#L359) | `static inline uint16_t mdns_ntohs ( const void * data )` |
| [`net\discovery\mdns_query_answer_multicast`](../../third_party/lmx_c99_compact/vendor/mdns/mdns.h#L283) | `static inline int mdns_query_answer_multicast ( int sock , void * buffer , size_t capacity , mdns_record_t answer , const mdns_record_t * authority , size_t authority_count , const mdns_record_t * additional , size_t additional_count )` |
| [`net\discovery\mdns_query_answer_unicast`](../../third_party/lmx_c99_compact/vendor/mdns/mdns.h#L272) | `static inline int mdns_query_answer_unicast ( int sock , const void * address , size_t address_size , void * buffer , size_t capacity , uint16_t query_id , mdns_record_type_t record_type , const char * name , size_t name_length , mdns_record_t answer , const mdns_record_t * authority , size_t authority_count , const mdns_record_t * additional , size_t additional_count )` |
| [`net\discovery\mdns_query_recv`](../../third_party/lmx_c99_compact/vendor/mdns/mdns.h#L263) | `static inline size_t mdns_query_recv ( int sock , void * buffer , size_t capacity , mdns_record_callback_fn callback , void * user_data , int query_id )` |
| [`net\discovery\mdns_query_send`](../../third_party/lmx_c99_compact/vendor/mdns/mdns.h#L242) | `static inline int mdns_query_send ( int sock , mdns_record_type_t type , const char * name , size_t length , void * buffer , size_t capacity , uint16_t query_id )` |
| [`net\discovery\mdns_record_parse_a`](../../third_party/lmx_c99_compact/vendor/mdns/mdns.h#L316) | `static inline struct sockaddr_in * mdns_record_parse_a ( const void * buffer , size_t size , size_t offset , size_t length , struct sockaddr_in * addr )` |
| [`net\discovery\mdns_record_parse_aaaa`](../../third_party/lmx_c99_compact/vendor/mdns/mdns.h#L321) | `static inline struct sockaddr_in6 * mdns_record_parse_aaaa ( const void * buffer , size_t size , size_t offset , size_t length , struct sockaddr_in6 * addr )` |
| [`net\discovery\mdns_record_parse_ptr`](../../third_party/lmx_c99_compact/vendor/mdns/mdns.h#L306) | `static inline mdns_string_t mdns_record_parse_ptr ( const void * buffer , size_t size , size_t offset , size_t length , char * strbuffer , size_t capacity )` |
| [`net\discovery\mdns_record_parse_srv`](../../third_party/lmx_c99_compact/vendor/mdns/mdns.h#L311) | `static inline mdns_record_srv_t mdns_record_parse_srv ( const void * buffer , size_t size , size_t offset , size_t length , char * strbuffer , size_t capacity )` |
| [`net\discovery\mdns_record_parse_txt`](../../third_party/lmx_c99_compact/vendor/mdns/mdns.h#L327) | `static inline size_t mdns_record_parse_txt ( const void * buffer , size_t size , size_t offset , size_t length , mdns_record_txt_t * records , size_t capacity )` |
| [`net\discovery\mdns_record_update_rclass_ttl`](../../third_party/lmx_c99_compact/vendor/mdns/mdns.h#L1287) | `static inline void mdns_record_update_rclass_ttl ( mdns_record_t * record , uint16_t rclass , uint32_t ttl )` |
| [`net\discovery\mdns_records_parse`](../../third_party/lmx_c99_compact/vendor/mdns/mdns.h#L776) | `static inline size_t mdns_records_parse ( int sock , const struct sockaddr * from , size_t addrlen , const void * buffer , size_t size , size_t * offset , mdns_entry_type_t type , uint16_t query_id , size_t records , mdns_record_callback_fn callback , void * user_data )` |
| [`net\discovery\mdns_socket_close`](../../third_party/lmx_c99_compact/vendor/mdns/mdns.h#L213) | `static inline void mdns_socket_close ( int sock )` |
| [`net\discovery\mdns_socket_listen`](../../third_party/lmx_c99_compact/vendor/mdns/mdns.h#L220) | `static inline size_t mdns_socket_listen ( int sock , void * buffer , size_t capacity , mdns_record_callback_fn callback , void * user_data )` |
| [`net\discovery\mdns_socket_open_ipv4`](../../third_party/lmx_c99_compact/vendor/mdns/mdns.h#L185) | `static inline int mdns_socket_open_ipv4 ( const struct sockaddr_in * saddr )` |
| [`net\discovery\mdns_socket_open_ipv6`](../../third_party/lmx_c99_compact/vendor/mdns/mdns.h#L201) | `static inline int mdns_socket_open_ipv6 ( const struct sockaddr_in6 * saddr )` |
| [`net\discovery\mdns_socket_setup_ipv4`](../../third_party/lmx_c99_compact/vendor/mdns/mdns.h#L193) | `static inline int mdns_socket_setup_ipv4 ( int sock , const struct sockaddr_in * saddr )` |
| [`net\discovery\mdns_socket_setup_ipv6`](../../third_party/lmx_c99_compact/vendor/mdns/mdns.h#L209) | `static inline int mdns_socket_setup_ipv6 ( int sock , const struct sockaddr_in6 * saddr )` |
| [`net\discovery\mdns_string_equal`](../../third_party/lmx_c99_compact/vendor/mdns/mdns.h#L345) | `static inline int mdns_string_equal ( const void * buffer_lhs , size_t size_lhs , size_t * ofs_lhs , const void * buffer_rhs , size_t size_rhs , size_t * ofs_rhs )` |
| [`net\discovery\mdns_string_extract`](../../third_party/lmx_c99_compact/vendor/mdns/mdns.h#L333) | `static inline mdns_string_t mdns_string_extract ( const void * buffer , size_t size , size_t * offset , char * str , size_t capacity )` |
| [`net\discovery\mdns_string_find`](../../third_party/lmx_c99_compact/vendor/mdns/mdns.h#L339) | `static inline size_t mdns_string_find ( const char * str , size_t length , char c , size_t offset )` |
| [`net\discovery\mdns_string_make`](../../third_party/lmx_c99_compact/vendor/mdns/mdns.h#L349) | `static inline void * mdns_string_make ( void * buffer , size_t capacity , void * data , const char * name , size_t length , mdns_string_table_t * string_table )` |
| [`net\discovery\mdns_string_make_ref`](../../third_party/lmx_c99_compact/vendor/mdns/mdns.h#L731) | `static inline void * mdns_string_make_ref ( void * data , size_t capacity , size_t ref_offset )` |
| [`net\discovery\mdns_string_skip`](../../third_party/lmx_c99_compact/vendor/mdns/mdns.h#L336) | `static inline int mdns_string_skip ( const void * buffer , size_t size , size_t * offset )` |
| [`net\discovery\mdns_string_table_add`](../../third_party/lmx_c99_compact/vendor/mdns/mdns.h#L706) | `static inline void mdns_string_table_add ( mdns_string_table_t * string_table , size_t offset )` |
| [`net\discovery\mdns_string_table_find`](../../third_party/lmx_c99_compact/vendor/mdns/mdns.h#L353) | `static inline size_t mdns_string_table_find ( mdns_string_table_t * string_table , const void * buffer , size_t capacity , const char * str , size_t first_length , size_t total_length )` |
| [`net\discovery\mdns_unicast_send`](../../third_party/lmx_c99_compact/vendor/mdns/mdns.h#L810) | `static inline int mdns_unicast_send ( int sock , const void * address , size_t address_size , const void * buffer , size_t size )` |

[Все группы операторов](../operators.ru.md)
