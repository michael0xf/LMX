# APR

[All operator groups](../operators.en.md) · [Network operations](net.en.md)

Group: `net`.

<a id="library-platform-extra-apr"></a>
## APR

Apache Portable Runtime provides pools, collections and operating-system abstractions. Hash tables belong to a pool.

[Library help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/platform_extra_apr.lm3) · [Operation catalog](../../docs/core_catalog/catalog/platform_extra_apr.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`net\apr_gethostname`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L527) | Get name of the current machine `APR_DECLARE ( apr_status_t ) apr_gethostname ( char * buf , int len , apr_pool_t * cont )` |
| [`net\apr_getnameinfo`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L479) | Look up the host name from an apr\_sockaddr\_t. `APR_DECLARE ( apr_status_t ) apr_getnameinfo ( char * * hostname , apr_sockaddr_t * sa , apr_int32_t flags )` |
| [`net\apr_getservbyname`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L817) | Given an apr\_sockaddr\_t and a service name, set the port for the service `APR_DECLARE ( apr_status_t ) apr_getservbyname ( apr_sockaddr_t * sockaddr , const char * servname )` |
| [`net\apr_ipsubnet_create`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L827) | Build an ip-subnet representation from an IP address and optional netmask or number-of-bits. `APR_DECLARE ( apr_status_t ) apr_ipsubnet_create ( apr_ipsubnet_t * * ipsub , const char * ipstr , const char * mask_or_numbits , apr_pool_t * p )` |
| [`net\apr_ipsubnet_test`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L839) | Test the IP address in an apr\_sockaddr\_t against a pre-built ip-subnet representation. `APR_DECLARE ( int ) apr_ipsubnet_test ( apr_ipsubnet_t * ipsub , apr_sockaddr_t * sa )` |
| [`net\apr_mcast_hops`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L924) | Set the Multicast Time to Live (ttl) for a multicast transmission. `APR_DECLARE ( apr_status_t ) apr_mcast_hops ( apr_socket_t * sock , apr_byte_t ttl )` |
| [`net\apr_mcast_interface`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L941) | Set the Interface to be used for outgoing Multicast Transmissions. `APR_DECLARE ( apr_status_t ) apr_mcast_interface ( apr_socket_t * sock , apr_sockaddr_t * iface )` |
| [`net\apr_mcast_join`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L897) | Join a Multicast Group `APR_DECLARE ( apr_status_t ) apr_mcast_join ( apr_socket_t * sock , apr_sockaddr_t * join , apr_sockaddr_t * iface , apr_sockaddr_t * source )` |
| [`net\apr_mcast_leave`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L912) | Leave a Multicast Group. `APR_DECLARE ( apr_status_t ) apr_mcast_leave ( apr_socket_t * sock , apr_sockaddr_t * addr , apr_sockaddr_t * iface , apr_sockaddr_t * source )` |
| [`net\apr_mcast_loopback`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L932) | Toggle IP Multicast Loopback `APR_DECLARE ( apr_status_t ) apr_mcast_loopback ( apr_socket_t * sock , apr_byte_t opt )` |
| [`net\apr_parse_addr_port`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L513) | Parse hostname/IP address with scope id and port. `APR_DECLARE ( apr_status_t ) apr_parse_addr_port ( char * * addr , char * * scope_id , apr_port_t * port , const char * str , apr_pool_t * p )` |
| [`net\apr_sockaddr_equal`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L791) | See if the IP addresses in two APR socket addresses are equivalent. `APR_DECLARE ( int ) apr_sockaddr_equal ( const apr_sockaddr_t * addr1 , const apr_sockaddr_t * addr2 )` |
| [`net\apr_sockaddr_info_copy`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L440) | Copy apr\_sockaddr\_t src to dst on pool p. `APR_DECLARE ( apr_status_t ) apr_sockaddr_info_copy ( apr_sockaddr_t * * dst , const apr_sockaddr_t * src , apr_pool_t * p )` |
| [`net\apr_sockaddr_info_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L427) | Create apr\_sockaddr\_t from hostname, address family, and port. `APR_DECLARE ( apr_status_t ) apr_sockaddr_info_get ( apr_sockaddr_t * * sa , const char * hostname , apr_int32_t family , apr_port_t port , apr_int32_t flags , apr_pool_t * p )` |
| [`net\apr_sockaddr_ip_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L770) | `APR_DECLARE ( apr_status_t ) apr_sockaddr_ip_get ( char * * addr , apr_sockaddr_t * sockaddr )` |
| [`net\apr_sockaddr_ip_getbuf`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L778) | Write the IP address (in numeric address string format) of the APR socket address sockaddr into the buffer buf (of size buflen). `APR_DECLARE ( apr_status_t ) apr_sockaddr_ip_getbuf ( char * buf , apr_size_t buflen , apr_sockaddr_t * sockaddr )` |
| [`net\apr_sockaddr_is_wildcard`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L802) | See if the IP address in an APR socket address refers to the wildcard address for the protocol family (e.g., INADDR\_ANY for IPv4). `APR_DECLARE ( int ) apr_sockaddr_is_wildcard ( const apr_sockaddr_t * addr )` |
| [`net\apr_sockaddr_zone_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L466) | Retrieve the zone of an IPv6 link-local address object. `APR_DECLARE ( apr_status_t ) apr_sockaddr_zone_get ( const apr_sockaddr_t * sa , const char * * name , apr_uint32_t * id , apr_pool_t * p )` |
| [`net\apr_sockaddr_zone_set`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L451) | Set the zone of an IPv6 link-local address object. `APR_DECLARE ( apr_status_t ) apr_sockaddr_zone_set ( apr_sockaddr_t * sa , const char * zone_id )` |
| [`net\apr_socket_accept`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L375) | Accept a new connection request `APR_DECLARE ( apr_status_t ) apr_socket_accept ( apr_socket_t * * new_sock , apr_socket_t * sock , apr_pool_t * connection_pool )` |
| [`net\apr_socket_accept_filter`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L851) | Set an OS level accept filter. `apr_status_t apr_socket_accept_filter ( apr_socket_t * sock , char * name , char * args )` |
| [`net\apr_socket_addr_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L759) | `APR_DECLARE ( apr_status_t ) apr_socket_addr_get ( apr_sockaddr_t * * sa , apr_interface_e which , apr_socket_t * sock )` |
| [`net\apr_socket_atmark`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L748) | Query the specified socket if at the OOB/Urgent data mark `APR_DECLARE ( apr_status_t ) apr_socket_atmark ( apr_socket_t * sock , int * atmark )` |
| [`net\apr_socket_atreadeof`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L400) | Determine whether the receive part of the socket has been closed by the peer (such that a subsequent call to apr\_socket\_read would return APR\_EOF), if the socket's receive buffer is empty. `APR_DECLARE ( apr_status_t ) apr_socket_atreadeof ( apr_socket_t * sock , int * atreadeof )` |
| [`net\apr_socket_bind`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L351) | Bind the socket to its associated port `APR_DECLARE ( apr_status_t ) apr_socket_bind ( apr_socket_t * sock , apr_sockaddr_t * sa )` |
| [`net\apr_socket_close`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L342) | `APR_DECLARE ( apr_status_t ) apr_socket_close ( apr_socket_t * thesocket )` |
| [`net\apr_socket_connect`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L385) | Issue a connection request to a socket either on the same machine or a different one. `APR_DECLARE ( apr_status_t ) apr_socket_connect ( apr_socket_t * sock , apr_sockaddr_t * sa )` |
| [`net\apr_socket_create`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L317) | `APR_DECLARE ( apr_status_t ) apr_socket_create ( apr_socket_t * * new_sock , int family , int type , int protocol , apr_pool_t * cont )` |
| [`net\apr_socket_data_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L535) | `APR_DECLARE ( apr_status_t ) apr_socket_data_get ( void * * data , const char * key , apr_socket_t * sock )` |
| [`net\apr_socket_data_set`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L545) | Set the data associated with the current socket. `APR_DECLARE ( apr_status_t ) apr_socket_data_set ( apr_socket_t * sock , void * data , const char * key , apr_status_t ( * cleanup ) ( void * ) )` |
| [`net\apr_socket_listen`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L361) | Listen to a bound socket for connections. `APR_DECLARE ( apr_status_t ) apr_socket_listen ( apr_socket_t * sock , apr_int32_t backlog )` |
| [`net\apr_socket_opt_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L731) | Query socket options for the specified socket `APR_DECLARE ( apr_status_t ) apr_socket_opt_get ( apr_socket_t * sock , apr_int32_t opt , apr_int32_t * on )` |
| [`net\apr_socket_opt_set`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L695) | Setup socket options for the specified socket `APR_DECLARE ( apr_status_t ) apr_socket_opt_set ( apr_socket_t * sock , apr_int32_t opt , apr_int32_t on )` |
| [`net\apr_socket_protocol_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L860) | `APR_DECLARE ( apr_status_t ) apr_socket_protocol_get ( apr_socket_t * sock , int * protocol )` |
| [`net\apr_socket_recv`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L669) | Read data from a network. `APR_DECLARE ( apr_status_t ) apr_socket_recv ( apr_socket_t * sock , char * buf , apr_size_t * len )` |
| [`net\apr_socket_recvfrom`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L616) | Read data from a socket. `APR_DECLARE ( apr_status_t ) apr_socket_recvfrom ( apr_sockaddr_t * from , apr_socket_t * sock , apr_int32_t flags , char * buf , apr_size_t * len )` |
| [`net\apr_socket_send`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L566) | Send data over a network. `APR_DECLARE ( apr_status_t ) apr_socket_send ( apr_socket_t * sock , const char * buf , apr_size_t * len )` |
| [`net\apr_socket_sendfile`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L641) | Send a file from an open file descriptor to a socket, along with optional headers and trailers `APR_DECLARE ( apr_status_t ) apr_socket_sendfile ( apr_socket_t * sock , apr_file_t * file , apr_hdtr_t * hdtr , apr_off_t * offset , apr_size_t * len , apr_int32_t flags )` |
| [`net\apr_socket_sendto`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L598) | `APR_DECLARE ( apr_status_t ) apr_socket_sendto ( apr_socket_t * sock , apr_sockaddr_t * where , apr_int32_t flags , const char * buf , apr_size_t * len )` |
| [`net\apr_socket_sendv`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L587) | Send multiple buffers over a network. `APR_DECLARE ( apr_status_t ) apr_socket_sendv ( apr_socket_t * sock , const struct iovec * vec , apr_int32_t nvec , apr_size_t * len )` |
| [`net\apr_socket_shutdown`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L335) | Shutdown either reading, writing, or both sides of a socket. `APR_DECLARE ( apr_status_t ) apr_socket_shutdown ( apr_socket_t * thesocket , apr_shutdown_how_e how )` |
| [`net\apr_socket_timeout_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L739) | Query socket timeout for the specified socket `APR_DECLARE ( apr_status_t ) apr_socket_timeout_get ( apr_socket_t * sock , apr_interval_time_t * t )` |
| [`net\apr_socket_timeout_set`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L709) | Setup socket timeout for the specified socket `APR_DECLARE ( apr_status_t ) apr_socket_timeout_set ( apr_socket_t * sock , apr_interval_time_t t )` |
| [`net\apr_socket_type_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L809) | `APR_DECLARE ( apr_status_t ) apr_socket_type_get ( apr_socket_t * sock , int * type )` |

[All operator groups](../operators.en.md) · [Network operations](net.en.md)
