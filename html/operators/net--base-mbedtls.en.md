# Mbed TLS

[All operator groups](../operators.en.md) · [Network operations](net.en.md)

Group: `net`.

<a id="library-base-mbedtls"></a>
## Mbed TLS

TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. Version queries require no network or key material.

[Library help](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/base_mbedtls.lm3) · [Operation catalog](../../docs/core_catalog/catalog/base_mbedtls.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`net\mbedtls_net_accept`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/net_sockets.h#L157) | Accept a connection from a remote client `int mbedtls_net_accept ( mbedtls_net_context * bind_ctx , mbedtls_net_context * client_ctx , void * client_ip , size_t buf_size , size_t * cip_len )` |
| [`net\mbedtls_net_bind`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/net_sockets.h#L137) | Create a receiving socket on bind\_ip:port in the chosen protocol. `int mbedtls_net_bind ( mbedtls_net_context * ctx , const char * bind_ip , const char * port , int proto )` |
| [`net\mbedtls_net_close`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/net_sockets.h#L282) | Closes down the connection and free associated data `void mbedtls_net_close ( mbedtls_net_context * ctx )` |
| [`net\mbedtls_net_connect`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/net_sockets.h#L117) | Initiate a connection with host:port in the given protocol `int mbedtls_net_connect ( mbedtls_net_context * ctx , const char * host , const char * port , int proto )` |
| [`net\mbedtls_net_free`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/net_sockets.h#L293) | Gracefully shutdown the connection and free associated data `void mbedtls_net_free ( mbedtls_net_context * ctx )` |
| [`net\mbedtls_net_init`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/net_sockets.h#L100) | Initialize a context Just makes the context ready to be used or freed safely. `void mbedtls_net_init ( mbedtls_net_context * ctx )` |
| [`net\mbedtls_net_poll`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/net_sockets.h#L186) | Check and wait for the context to be ready for read/write `int mbedtls_net_poll ( mbedtls_net_context * ctx , uint32_t rw , uint32_t timeout )` |
| [`net\mbedtls_net_recv`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/net_sockets.h#L228) | Read at most 'len' characters. `int mbedtls_net_recv ( void * ctx , unsigned char * buf , size_t len )` |
| [`net\mbedtls_net_recv_timeout`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/net_sockets.h#L270) | Read at most 'len' characters, blocking for at most 'timeout' seconds. `int mbedtls_net_recv_timeout ( void * ctx , unsigned char * buf , size_t len , uint32_t timeout )` |
| [`net\mbedtls_net_send`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/net_sockets.h#L242) | Write at most 'len' characters. `int mbedtls_net_send ( void * ctx , const unsigned char * buf , size_t len )` |
| [`net\mbedtls_net_set_block`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/net_sockets.h#L195) | Set the socket blocking `int mbedtls_net_set_block ( mbedtls_net_context * ctx )` |
| [`net\mbedtls_net_set_nonblock`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/net_sockets.h#L204) | Set the socket non-blocking `int mbedtls_net_set_nonblock ( mbedtls_net_context * ctx )` |
| [`net\mbedtls_net_usleep`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/net_sockets.h#L214) | `void mbedtls_net_usleep ( unsigned long usec )` |

[All operator groups](../operators.en.md) · [Network operations](net.en.md)
