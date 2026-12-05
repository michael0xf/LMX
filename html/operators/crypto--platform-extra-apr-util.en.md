# APR-util

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Group: `crypto`.

<a id="library-platform-extra-apr-util"></a>
## APR-util

Companion utilities for APR include Base64 encoding with explicit destination sizing.

[Library help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) · [Operation catalog](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`crypto\apr_crypto_block_cleanup`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L481) | Clean encryption / decryption context. `APU_DECLARE ( apr_status_t ) apr_crypto_block_cleanup ( apr_crypto_block_t * ctx )` |
| [`crypto\apr_crypto_block_decrypt`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L450) | Decrypt data provided by in, write it to out. `APU_DECLARE ( apr_status_t ) apr_crypto_block_decrypt ( unsigned char * * out , apr_size_t * outlen , const unsigned char * in , apr_size_t inlen , apr_crypto_block_t * ctx )` |
| [`crypto\apr_crypto_block_decrypt_finish`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L472) | Decrypt final data block, write it to out. `APU_DECLARE ( apr_status_t ) apr_crypto_block_decrypt_finish ( unsigned char * out , apr_size_t * outlen , apr_crypto_block_t * ctx )` |
| [`crypto\apr_crypto_block_decrypt_init`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L428) | Initialise a context for decrypting arbitrary data using the given key. `APU_DECLARE ( apr_status_t ) apr_crypto_block_decrypt_init ( apr_crypto_block_t * * ctx , apr_size_t * blockSize , const unsigned char * iv , const apr_crypto_key_t * key , apr_pool_t * p )` |
| [`crypto\apr_crypto_block_encrypt`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L390) | Encrypt data provided by in, write it to out. `APU_DECLARE ( apr_status_t ) apr_crypto_block_encrypt ( unsigned char * * out , apr_size_t * outlen , const unsigned char * in , apr_size_t inlen , apr_crypto_block_t * ctx )` |
| [`crypto\apr_crypto_block_encrypt_finish`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L412) | Encrypt final data block, write it to out. `APU_DECLARE ( apr_status_t ) apr_crypto_block_encrypt_finish ( unsigned char * out , apr_size_t * outlen , apr_crypto_block_t * ctx )` |
| [`crypto\apr_crypto_block_encrypt_init`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L368) | Initialise a context for encrypting arbitrary data using the given key. `APU_DECLARE ( apr_status_t ) apr_crypto_block_encrypt_init ( apr_crypto_block_t * * ctx , const unsigned char * * iv , const apr_crypto_key_t * key , apr_size_t * blockSize , apr_pool_t * p )` |
| [`crypto\apr_crypto_cleanup`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L489) | Clean encryption / decryption context. `APU_DECLARE ( apr_status_t ) apr_crypto_cleanup ( apr_crypto_t * f )` |
| [`crypto\apr_crypto_clear`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L187) | Zero out the buffer provided when the pool is cleaned up. `APU_DECLARE ( apr_status_t ) apr_crypto_clear ( apr_pool_t * pool , void * buffer , apr_size_t size )` |
| [`crypto\apr_crypto_driver_name`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L240) | Return the name of the driver. `APU_DECLARE ( const char * ) apr_crypto_driver_name ( const apr_crypto_driver_t * driver )` |
| [`crypto\apr_crypto_equals`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L208) | Timing attacks safe buffers comparison, where the executing time does not depend on the bytes compared but solely on the number of bytes. `APU_DECLARE ( int ) apr_crypto_equals ( const void * buf1 , const void * buf2 , apr_size_t size )` |
| [`crypto\apr_crypto_error`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L250) | Get the result of the last operation on a context. `APU_DECLARE ( apr_status_t ) apr_crypto_error ( const apu_err_t * * result , const apr_crypto_t * f )` |
| [`crypto\apr_crypto_get_block_key_modes`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L294) | Get a hash table of key modes, keyed by the name of the mode against a pointer to apr\_crypto\_block\_key\_mode\_t, which in turn begins with an integer. `APU_DECLARE ( apr_status_t ) apr_crypto_get_block_key_modes ( apr_hash_t * * modes , const apr_crypto_t * f )` |
| [`crypto\apr_crypto_get_block_key_types`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L282) | Get a hash table of key types, keyed by the name of the type against a pointer to apr\_crypto\_block\_key\_type\_t, which in turn begins with an integer. `APU_DECLARE ( apr_status_t ) apr_crypto_get_block_key_types ( apr_hash_t * * types , const apr_crypto_t * f )` |
| [`crypto\apr_crypto_get_driver`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L229) | Get the driver struct for a name `APU_DECLARE ( apr_status_t ) apr_crypto_get_driver ( const apr_crypto_driver_t * * driver , const char * name , const char * params , const apu_err_t * * result , apr_pool_t * pool )` |
| [`crypto\apr_crypto_init`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L178) | `APU_DECLARE ( apr_status_t ) apr_crypto_init ( apr_pool_t * pool )` |
| [`crypto\apr_crypto_key`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L313) | Create a key from the provided secret or passphrase. `APU_DECLARE ( apr_status_t ) apr_crypto_key ( apr_crypto_key_t * * key , const apr_crypto_key_rec_t * rec , const apr_crypto_t * f , apr_pool_t * p )` |
| [`crypto\apr_crypto_make`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L269) | Create a context for supporting encryption. `APU_DECLARE ( apr_status_t ) apr_crypto_make ( apr_crypto_t * * f , const apr_crypto_driver_t * driver , const char * params , apr_pool_t * pool )` |
| [`crypto\apr_crypto_memzero`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L197) | Always zero out the buffer provided, without being optimized out by the compiler. `APU_DECLARE ( apr_status_t ) apr_crypto_memzero ( void * buffer , apr_size_t size )` |
| [`crypto\apr_crypto_passphrase`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L345) | Create a key from the given passphrase. `APU_DECLARE ( apr_status_t ) apr_crypto_passphrase ( apr_crypto_key_t * * key , apr_size_t * ivSize , const char * pass , apr_size_t passLen , const unsigned char * salt , apr_size_t saltLen , const apr_crypto_block_key_type_e type , const apr_crypto_block_key_mode_e mode , const int doPad , const int iterations , const apr_crypto_t * f , apr_pool_t * p )` |
| [`crypto\apr_crypto_shutdown`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L497) | Shutdown the crypto library. `APU_DECLARE ( apr_status_t ) apr_crypto_shutdown ( const apr_crypto_driver_t * driver )` |

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
