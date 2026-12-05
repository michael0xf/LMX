# Mbed TLS — mbedtls/pkcs12.h … psa/crypto_compat.h

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Группа: `crypto`.

<a id="library-base-mbedtls"></a>
## Mbed TLS

TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. Запрос версии не требует сети или ключей.

[Справка библиотеки](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/base_mbedtls.lm3) · [Каталог операций](../../docs/core_catalog/catalog/base_mbedtls.lmx)

### Пример

Чтение номера версии Mbed TLS в числовом формате.

```lmx
Examples:
    usage:
        return: unsigned
        run:
            return: C99Direct_capi_b30b8cb798a1ae9c\invoke()
```

В проверке примера ожидается: `50726656`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/base_mbedtls.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `mbedtls/pkcs12.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\mbedtls_pkcs12_derivation`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs12.h#L177) | The PKCS#12 derivation function uses a password and a salt to produce pseudo-random bits for a particular "purpose". `int mbedtls_pkcs12_derivation ( unsigned char * data , size_t datalen , const unsigned char * pwd , size_t pwdlen , const unsigned char * salt , size_t saltlen , mbedtls_md_type_t mbedtls_md , int id , int iterations )` |
| [`crypto\mbedtls_pkcs12_pbe`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs12.h#L89) | `int MBEDTLS_DEPRECATED mbedtls_pkcs12_pbe ( mbedtls_asn1_buf * pbe_params , int mode , mbedtls_cipher_type_t cipher_type , mbedtls_md_type_t md_type , const unsigned char * pwd , size_t pwdlen , const unsigned char * data , size_t len , unsigned char * output )` |
| [`crypto\mbedtls_pkcs12_pbe_ext`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs12.h#L139) | PKCS12 Password Based function (encryption / decryption) for cipher-based and mbedtls\_md-based PBE's `int mbedtls_pkcs12_pbe_ext ( mbedtls_asn1_buf * pbe_params , int mode , mbedtls_cipher_type_t cipher_type , mbedtls_md_type_t md_type , const unsigned char * pwd , size_t pwdlen , const unsigned char * data , size_t len , unsigned char * output , size_t output_size , size_t * output_len )` |

#### `mbedtls/pkcs5.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\mbedtls_pkcs5_pbes2`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs5.h#L84) | `int MBEDTLS_DEPRECATED mbedtls_pkcs5_pbes2 ( const mbedtls_asn1_buf * pbe_params , int mode , const unsigned char * pwd , size_t pwdlen , const unsigned char * data , size_t datalen , unsigned char * output )` |
| [`crypto\mbedtls_pkcs5_pbes2_ext`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs5.h#L125) | PKCS#5 PBES2 function `int mbedtls_pkcs5_pbes2_ext ( const mbedtls_asn1_buf * pbe_params , int mode , const unsigned char * pwd , size_t pwdlen , const unsigned char * data , size_t datalen , unsigned char * output , size_t output_size , size_t * output_len )` |
| [`crypto\mbedtls_pkcs5_pbkdf2_hmac`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs5.h#L173) | `int MBEDTLS_DEPRECATED mbedtls_pkcs5_pbkdf2_hmac ( mbedtls_md_context_t * ctx , const unsigned char * password , size_t plen , const unsigned char * salt , size_t slen , unsigned int iteration_count , uint32_t key_length , unsigned char * output )` |
| [`crypto\mbedtls_pkcs5_pbkdf2_hmac_ext`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs5.h#L149) | PKCS#5 PBKDF2 using HMAC without using the HMAC context `int mbedtls_pkcs5_pbkdf2_hmac_ext ( mbedtls_md_type_t md_type , const unsigned char * password , size_t plen , const unsigned char * salt , size_t slen , unsigned int iteration_count , uint32_t key_length , unsigned char * output )` |
| [`crypto\mbedtls_pkcs5_self_test`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs5.h#L190) | `int mbedtls_pkcs5_self_test ( int verbose )` |

#### `mbedtls/pkcs7.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\mbedtls_pkcs7_free`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs7.h#L246) | Unallocate all PKCS #7 data and zeroize the memory. `void mbedtls_pkcs7_free ( mbedtls_pkcs7 * pkcs7 )` |
| [`crypto\mbedtls_pkcs7_init`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs7.h#L155) | `void mbedtls_pkcs7_init ( mbedtls_pkcs7 * pkcs7 )` |
| [`crypto\mbedtls_pkcs7_parse_der`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs7.h#L173) | Parse a single DER formatted PKCS #7 detached signature. `int mbedtls_pkcs7_parse_der ( mbedtls_pkcs7 * pkcs7 , const unsigned char * buf , const size_t buflen )` |
| [`crypto\mbedtls_pkcs7_signed_data_verify`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs7.h#L204) | Verification of PKCS #7 signature against a caller-supplied certificate. `int mbedtls_pkcs7_signed_data_verify ( mbedtls_pkcs7 * pkcs7 , const mbedtls_x509_crt * cert , const unsigned char * data , size_t datalen )` |
| [`crypto\mbedtls_pkcs7_signed_hash_verify`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs7.h#L236) | Verification of PKCS #7 signature against a caller-supplied certificate. `int mbedtls_pkcs7_signed_hash_verify ( mbedtls_pkcs7 * pkcs7 , const mbedtls_x509_crt * cert , const unsigned char * hash , size_t hashlen )` |

#### `mbedtls/platform.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\mbedtls_calloc`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform.h#L148) | `extern void * mbedtls_calloc ( size_t n , size_t size )` |
| [`crypto\mbedtls_free`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform.h#L149) | `extern void mbedtls_free ( void * ptr )` |
| [`crypto\mbedtls_platform_set_calloc_free`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform.h#L160) | `int mbedtls_platform_set_calloc_free ( void * ( * calloc_func ) ( size_t , size_t ) , void ( * free_func ) ( void * ) )` |
| [`crypto\mbedtls_platform_set_exit`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform.h#L364) | `int mbedtls_platform_set_exit ( void ( * exit_func ) ( int status ) )` |
| [`crypto\mbedtls_platform_set_fprintf`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform.h#L187) | `int mbedtls_platform_set_fprintf ( int ( * fprintf_func ) ( FILE * stream , const char * , ... ) )` |
| [`crypto\mbedtls_platform_set_nv_seed`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform.h#L445) | This function allows configuring custom seed file writing and reading functions. `int mbedtls_platform_set_nv_seed ( int ( * nv_seed_read_func ) ( unsigned char * buf , size_t buf_len ) , int ( * nv_seed_write_func ) ( unsigned char * buf , size_t buf_len ) )` |
| [`crypto\mbedtls_platform_set_printf`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform.h#L213) | `int mbedtls_platform_set_printf ( int ( * printf_func ) ( const char * , ... ) )` |
| [`crypto\mbedtls_platform_set_setbuf`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform.h#L328) | `int mbedtls_platform_set_setbuf ( void ( * setbuf_func ) ( FILE * stream , char * buf ) )` |
| [`crypto\mbedtls_platform_set_snprintf`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform.h#L248) | `int mbedtls_platform_set_snprintf ( int ( * snprintf_func ) ( char * s , size_t n , const char * format , ... ) )` |
| [`crypto\mbedtls_platform_set_vsnprintf`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform.h#L285) | `int mbedtls_platform_set_vsnprintf ( int ( * vsnprintf_func ) ( char * s , size_t n , const char * format , va_list arg ) )` |
| [`crypto\mbedtls_platform_setup`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform.h#L495) | This function performs any platform-specific initialization operations. `int mbedtls_platform_setup ( mbedtls_platform_context * ctx )` |
| [`crypto\mbedtls_platform_std_nv_seed_read`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform.h#L428) | `int mbedtls_platform_std_nv_seed_read ( unsigned char * buf , size_t buf_len )` |
| [`crypto\mbedtls_platform_std_nv_seed_write`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform.h#L429) | `int mbedtls_platform_std_nv_seed_write ( unsigned char * buf , size_t buf_len )` |
| [`crypto\mbedtls_platform_teardown`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform.h#L510) | This function performs any platform teardown operations. `void mbedtls_platform_teardown ( mbedtls_platform_context * ctx )` |
| [`crypto\mbedtls_platform_win32_snprintf`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform.h#L234) | `int mbedtls_platform_win32_snprintf ( char * s , size_t n , const char * fmt , ... )` |
| [`crypto\mbedtls_platform_win32_vsnprintf`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform.h#L271) | `int mbedtls_platform_win32_vsnprintf ( char * s , size_t n , const char * fmt , va_list arg )` |

#### `mbedtls/platform_time.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\mbedtls_ms_time`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform_time.h#L51) | Get time in milliseconds. `mbedtls_ms_time_t mbedtls_ms_time ( void )` |
| [`crypto\mbedtls_platform_set_time`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform_time.h#L66) | `int mbedtls_platform_set_time ( mbedtls_time_t ( * time_func ) ( mbedtls_time_t * time ) )` |

#### `mbedtls/platform_util.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\mbedtls_platform_gmtime_r`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform_util.h#L239) | Platform-specific implementation of gmtime\_r() `struct tm * mbedtls_platform_gmtime_r ( const mbedtls_time_t * tt , struct tm * tm_buf )` |
| [`crypto\mbedtls_platform_zeroize`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform_util.h#L159) | Securely zeroize a buffer `void mbedtls_platform_zeroize ( void * buf , size_t len )` |

#### `mbedtls/poly1305.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\mbedtls_poly1305_finish`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L128) | This function generates the Poly1305 Message Authentication Code (MAC). `int mbedtls_poly1305_finish ( mbedtls_poly1305_context * ctx , unsigned char mac [ 16 ] )` |
| [`crypto\mbedtls_poly1305_free`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L76) | This function releases and clears the specified Poly1305 context. `void mbedtls_poly1305_free ( mbedtls_poly1305_context * ctx )` |
| [`crypto\mbedtls_poly1305_init`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L66) | This function initializes the specified Poly1305 context. `void mbedtls_poly1305_init ( mbedtls_poly1305_context * ctx )` |
| [`crypto\mbedtls_poly1305_mac`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L149) | This function calculates the Poly1305 MAC of the input buffer with the provided key. `int mbedtls_poly1305_mac ( const unsigned char key [ 32 ] , const unsigned char * input , size_t ilen , unsigned char mac [ 16 ] )` |
| [`crypto\mbedtls_poly1305_self_test`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L161) | The Poly1305 checkup routine. `int mbedtls_poly1305_self_test ( int verbose )` |
| [`crypto\mbedtls_poly1305_starts`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L91) | This function sets the one-time authentication key. `int mbedtls_poly1305_starts ( mbedtls_poly1305_context * ctx , const unsigned char key [ 32 ] )` |
| [`crypto\mbedtls_poly1305_update`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L112) | This functions feeds an input buffer into an ongoing Poly1305 computation. `int mbedtls_poly1305_update ( mbedtls_poly1305_context * ctx , const unsigned char * input , size_t ilen )` |

#### `mbedtls/psa_util.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\mbedtls_ecc_group_from_psa`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/psa_util.h#L102) | `mbedtls_ecp_group_id mbedtls_ecc_group_from_psa ( psa_ecc_family_t family , size_t bits )` |
| [`crypto\mbedtls_ecc_group_to_psa`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/psa_util.h#L87) | Convert an ECC curve identifier from the Mbed TLS encoding to PSA. `psa_ecc_family_t mbedtls_ecc_group_to_psa ( mbedtls_ecp_group_id grpid , size_t * bits )` |
| [`crypto\mbedtls_ecdsa_der_to_raw`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/psa_util.h#L200) | Convert an ECDSA signature from DER ASN.1 format to raw format. `int mbedtls_ecdsa_der_to_raw ( size_t bits , const unsigned char * der , size_t der_len , unsigned char * raw , size_t raw_size , size_t * raw_len )` |
| [`crypto\mbedtls_ecdsa_raw_to_der`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/psa_util.h#L175) | Convert an ECDSA signature from raw format to DER ASN.1 format. `int mbedtls_ecdsa_raw_to_der ( size_t bits , const unsigned char * raw , size_t raw_len , unsigned char * der , size_t der_size , size_t * der_len )` |
| [`crypto\mbedtls_md_psa_alg_from_type`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/psa_util.h#L121) | This function returns the PSA algorithm identifier associated with the given digest type. `static inline psa_algorithm_t mbedtls_md_psa_alg_from_type ( mbedtls_md_type_t md_type )` |
| [`crypto\mbedtls_md_type_from_psa_alg`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/psa_util.h#L138) | This function returns the given digest type associated with the PSA algorithm identifier. `static inline mbedtls_md_type_t mbedtls_md_type_from_psa_alg ( psa_algorithm_t psa_alg )` |
| [`crypto\mbedtls_psa_get_random`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/psa_util.h#L57) | `int mbedtls_psa_get_random ( void * p_rng , unsigned char * output , size_t output_size )` |

#### `mbedtls/ripemd160.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\mbedtls_internal_ripemd160_process`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ripemd160.h#L105) | RIPEMD-160 process data block (internal use only) `int mbedtls_internal_ripemd160_process ( mbedtls_ripemd160_context * ctx , const unsigned char data [ 64 ] )` |
| [`crypto\mbedtls_ripemd160`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ripemd160.h#L117) | Output = RIPEMD-160( input buffer ) `int mbedtls_ripemd160 ( const unsigned char * input , size_t ilen , unsigned char output [ 20 ] )` |
| [`crypto\mbedtls_ripemd160_clone`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ripemd160.h#L61) | Clone (the state of) a RIPEMD-160 context `void mbedtls_ripemd160_clone ( mbedtls_ripemd160_context * dst , const mbedtls_ripemd160_context * src )` |
| [`crypto\mbedtls_ripemd160_finish`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ripemd160.h#L94) | `int mbedtls_ripemd160_finish ( mbedtls_ripemd160_context * ctx , unsigned char output [ 20 ] )` |
| [`crypto\mbedtls_ripemd160_free`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ripemd160.h#L53) | `void mbedtls_ripemd160_free ( mbedtls_ripemd160_context * ctx )` |
| [`crypto\mbedtls_ripemd160_init`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ripemd160.h#L46) | `void mbedtls_ripemd160_init ( mbedtls_ripemd160_context * ctx )` |
| [`crypto\mbedtls_ripemd160_self_test`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ripemd160.h#L128) | `int mbedtls_ripemd160_self_test ( int verbose )` |
| [`crypto\mbedtls_ripemd160_starts`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ripemd160.h#L71) | `int mbedtls_ripemd160_starts ( mbedtls_ripemd160_context * ctx )` |
| [`crypto\mbedtls_ripemd160_update`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ripemd160.h#L82) | `int mbedtls_ripemd160_update ( mbedtls_ripemd160_context * ctx , const unsigned char * input , size_t ilen )` |

#### `mbedtls/rsa.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\mbedtls_rsa_check_privkey`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L524) | `int mbedtls_rsa_check_privkey ( const mbedtls_rsa_context * ctx )` |
| [`crypto\mbedtls_rsa_check_pub_priv`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L537) | `int mbedtls_rsa_check_pub_priv ( const mbedtls_rsa_context * pub , const mbedtls_rsa_context * prv )` |
| [`crypto\mbedtls_rsa_check_pubkey`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L486) | This function checks if a context contains at least an RSA public key. `int mbedtls_rsa_check_pubkey ( const mbedtls_rsa_context * ctx )` |
| [`crypto\mbedtls_rsa_complete`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L307) | `int mbedtls_rsa_complete ( mbedtls_rsa_context * ctx )` |
| [`crypto\mbedtls_rsa_copy`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L1143) | This function copies the components of an RSA context. `int mbedtls_rsa_copy ( mbedtls_rsa_context * dst , const mbedtls_rsa_context * src )` |
| [`crypto\mbedtls_rsa_export`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L349) | This function exports the core parameters of an RSA key. `int mbedtls_rsa_export ( const mbedtls_rsa_context * ctx , mbedtls_mpi * N , mbedtls_mpi * P , mbedtls_mpi * Q , mbedtls_mpi * D , mbedtls_mpi * E )` |
| [`crypto\mbedtls_rsa_export_crt`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L426) | `int mbedtls_rsa_export_crt ( const mbedtls_rsa_context * ctx , mbedtls_mpi * DP , mbedtls_mpi * DQ , mbedtls_mpi * QP )` |
| [`crypto\mbedtls_rsa_export_raw`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L400) | This function exports core parameters of an RSA key in raw big-endian binary format. `int mbedtls_rsa_export_raw ( const mbedtls_rsa_context * ctx , unsigned char * N , size_t N_len , unsigned char * P , size_t P_len , unsigned char * Q , size_t Q_len , unsigned char * D , size_t D_len , unsigned char * E , size_t E_len )` |
| [`crypto\mbedtls_rsa_free`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L1152) | This function frees the components of an RSA key. `void mbedtls_rsa_free ( mbedtls_rsa_context * ctx )` |
| [`crypto\mbedtls_rsa_gen_key`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L467) | This function generates an RSA keypair. `int mbedtls_rsa_gen_key ( mbedtls_rsa_context * ctx , mbedtls_f_rng_t * f_rng , void * p_rng , unsigned int nbits , int exponent )` |
| [`crypto\mbedtls_rsa_get_bitlen`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L437) | This function retrieves the length of the RSA modulus in bits. `size_t mbedtls_rsa_get_bitlen ( const mbedtls_rsa_context * ctx )` |
| [`crypto\mbedtls_rsa_get_len`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L447) | This function retrieves the length of RSA modulus in Bytes. `size_t mbedtls_rsa_get_len ( const mbedtls_rsa_context * ctx )` |
| [`crypto\mbedtls_rsa_get_md_alg`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L198) | This function retrieves hash identifier of mbedtls\_md\_type\_t type. `int mbedtls_rsa_get_md_alg ( const mbedtls_rsa_context * ctx )` |
| [`crypto\mbedtls_rsa_get_padding_mode`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L187) | This function retrieves padding mode of initialized RSA context. `int mbedtls_rsa_get_padding_mode ( const mbedtls_rsa_context * ctx )` |
| [`crypto\mbedtls_rsa_import`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L229) | `int mbedtls_rsa_import ( mbedtls_rsa_context * ctx , const mbedtls_mpi * N , const mbedtls_mpi * P , const mbedtls_mpi * Q , const mbedtls_mpi * D , const mbedtls_mpi * E )` |
| [`crypto\mbedtls_rsa_import_raw`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L268) | `int mbedtls_rsa_import_raw ( mbedtls_rsa_context * ctx , unsigned char const * N , size_t N_len , unsigned char const * P , size_t P_len , unsigned char const * Q , size_t Q_len , unsigned char const * D , size_t D_len , unsigned char const * E , size_t E_len )` |
| [`crypto\mbedtls_rsa_init`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L139) | This function initializes an RSA context. `void mbedtls_rsa_init ( mbedtls_rsa_context * ctx )` |
| [`crypto\mbedtls_rsa_pkcs1_decrypt`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L727) | This function performs an RSA operation, then removes the message padding. `int mbedtls_rsa_pkcs1_decrypt ( mbedtls_rsa_context * ctx , mbedtls_f_rng_t * f_rng , void * p_rng , size_t * olen , const unsigned char * input , unsigned char * output , size_t output_max_len )` |
| [`crypto\mbedtls_rsa_pkcs1_encrypt`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L621) | This function adds the message padding, then performs an RSA operation. `int mbedtls_rsa_pkcs1_encrypt ( mbedtls_rsa_context * ctx , mbedtls_f_rng_t * f_rng , void * p_rng , size_t ilen , const unsigned char * input , unsigned char * output )` |
| [`crypto\mbedtls_rsa_pkcs1_sign`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L857) | `int mbedtls_rsa_pkcs1_sign ( mbedtls_rsa_context * ctx , mbedtls_f_rng_t * f_rng , void * p_rng , mbedtls_md_type_t md_alg , unsigned int hashlen , const unsigned char * hash , unsigned char * sig )` |
| [`crypto\mbedtls_rsa_pkcs1_verify`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L1026) | This function performs a public RSA operation and checks the message digest. `int mbedtls_rsa_pkcs1_verify ( mbedtls_rsa_context * ctx , mbedtls_md_type_t md_alg , unsigned int hashlen , const unsigned char * hash , const unsigned char * sig )` |
| [`crypto\mbedtls_rsa_private`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L592) | `int mbedtls_rsa_private ( mbedtls_rsa_context * ctx , mbedtls_f_rng_t * f_rng , void * p_rng , const unsigned char * input , unsigned char * output )` |
| [`crypto\mbedtls_rsa_public`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L559) | This function performs an RSA public key operation. `int mbedtls_rsa_public ( mbedtls_rsa_context * ctx , const unsigned char * input , unsigned char * output )` |
| [`crypto\mbedtls_rsa_rsaes_oaep_decrypt`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L814) | This function performs a PKCS#1 v2.1 OAEP decryption operation (RSAES-OAEP-DECRYPT). `int mbedtls_rsa_rsaes_oaep_decrypt ( mbedtls_rsa_context * ctx , mbedtls_f_rng_t * f_rng , void * p_rng , const unsigned char * label , size_t label_len , size_t * olen , const unsigned char * input , unsigned char * output , size_t output_max_len )` |
| [`crypto\mbedtls_rsa_rsaes_oaep_encrypt`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L682) | This function performs a PKCS#1 v2.1 OAEP encryption operation (RSAES-OAEP-ENCRYPT). `int mbedtls_rsa_rsaes_oaep_encrypt ( mbedtls_rsa_context * ctx , mbedtls_f_rng_t * f_rng , void * p_rng , const unsigned char * label , size_t label_len , size_t ilen , const unsigned char * input , unsigned char * output )` |
| [`crypto\mbedtls_rsa_rsaes_pkcs1_v15_decrypt`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L773) | This function performs a PKCS#1 v1.5 decryption operation (RSAES-PKCS1-v1\_5-DECRYPT). `int mbedtls_rsa_rsaes_pkcs1_v15_decrypt ( mbedtls_rsa_context * ctx , mbedtls_f_rng_t * f_rng , void * p_rng , size_t * olen , const unsigned char * input , unsigned char * output , size_t output_max_len )` |
| [`crypto\mbedtls_rsa_rsaes_pkcs1_v15_encrypt`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L648) | This function performs a PKCS#1 v1.5 encryption operation (RSAES-PKCS1-v1\_5-ENCRYPT). `int mbedtls_rsa_rsaes_pkcs1_v15_encrypt ( mbedtls_rsa_context * ctx , mbedtls_f_rng_t * f_rng , void * p_rng , size_t ilen , const unsigned char * input , unsigned char * output )` |
| [`crypto\mbedtls_rsa_rsassa_pkcs1_v15_sign`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L889) | `int mbedtls_rsa_rsassa_pkcs1_v15_sign ( mbedtls_rsa_context * ctx , mbedtls_f_rng_t * f_rng , void * p_rng , mbedtls_md_type_t md_alg , unsigned int hashlen , const unsigned char * hash , unsigned char * sig )` |
| [`crypto\mbedtls_rsa_rsassa_pkcs1_v15_verify`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L1051) | This function performs a PKCS#1 v1.5 verification operation (RSASSA-PKCS1-v1\_5-VERIFY). `int mbedtls_rsa_rsassa_pkcs1_v15_verify ( mbedtls_rsa_context * ctx , mbedtls_md_type_t md_alg , unsigned int hashlen , const unsigned char * hash , const unsigned char * sig )` |
| [`crypto\mbedtls_rsa_rsassa_pss_sign`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L991) | This function performs a PKCS#1 v2.1 PSS signature operation (RSASSA-PSS-SIGN). `int mbedtls_rsa_rsassa_pss_sign ( mbedtls_rsa_context * ctx , mbedtls_f_rng_t * f_rng , void * p_rng , mbedtls_md_type_t md_alg , unsigned int hashlen , const unsigned char * hash , unsigned char * sig )` |
| [`crypto\mbedtls_rsa_rsassa_pss_sign_ext`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L941) | This function performs a PKCS#1 v2.1 PSS signature operation (RSASSA-PSS-SIGN). `int mbedtls_rsa_rsassa_pss_sign_ext ( mbedtls_rsa_context * ctx , mbedtls_f_rng_t * f_rng , void * p_rng , mbedtls_md_type_t md_alg , unsigned int hashlen , const unsigned char * hash , int saltlen , unsigned char * sig )` |
| [`crypto\mbedtls_rsa_rsassa_pss_verify`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L1086) | This function performs a PKCS#1 v2.1 PSS verification operation (RSASSA-PSS-VERIFY). `int mbedtls_rsa_rsassa_pss_verify ( mbedtls_rsa_context * ctx , mbedtls_md_type_t md_alg , unsigned int hashlen , const unsigned char * hash , const unsigned char * sig )` |
| [`crypto\mbedtls_rsa_rsassa_pss_verify_ext`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L1126) | This function performs a PKCS#1 v2.1 PSS verification operation (RSASSA-PSS-VERIFY). `int mbedtls_rsa_rsassa_pss_verify_ext ( mbedtls_rsa_context * ctx , mbedtls_md_type_t md_alg , unsigned int hashlen , const unsigned char * hash , mbedtls_md_type_t mgf1_hash_id , int expected_salt_len , const unsigned char * sig )` |
| [`crypto\mbedtls_rsa_self_test`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L1162) | The RSA checkup routine. `int mbedtls_rsa_self_test ( int verbose )` |
| [`crypto\mbedtls_rsa_set_padding`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L175) | `int mbedtls_rsa_set_padding ( mbedtls_rsa_context * ctx , int padding , mbedtls_md_type_t hash_id )` |

#### `mbedtls/sha1.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\mbedtls_internal_sha1_process`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha1.h#L168) | SHA-1 process data block (internal use only). `int mbedtls_internal_sha1_process ( mbedtls_sha1_context * ctx , const unsigned char data [ 64 ] )` |
| [`crypto\mbedtls_sha1`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha1.h#L194) | This function calculates the SHA-1 checksum of a buffer. `int mbedtls_sha1 ( const unsigned char * input , size_t ilen , unsigned char output [ 20 ] )` |
| [`crypto\mbedtls_sha1_clone`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha1.h#L95) | This function clones the state of a SHA-1 context. `void mbedtls_sha1_clone ( mbedtls_sha1_context * dst , const mbedtls_sha1_context * src )` |
| [`crypto\mbedtls_sha1_finish`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha1.h#L150) | This function finishes the SHA-1 operation, and writes the result to the output buffer. `int mbedtls_sha1_finish ( mbedtls_sha1_context * ctx , unsigned char output [ 20 ] )` |
| [`crypto\mbedtls_sha1_free`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha1.h#L82) | This function clears a SHA-1 context. `void mbedtls_sha1_free ( mbedtls_sha1_context * ctx )` |
| [`crypto\mbedtls_sha1_init`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha1.h#L67) | This function initializes a SHA-1 context. `void mbedtls_sha1_init ( mbedtls_sha1_context * ctx )` |
| [`crypto\mbedtls_sha1_self_test`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha1.h#L211) | The SHA-1 checkup routine. `int mbedtls_sha1_self_test ( int verbose )` |
| [`crypto\mbedtls_sha1_starts`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha1.h#L111) | This function starts a SHA-1 checksum calculation. `int mbedtls_sha1_starts ( mbedtls_sha1_context * ctx )` |
| [`crypto\mbedtls_sha1_update`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha1.h#L130) | This function feeds an input buffer into an ongoing SHA-1 checksum calculation. `int mbedtls_sha1_update ( mbedtls_sha1_context * ctx , const unsigned char * input , size_t ilen )` |

#### `mbedtls/sha256.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\mbedtls_internal_sha256_process`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha256.h#L142) | This function processes a single data block within the ongoing SHA-256 computation. `int mbedtls_internal_sha256_process ( mbedtls_sha256_context * ctx , const unsigned char data [ 64 ] )` |
| [`crypto\mbedtls_sha224_self_test`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha256.h#L181) | The SHA-224 checkup routine. `int mbedtls_sha224_self_test ( int verbose )` |
| [`crypto\mbedtls_sha256`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha256.h#L167) | This function calculates the SHA-224 or SHA-256 checksum of a buffer. `int mbedtls_sha256 ( const unsigned char * input , size_t ilen , unsigned char * output , int is224 )` |
| [`crypto\mbedtls_sha256_clone`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha256.h#L77) | This function clones the state of a SHA-256 context. `void mbedtls_sha256_clone ( mbedtls_sha256_context * dst , const mbedtls_sha256_context * src )` |
| [`crypto\mbedtls_sha256_finish`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha256.h#L127) | This function finishes the SHA-256 operation, and writes the result to the output buffer. `int mbedtls_sha256_finish ( mbedtls_sha256_context * ctx , unsigned char * output )` |
| [`crypto\mbedtls_sha256_free`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha256.h#L69) | This function clears a SHA-256 context. `void mbedtls_sha256_free ( mbedtls_sha256_context * ctx )` |
| [`crypto\mbedtls_sha256_init`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha256.h#L60) | This function initializes a SHA-256 context. `void mbedtls_sha256_init ( mbedtls_sha256_context * ctx )` |
| [`crypto\mbedtls_sha256_self_test`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha256.h#L191) | The SHA-256 checkup routine. `int mbedtls_sha256_self_test ( int verbose )` |
| [`crypto\mbedtls_sha256_starts`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha256.h#L95) | This function starts a SHA-224 or SHA-256 checksum calculation. `int mbedtls_sha256_starts ( mbedtls_sha256_context * ctx , int is224 )` |
| [`crypto\mbedtls_sha256_update`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha256.h#L110) | This function feeds an input buffer into an ongoing SHA-256 checksum calculation. `int mbedtls_sha256_update ( mbedtls_sha256_context * ctx , const unsigned char * input , size_t ilen )` |

#### `mbedtls/sha3.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\mbedtls_sha3`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha3.h#L153) | This function calculates the SHA-3 checksum of a buffer. `int mbedtls_sha3 ( mbedtls_sha3_id id , const uint8_t * input , size_t ilen , uint8_t * output , size_t olen )` |
| [`crypto\mbedtls_sha3_clone`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha3.h#L80) | This function clones the state of a SHA-3 context. `void mbedtls_sha3_clone ( mbedtls_sha3_context * dst , const mbedtls_sha3_context * src )` |
| [`crypto\mbedtls_sha3_finish`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha3.h#L127) | This function finishes the SHA-3 operation, and writes the result to the output buffer. `int mbedtls_sha3_finish ( mbedtls_sha3_context * ctx , uint8_t * output , size_t olen )` |
| [`crypto\mbedtls_sha3_free`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha3.h#L72) | This function clears a SHA-3 context. `void mbedtls_sha3_free ( mbedtls_sha3_context * ctx )` |
| [`crypto\mbedtls_sha3_init`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha3.h#L63) | This function initializes a SHA-3 context. `void mbedtls_sha3_init ( mbedtls_sha3_context * ctx )` |
| [`crypto\mbedtls_sha3_self_test`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha3.h#L165) | Checkup routine for the algorithms implemented by this module: SHA3-224, SHA3-256, SHA3-384, SHA3-512. `int mbedtls_sha3_self_test ( int verbose )` |
| [`crypto\mbedtls_sha3_starts`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha3.h#L93) | This function starts a SHA-3 checksum calculation. `int mbedtls_sha3_starts ( mbedtls_sha3_context * ctx , mbedtls_sha3_id id )` |
| [`crypto\mbedtls_sha3_update`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha3.h#L108) | This function feeds an input buffer into an ongoing SHA-3 checksum calculation. `int mbedtls_sha3_update ( mbedtls_sha3_context * ctx , const uint8_t * input , size_t ilen )` |

#### `mbedtls/sha512.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\mbedtls_internal_sha512_process`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha512.h#L143) | This function processes a single data block within the ongoing SHA-512 computation. `int mbedtls_internal_sha512_process ( mbedtls_sha512_context * ctx , const unsigned char data [ 128 ] )` |
| [`crypto\mbedtls_sha384_self_test`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha512.h#L189) | The SHA-384 checkup routine. `int mbedtls_sha384_self_test ( int verbose )` |
| [`crypto\mbedtls_sha512`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha512.h#L175) | This function calculates the SHA-512 or SHA-384 checksum of a buffer. `int mbedtls_sha512 ( const unsigned char * input , size_t ilen , unsigned char * output , int is384 )` |
| [`crypto\mbedtls_sha512_clone`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha512.h#L78) | This function clones the state of a SHA-512 context. `void mbedtls_sha512_clone ( mbedtls_sha512_context * dst , const mbedtls_sha512_context * src )` |
| [`crypto\mbedtls_sha512_finish`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha512.h#L128) | This function finishes the SHA-512 operation, and writes the result to the output buffer. `int mbedtls_sha512_finish ( mbedtls_sha512_context * ctx , unsigned char * output )` |
| [`crypto\mbedtls_sha512_free`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha512.h#L70) | This function clears a SHA-512 context. `void mbedtls_sha512_free ( mbedtls_sha512_context * ctx )` |
| [`crypto\mbedtls_sha512_init`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha512.h#L60) | This function initializes a SHA-512 context. `void mbedtls_sha512_init ( mbedtls_sha512_context * ctx )` |
| [`crypto\mbedtls_sha512_self_test`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha512.h#L199) | The SHA-512 checkup routine. `int mbedtls_sha512_self_test ( int verbose )` |
| [`crypto\mbedtls_sha512_starts`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha512.h#L96) | This function starts a SHA-384 or SHA-512 checksum calculation. `int mbedtls_sha512_starts ( mbedtls_sha512_context * ctx , int is384 )` |
| [`crypto\mbedtls_sha512_update`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha512.h#L111) | This function feeds an input buffer into an ongoing SHA-512 checksum calculation. `int mbedtls_sha512_update ( mbedtls_sha512_context * ctx , const unsigned char * input , size_t ilen )` |

#### `mbedtls/ssl.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\char`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2797) | Get the session-id buffer. `static inline unsigned const char ( * mbedtls_ssl_session_get_id ( const mbedtls_ssl_session * session ) ) [ 32 ]` |

#### `mbedtls/threading.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\mbedtls_threading_free_alt`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/threading.h#L102) | `void mbedtls_threading_free_alt ( void )` |
| [`crypto\mbedtls_threading_set_alt`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/threading.h#L94) | `void mbedtls_threading_set_alt ( void ( * mutex_init ) ( mbedtls_threading_mutex_t * ) , void ( * mutex_free ) ( mbedtls_threading_mutex_t * ) , int ( * mutex_lock ) ( mbedtls_threading_mutex_t * ) , int ( * mutex_unlock ) ( mbedtls_threading_mutex_t * ) )` |

#### `mbedtls/timing.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\mbedtls_timing_get_delay`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/timing.h#L77) | Get the status of delays (Memory helper: number of delays passed.) `int mbedtls_timing_get_delay ( void * data )` |
| [`crypto\mbedtls_timing_get_final_delay`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/timing.h#L87) | Get the final timing delay `uint32_t mbedtls_timing_get_final_delay ( const mbedtls_timing_delay_context * data )` |
| [`crypto\mbedtls_timing_get_timer`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/timing.h#L47) | `unsigned long mbedtls_timing_get_timer ( struct mbedtls_timing_hr_time * val , int reset )` |
| [`crypto\mbedtls_timing_set_delay`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/timing.h#L63) | Set a pair of delays to watch (See mbedtls\_timing\_get\_delay().) `void mbedtls_timing_set_delay ( void * data , uint32_t int_ms , uint32_t fin_ms )` |

#### `mbedtls/version.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\mbedtls_version_check_feature`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/version.h#L70) | Check if support for a feature was compiled into this Mbed TLS binary. `int mbedtls_version_check_feature ( const char * feature )` |
| [`crypto\mbedtls_version_get_number`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/version.h#L32) | Get the version number. `unsigned int mbedtls_version_get_number ( void )` |
| [`crypto\mbedtls_version_get_string`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/version.h#L40) | Get the version string ("x.y.z"). `void mbedtls_version_get_string ( char * string )` |
| [`crypto\mbedtls_version_get_string_full`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/version.h#L51) | Get the full version string ("Mbed TLS x.y.z"). `void mbedtls_version_get_string_full ( char * string )` |

#### `psa/crypto.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\mbedtls_set_key_owner_id`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L166) | Set the owner identifier of a key. `static void mbedtls_set_key_owner_id ( psa_key_attributes_t * attributes , mbedtls_key_owner_id_t owner )` |
| [`crypto\psa_aead_abort`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2846) | Abort an AEAD operation. `psa_status_t psa_aead_abort ( psa_aead_operation_t * operation )` |
| [`crypto\psa_aead_decrypt`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2202) | Process an authenticated decryption operation. `psa_status_t psa_aead_decrypt ( mbedtls_svc_key_id_t key , psa_algorithm_t alg , const uint8_t * nonce , size_t nonce_length , const uint8_t * additional_data , size_t additional_data_length , const uint8_t * ciphertext , size_t ciphertext_length , uint8_t * plaintext , size_t plaintext_size , size_t * plaintext_length )` |
| [`crypto\psa_aead_decrypt_setup`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2386) | Set the key for a multipart authenticated decryption operation. `psa_status_t psa_aead_decrypt_setup ( psa_aead_operation_t * operation , mbedtls_svc_key_id_t key , psa_algorithm_t alg )` |
| [`crypto\psa_aead_encrypt`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2124) | Process an authenticated encryption operation. `psa_status_t psa_aead_encrypt ( mbedtls_svc_key_id_t key , psa_algorithm_t alg , const uint8_t * nonce , size_t nonce_length , const uint8_t * additional_data , size_t additional_data_length , const uint8_t * plaintext , size_t plaintext_length , uint8_t * ciphertext , size_t ciphertext_size , size_t * ciphertext_length )` |
| [`crypto\psa_aead_encrypt_setup`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2320) | Set the key for a multipart authenticated encryption operation. `psa_status_t psa_aead_encrypt_setup ( psa_aead_operation_t * operation , mbedtls_svc_key_id_t key , psa_algorithm_t alg )` |
| [`crypto\psa_aead_finish`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2731) | Finish encrypting a message in an AEAD operation. `psa_status_t psa_aead_finish ( psa_aead_operation_t * operation , uint8_t * ciphertext , size_t ciphertext_size , size_t * ciphertext_length , uint8_t * tag , size_t tag_size , size_t * tag_length )` |
| [`crypto\psa_aead_generate_nonce`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2425) | Generate a random nonce for an authenticated encryption operation. `psa_status_t psa_aead_generate_nonce ( psa_aead_operation_t * operation , uint8_t * nonce , size_t nonce_size , size_t * nonce_length )` |
| [`crypto\psa_aead_operation_init`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2252) | `static psa_aead_operation_t psa_aead_operation_init ( void )` |
| [`crypto\psa_aead_set_lengths`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2512) | Declare the lengths of the message and additional data for AEAD. `psa_status_t psa_aead_set_lengths ( psa_aead_operation_t * operation , size_t ad_length , size_t plaintext_length )` |
| [`crypto\psa_aead_set_nonce`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2465) | Set the nonce for an authenticated encryption or decryption operation. `psa_status_t psa_aead_set_nonce ( psa_aead_operation_t * operation , const uint8_t * nonce , size_t nonce_length )` |
| [`crypto\psa_aead_update`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2645) | `psa_status_t psa_aead_update ( psa_aead_operation_t * operation , const uint8_t * input , size_t input_length , uint8_t * output , size_t output_size , size_t * output_length )` |
| [`crypto\psa_aead_update_ad`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2560) | Pass additional data to an active AEAD operation. `psa_status_t psa_aead_update_ad ( psa_aead_operation_t * operation , const uint8_t * input , size_t input_length )` |
| [`crypto\psa_aead_verify`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2814) | Finish authenticating and decrypting a message in an AEAD operation. `psa_status_t psa_aead_verify ( psa_aead_operation_t * operation , uint8_t * plaintext , size_t plaintext_size , size_t * plaintext_length , const uint8_t * tag , size_t tag_length )` |
| [`crypto\psa_asymmetric_decrypt`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3197) | `psa_status_t psa_asymmetric_decrypt ( mbedtls_svc_key_id_t key , psa_algorithm_t alg , const uint8_t * input , size_t input_length , const uint8_t * salt , size_t salt_length , uint8_t * output , size_t output_size , size_t * output_length )` |
| [`crypto\psa_asymmetric_encrypt`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3126) | Encrypt a short message with a public key. `psa_status_t psa_asymmetric_encrypt ( mbedtls_svc_key_id_t key , psa_algorithm_t alg , const uint8_t * input , size_t input_length , const uint8_t * salt , size_t salt_length , uint8_t * output , size_t output_size , size_t * output_length )` |
| [`crypto\psa_cipher_abort`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2052) | Abort a cipher operation. `psa_status_t psa_cipher_abort ( psa_cipher_operation_t * operation )` |
| [`crypto\psa_cipher_decrypt`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1680) | Decrypt a message using a symmetric cipher. `psa_status_t psa_cipher_decrypt ( mbedtls_svc_key_id_t key , psa_algorithm_t alg , const uint8_t * input , size_t input_length , uint8_t * output , size_t output_size , size_t * output_length )` |
| [`crypto\psa_cipher_decrypt_setup`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1850) | Set the key for a multipart symmetric decryption operation. `psa_status_t psa_cipher_decrypt_setup ( psa_cipher_operation_t * operation , mbedtls_svc_key_id_t key , psa_algorithm_t alg )` |
| [`crypto\psa_cipher_encrypt`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1633) | Encrypt a message using a symmetric cipher. `psa_status_t psa_cipher_encrypt ( mbedtls_svc_key_id_t key , psa_algorithm_t alg , const uint8_t * input , size_t input_length , uint8_t * output , size_t output_size , size_t * output_length )` |
| [`crypto\psa_cipher_encrypt_setup`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1787) | Set the key for a multipart symmetric encryption operation. `psa_status_t psa_cipher_encrypt_setup ( psa_cipher_operation_t * operation , mbedtls_svc_key_id_t key , psa_algorithm_t alg )` |
| [`crypto\psa_cipher_finish`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2022) | Finish encrypting or decrypting a message in a cipher operation. `psa_status_t psa_cipher_finish ( psa_cipher_operation_t * operation , uint8_t * output , size_t output_size , size_t * output_length )` |
| [`crypto\psa_cipher_generate_iv`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1888) | Generate an IV for a symmetric encryption operation. `psa_status_t psa_cipher_generate_iv ( psa_cipher_operation_t * operation , uint8_t * iv , size_t iv_size , size_t * iv_length )` |
| [`crypto\psa_cipher_operation_init`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1726) | `static psa_cipher_operation_t psa_cipher_operation_init ( void )` |
| [`crypto\psa_cipher_set_iv`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1929) | Set the IV for a symmetric encryption or decryption operation. `psa_status_t psa_cipher_set_iv ( psa_cipher_operation_t * operation , const uint8_t * iv , size_t iv_length )` |
| [`crypto\psa_cipher_update`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1970) | Encrypt or decrypt a message fragment in an active cipher operation. `psa_status_t psa_cipher_update ( psa_cipher_operation_t * operation , const uint8_t * input , size_t input_length , uint8_t * output , size_t output_size , size_t * output_length )` |
| [`crypto\psa_copy_key`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L527) | Make a copy of a key. `psa_status_t psa_copy_key ( mbedtls_svc_key_id_t source_key , const psa_key_attributes_t * attributes , mbedtls_svc_key_id_t * target_key )` |
| [`crypto\psa_crypto_init`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L106) | `psa_status_t psa_crypto_init ( void )` |
| [`crypto\psa_destroy_key`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L582) | `psa_status_t psa_destroy_key ( mbedtls_svc_key_id_t key )` |
| [`crypto\psa_export_key`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L756) | Export a key in binary format. `psa_status_t psa_export_key ( mbedtls_svc_key_id_t key , uint8_t * data , size_t data_size , size_t * data_length )` |
| [`crypto\psa_export_public_key`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L831) | Export a public key or the public part of a key pair in binary format. `psa_status_t psa_export_public_key ( mbedtls_svc_key_id_t key , uint8_t * data , size_t data_size , size_t * data_length )` |
| [`crypto\psa_generate_key`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4247) | Generate a key or key pair. `psa_status_t psa_generate_key ( const psa_key_attributes_t * attributes , mbedtls_svc_key_id_t * key )` |
| [`crypto\psa_generate_key_custom`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4300) | Generate a key or key pair using custom production parameters. `psa_status_t psa_generate_key_custom ( const psa_key_attributes_t * attributes , const psa_custom_key_parameters_t * custom , const uint8_t * custom_data , size_t custom_data_length , mbedtls_svc_key_id_t * key )` |
| [`crypto\psa_generate_key_ext`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4357) | `psa_status_t psa_generate_key_ext ( const psa_key_attributes_t * attributes , const psa_key_production_parameters_t * params , size_t params_data_length , mbedtls_svc_key_id_t * key )` |
| [`crypto\psa_generate_random`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4196) | `psa_status_t psa_generate_random ( uint8_t * output , size_t output_size )` |
| [`crypto\psa_get_key_algorithm`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L303) | Retrieve the algorithm policy from key attributes. `static psa_algorithm_t psa_get_key_algorithm ( const psa_key_attributes_t * attributes )` |
| [`crypto\psa_get_key_attributes`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L393) | Retrieve the attributes of a key. `psa_status_t psa_get_key_attributes ( mbedtls_svc_key_id_t key , psa_key_attributes_t * attributes )` |
| [`crypto\psa_get_key_bits`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L363) | Retrieve the key size from key attributes. `static size_t psa_get_key_bits ( const psa_key_attributes_t * attributes )` |
| [`crypto\psa_get_key_id`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L211) | Retrieve the key identifier from key attributes. `static mbedtls_svc_key_id_t psa_get_key_id ( const psa_key_attributes_t * attributes )` |
| [`crypto\psa_get_key_lifetime`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L224) | Retrieve the lifetime from key attributes. `static psa_key_lifetime_t psa_get_key_lifetime ( const psa_key_attributes_t * attributes )` |
| [`crypto\psa_get_key_type`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L351) | Retrieve the key type from key attributes. `static psa_key_type_t psa_get_key_type ( const psa_key_attributes_t * attributes )` |
| [`crypto\psa_get_key_usage_flags`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L256) | Retrieve the usage flags from key attributes. `static psa_key_usage_t psa_get_key_usage_flags ( const psa_key_attributes_t * attributes )` |
| [`crypto\psa_hash_abort`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1146) | Abort a hash operation. `psa_status_t psa_hash_abort ( psa_hash_operation_t * operation )` |
| [`crypto\psa_hash_clone`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1175) | Clone a hash operation. `psa_status_t psa_hash_clone ( const psa_hash_operation_t * source_operation , psa_hash_operation_t * target_operation )` |
| [`crypto\psa_hash_compare`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L910) | Calculate the hash (digest) of a message and compare it with a reference value. `psa_status_t psa_hash_compare ( psa_algorithm_t alg , const uint8_t * input , size_t input_length , const uint8_t * hash , size_t hash_length )` |
| [`crypto\psa_hash_compute`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L875) | Calculate the hash (digest) of a message. `psa_status_t psa_hash_compute ( psa_algorithm_t alg , const uint8_t * input , size_t input_length , uint8_t * hash , size_t hash_size , size_t * hash_length )` |
| [`crypto\psa_hash_finish`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1076) | Finish the calculation of the hash of a message. `psa_status_t psa_hash_finish ( psa_hash_operation_t * operation , uint8_t * hash , size_t hash_size , size_t * hash_length )` |
| [`crypto\psa_hash_operation_init`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L954) | `static psa_hash_operation_t psa_hash_operation_init ( void )` |
| [`crypto\psa_hash_setup`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1004) | Set up a multipart hash operation. `psa_status_t psa_hash_setup ( psa_hash_operation_t * operation , psa_algorithm_t alg )` |
| [`crypto\psa_hash_update`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1030) | Add a message fragment to a multipart hash operation. `psa_status_t psa_hash_update ( psa_hash_operation_t * operation , const uint8_t * input , size_t input_length )` |
| [`crypto\psa_hash_verify`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1117) | Finish the calculation of the hash of a message and compare it with an expected value. `psa_status_t psa_hash_verify ( psa_hash_operation_t * operation , const uint8_t * hash , size_t hash_length )` |
| [`crypto\psa_import_key`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L661) | Import a key in binary format. `psa_status_t psa_import_key ( const psa_key_attributes_t * attributes , const uint8_t * data , size_t data_length , mbedtls_svc_key_id_t * key )` |
| [`crypto\psa_interruptible_get_max_ops`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4526) | Get the maximum number of ops allowed to be executed by an interruptible function in a single call. `uint32_t psa_interruptible_get_max_ops ( void )` |
| [`crypto\psa_interruptible_set_max_ops`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4507) | Set the maximum number of ops allowed to be executed by an interruptible function in a single call. `void psa_interruptible_set_max_ops ( uint32_t max_ops )` |
| [`crypto\psa_key_attributes_init`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L122) | `static psa_key_attributes_t psa_key_attributes_init ( void )` |
| [`crypto\psa_key_derivation_abort`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4105) | Abort a key derivation operation. `psa_status_t psa_key_derivation_abort ( psa_key_derivation_operation_t * operation )` |
| [`crypto\psa_key_derivation_get_capacity`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3336) | Retrieve the current capacity of a key derivation operation. `psa_status_t psa_key_derivation_get_capacity ( const psa_key_derivation_operation_t * operation , size_t * capacity )` |
| [`crypto\psa_key_derivation_input_bytes`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3417) | Provide an input for key derivation or key agreement. `psa_status_t psa_key_derivation_input_bytes ( psa_key_derivation_operation_t * operation , psa_key_derivation_step_t step , const uint8_t * data , size_t data_length )` |
| [`crypto\psa_key_derivation_input_integer`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3460) | Provide a numeric input for key derivation or key agreement. `psa_status_t psa_key_derivation_input_integer ( psa_key_derivation_operation_t * operation , psa_key_derivation_step_t step , uint64_t value )` |
| [`crypto\psa_key_derivation_input_key`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3528) | Provide an input for key derivation in the form of a key. `psa_status_t psa_key_derivation_input_key ( psa_key_derivation_operation_t * operation , psa_key_derivation_step_t step , mbedtls_svc_key_id_t key )` |
| [`crypto\psa_key_derivation_key_agreement`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3596) | `psa_status_t psa_key_derivation_key_agreement ( psa_key_derivation_operation_t * operation , psa_key_derivation_step_t step , mbedtls_svc_key_id_t private_key , const uint8_t * peer_key , size_t peer_key_length )` |
| [`crypto\psa_key_derivation_operation_init`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3252) | `static psa_key_derivation_operation_t psa_key_derivation_operation_init ( void )` |
| [`crypto\psa_key_derivation_output_bytes`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3643) | Read some data from a key derivation operation. `psa_status_t psa_key_derivation_output_bytes ( psa_key_derivation_operation_t * operation , uint8_t * output , size_t output_length )` |
| [`crypto\psa_key_derivation_output_key`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3798) | Derive a key from an ongoing key derivation operation. `psa_status_t psa_key_derivation_output_key ( const psa_key_attributes_t * attributes , psa_key_derivation_operation_t * operation , mbedtls_svc_key_id_t * key )` |
| [`crypto\psa_key_derivation_output_key_custom`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3870) | Derive a key from an ongoing key derivation operation with custom production parameters. `psa_status_t psa_key_derivation_output_key_custom ( const psa_key_attributes_t * attributes , psa_key_derivation_operation_t * operation , const psa_custom_key_parameters_t * custom , const uint8_t * custom_data , size_t custom_data_length , mbedtls_svc_key_id_t * key )` |
| [`crypto\psa_key_derivation_output_key_ext`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3952) | `psa_status_t psa_key_derivation_output_key_ext ( const psa_key_attributes_t * attributes , psa_key_derivation_operation_t * operation , const psa_key_production_parameters_t * params , size_t params_data_length , mbedtls_svc_key_id_t * key )` |
| [`crypto\psa_key_derivation_set_capacity`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3364) | Set the maximum capacity of a key derivation operation. `psa_status_t psa_key_derivation_set_capacity ( psa_key_derivation_operation_t * operation , size_t capacity )` |
| [`crypto\psa_key_derivation_setup`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3313) | Set up a key derivation operation. `psa_status_t psa_key_derivation_setup ( psa_key_derivation_operation_t * operation , psa_algorithm_t alg )` |
| [`crypto\psa_key_derivation_verify_bytes`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4013) | Compare output data from a key derivation operation to an expected value. `psa_status_t psa_key_derivation_verify_bytes ( psa_key_derivation_operation_t * operation , const uint8_t * expected , size_t expected_length )` |
| [`crypto\psa_key_derivation_verify_key`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4078) | Compare output data from a key derivation operation to an expected value stored in a key object. `psa_status_t psa_key_derivation_verify_key ( psa_key_derivation_operation_t * operation , psa_key_id_t expected )` |
| [`crypto\psa_mac_abort`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1586) | Abort a MAC operation. `psa_status_t psa_mac_abort ( psa_mac_operation_t * operation )` |
| [`crypto\psa_mac_compute`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1226) | Calculate the MAC (message authentication code) of a message. `psa_status_t psa_mac_compute ( mbedtls_svc_key_id_t key , psa_algorithm_t alg , const uint8_t * input , size_t input_length , uint8_t * mac , size_t mac_size , size_t * mac_length )` |
| [`crypto\psa_mac_operation_init`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1313) | `static psa_mac_operation_t psa_mac_operation_init ( void )` |
| [`crypto\psa_mac_sign_finish`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1514) | Finish the calculation of the MAC of a message. `psa_status_t psa_mac_sign_finish ( psa_mac_operation_t * operation , uint8_t * mac , size_t mac_size , size_t * mac_length )` |
| [`crypto\psa_mac_sign_setup`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1373) | Set up a multipart MAC calculation operation. `psa_status_t psa_mac_sign_setup ( psa_mac_operation_t * operation , mbedtls_svc_key_id_t key , psa_algorithm_t alg )` |
| [`crypto\psa_mac_update`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1465) | Add a message fragment to a multipart MAC operation. `psa_status_t psa_mac_update ( psa_mac_operation_t * operation , const uint8_t * input , size_t input_length )` |
| [`crypto\psa_mac_verify`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1267) | Calculate the MAC of a message and compare it with a reference value. `psa_status_t psa_mac_verify ( mbedtls_svc_key_id_t key , psa_algorithm_t alg , const uint8_t * input , size_t input_length , const uint8_t * mac , size_t mac_length )` |
| [`crypto\psa_mac_verify_finish`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1557) | Finish the calculation of the MAC of a message and compare it with an expected value. `psa_status_t psa_mac_verify_finish ( psa_mac_operation_t * operation , const uint8_t * mac , size_t mac_length )` |
| [`crypto\psa_mac_verify_setup`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1435) | Set up a multipart MAC verification operation. `psa_status_t psa_mac_verify_setup ( psa_mac_operation_t * operation , mbedtls_svc_key_id_t key , psa_algorithm_t alg )` |
| [`crypto\psa_purge_key`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L437) | Remove non-essential copies of key material from memory. `psa_status_t psa_purge_key ( mbedtls_svc_key_id_t key )` |
| [`crypto\psa_raw_key_agreement`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4158) | `psa_status_t psa_raw_key_agreement ( psa_algorithm_t alg , mbedtls_svc_key_id_t private_key , const uint8_t * peer_key , size_t peer_key_length , uint8_t * output , size_t output_size , size_t * output_length )` |
| [`crypto\psa_reset_key_attributes`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L408) | Reset a key attribute structure to a freshly initialized state. `void psa_reset_key_attributes ( psa_key_attributes_t * attributes )` |
| [`crypto\psa_set_key_algorithm`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L289) | Declare the permitted algorithm policy for a key. `static void psa_set_key_algorithm ( psa_key_attributes_t * attributes , psa_algorithm_t alg )` |
| [`crypto\psa_set_key_bits`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L338) | Declare the size of a key. `static void psa_set_key_bits ( psa_key_attributes_t * attributes , size_t bits )` |
| [`crypto\psa_set_key_id`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L148) | Declare a key as persistent and set its key identifier. `static void psa_set_key_id ( psa_key_attributes_t * attributes , mbedtls_svc_key_id_t key )` |
| [`crypto\psa_set_key_lifetime`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L196) | Set the location of a persistent key. `static void psa_set_key_lifetime ( psa_key_attributes_t * attributes , psa_key_lifetime_t lifetime )` |
| [`crypto\psa_set_key_type`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L320) | Declare the type of a key. `static void psa_set_key_type ( psa_key_attributes_t * attributes , psa_key_type_t type )` |
| [`crypto\psa_set_key_usage_flags`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L243) | Declare usage flags for a key. `static void psa_set_key_usage_flags ( psa_key_attributes_t * attributes , psa_key_usage_t usage_flags )` |
| [`crypto\psa_sign_hash`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3017) | `psa_status_t psa_sign_hash ( mbedtls_svc_key_id_t key , psa_algorithm_t alg , const uint8_t * hash , size_t hash_length , uint8_t * signature , size_t signature_size , size_t * signature_length )` |
| [`crypto\psa_sign_hash_abort`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4790) | Abort a sign hash operation. `psa_status_t psa_sign_hash_abort ( psa_sign_hash_interruptible_operation_t * operation )` |
| [`crypto\psa_sign_hash_complete`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4748) | `psa_status_t psa_sign_hash_complete ( psa_sign_hash_interruptible_operation_t * operation , uint8_t * signature , size_t signature_size , size_t * signature_length )` |
| [`crypto\psa_sign_hash_get_num_ops`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4554) | Get the number of ops that a hash signing operation has taken so far. `uint32_t psa_sign_hash_get_num_ops ( const psa_sign_hash_interruptible_operation_t * operation )` |
| [`crypto\psa_sign_hash_start`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4655) | `psa_status_t psa_sign_hash_start ( psa_sign_hash_interruptible_operation_t * operation , mbedtls_svc_key_id_t key , psa_algorithm_t alg , const uint8_t * hash , size_t hash_length )` |
| [`crypto\psa_sign_message`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2912) | `psa_status_t psa_sign_message ( mbedtls_svc_key_id_t key , psa_algorithm_t alg , const uint8_t * input , size_t input_length , uint8_t * signature , size_t signature_size , size_t * signature_length )` |
| [`crypto\psa_verify_hash`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3068) | Verify the signature of a hash or short message using a public key. `psa_status_t psa_verify_hash ( mbedtls_svc_key_id_t key , psa_algorithm_t alg , const uint8_t * hash , size_t hash_length , const uint8_t * signature , size_t signature_length )` |
| [`crypto\psa_verify_hash_abort`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4984) | Abort a verify hash operation. `psa_status_t psa_verify_hash_abort ( psa_verify_hash_interruptible_operation_t * operation )` |
| [`crypto\psa_verify_hash_complete`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4944) | `psa_status_t psa_verify_hash_complete ( psa_verify_hash_interruptible_operation_t * operation )` |
| [`crypto\psa_verify_hash_get_num_ops`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4581) | Get the number of ops that a hash verification operation has taken so far. `uint32_t psa_verify_hash_get_num_ops ( const psa_verify_hash_interruptible_operation_t * operation )` |
| [`crypto\psa_verify_hash_start`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4867) | Start reading and verifying a hash or short message, in an interruptible manner. `psa_status_t psa_verify_hash_start ( psa_verify_hash_interruptible_operation_t * operation , mbedtls_svc_key_id_t key , psa_algorithm_t alg , const uint8_t * hash , size_t hash_length , const uint8_t * signature , size_t signature_length )` |
| [`crypto\psa_verify_message`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2964) | Verify the signature of a message with a public key, using a hash-and-sign verification algorithm. `psa_status_t psa_verify_message ( mbedtls_svc_key_id_t key , psa_algorithm_t alg , const uint8_t * input , size_t input_length , const uint8_t * signature , size_t signature_length )` |

#### `psa/crypto_compat.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\psa_close_key`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_compat.h#L147) | Close a key handle. `psa_status_t psa_close_key ( psa_key_handle_t handle )` |
| [`crypto\psa_get_key_domain_parameters`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_compat.h#L206) | `static inline psa_status_t MBEDTLS_DEPRECATED psa_get_key_domain_parameters ( const psa_key_attributes_t * attributes , uint8_t * data , size_t data_size , size_t * data_length )` |
| [`crypto\psa_key_handle_is_null`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_compat.h#L41) | Check whether a handle is null. `static inline int psa_key_handle_is_null ( psa_key_handle_t handle )` |
| [`crypto\psa_open_key`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_compat.h#L106) | Open a handle to an existing persistent key. `psa_status_t psa_open_key ( mbedtls_svc_key_id_t key , psa_key_handle_t * handle )` |
| [`crypto\psa_set_key_domain_parameters`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_compat.h#L180) | `static inline psa_status_t MBEDTLS_DEPRECATED psa_set_key_domain_parameters ( psa_key_attributes_t * attributes , psa_key_type_t type , const uint8_t * data , size_t data_length )` |

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
