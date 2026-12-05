# Целые произвольной точности

[Все группы операторов](../operators.ru.md)

Группа: `number\bigint`.

## Библиотеки

- [libtommath](#library-base-libtommath)
- [imath](#library-numeric-extra-imath)

<a id="library-base-libtommath"></a>
## libtommath

Знаковые целые произвольной точности с явной инициализацией и освобождением. Буферы преобразования и объекты результатов принадлежат вызывающему.

[Справка библиотеки](../../docs/core_catalog/bindings/base_libtommath.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/base_libtommath.lm3) · [Каталог операций](../../docs/core_catalog/catalog/base_libtommath.lmx)

### Пример

Чтение рекомендуемого числа проверок Миллера — Рабина для 2048-битного числа.

```lmx
Examples:
    usage:
        int: size 2048
        return: int
        run:
            return: C99Direct_capi_b86a2b9115a978ef\invoke(size := size)
```

В проверке примера ожидается: `6`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/base_libtommath.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`number\bigint\mp_2expt`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L418) | `mp_err mp_2expt ( mp_int * a , int b ) MP_WUR` |
| [`number\bigint\mp_abs`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L475) | `mp_err mp_abs ( const mp_int * a , mp_int * b ) MP_WUR` |
| [`number\bigint\mp_add`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L484) | `mp_err mp_add ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR` |
| [`number\bigint\mp_add_d`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L513) | `mp_err mp_add_d ( const mp_int * a , mp_digit b , mp_int * c ) MP_WUR` |
| [`number\bigint\mp_addmod`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L530) | `mp_err mp_addmod ( const mp_int * a , const mp_int * b , const mp_int * c , mp_int * d ) MP_WUR` |
| [`number\bigint\mp_and`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L460) | `mp_err mp_and ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR` |
| [`number\bigint\mp_clamp`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L370) | `void mp_clamp ( mp_int * a )` |
| [`number\bigint\mp_clear`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L271) | `void mp_clear ( mp_int * a )` |
| [`number\bigint\mp_clear_multi`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L277) | `void mp_clear_multi ( mp_int * mp , ... ) MP_NULL_TERMINATED` |
| [`number\bigint\mp_cmp`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L478) | `mp_ord mp_cmp ( const mp_int * a , const mp_int * b ) MP_WUR` |
| [`number\bigint\mp_cmp_d`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L510) | `mp_ord mp_cmp_d ( const mp_int * a , mp_digit b ) MP_WUR` |
| [`number\bigint\mp_cmp_mag`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L481) | `mp_ord mp_cmp_mag ( const mp_int * a , const mp_int * b ) MP_WUR` |
| [`number\bigint\mp_cnt_lsb`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L421) | `int mp_cnt_lsb ( const mp_int * a ) MP_WUR` |
| [`number\bigint\mp_complement`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L463) | `mp_err mp_complement ( const mp_int * a , mp_int * b ) MP_WUR` |
| [`number\bigint\mp_copy`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L364) | `mp_err mp_copy ( const mp_int * a , mp_int * b ) MP_WUR` |
| [`number\bigint\mp_count_bits`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L731) | `int mp_count_bits ( const mp_int * a ) MP_WUR` |
| [`number\bigint\mp_decr`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L505) | `mp_err mp_decr ( mp_int * a ) MP_WUR` |
| [`number\bigint\mp_div`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L496) | `mp_err mp_div ( const mp_int * a , const mp_int * b , mp_int * c , mp_int * d ) MP_WUR` |
| [`number\bigint\mp_div_2`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L403) | `mp_err mp_div_2 ( const mp_int * a , mp_int * b ) MP_WUR` |
| [`number\bigint\mp_div_2d`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L400) | `mp_err mp_div_2d ( const mp_int * a , int b , mp_int * c , mp_int * d ) MP_WUR` |
| [`number\bigint\mp_div_3`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L406) | `MP_DEPRECATED ( mp_div_d ) mp_err mp_div_3 ( const mp_int * a , mp_int * c , mp_digit * d ) MP_WUR` |
| [`number\bigint\mp_div_d`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L522) | `mp_err mp_div_d ( const mp_int * a , mp_digit b , mp_int * c , mp_digit * d ) MP_WUR` |
| [`number\bigint\mp_dr_is_modulus`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L609) | `mp_bool mp_dr_is_modulus ( const mp_int * a ) MP_WUR` |
| [`number\bigint\mp_dr_reduce`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L615) | `mp_err mp_dr_reduce ( mp_int * x , const mp_int * n , mp_digit k ) MP_WUR` |
| [`number\bigint\mp_dr_setup`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L612) | `void mp_dr_setup ( const mp_int * a , mp_digit * d )` |
| [`number\bigint\mp_error_to_string`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L264) | `const char * mp_error_to_string ( mp_err code ) MP_WUR` |
| [`number\bigint\mp_exch`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L280) | `void mp_exch ( mp_int * a , mp_int * b )` |
| [`number\bigint\mp_export`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L374) | `MP_DEPRECATED ( mp_pack ) mp_err mp_export ( void * rop , size_t * countp , int order , size_t size , int endian , size_t nails , const mp_int * op ) MP_WUR` |
| [`number\bigint\mp_expt_d`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L560) | `MP_DEPRECATED ( mp_expt_n ) mp_err mp_expt_d ( const mp_int * a , mp_digit b , mp_int * c ) MP_WUR` |
| [`number\bigint\mp_expt_d_ex`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L561) | `MP_DEPRECATED ( mp_expt_n ) mp_err mp_expt_d_ex ( const mp_int * a , mp_digit b , mp_int * c , int fast ) MP_WUR` |
| [`number\bigint\mp_expt_n`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L558) | `mp_err mp_expt_n ( const mp_int * a , int b , mp_int * c ) MP_WUR` |
| [`number\bigint\mp_expt_u32`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L559) | `MP_DEPRECATED ( mp_expt_n ) mp_err mp_expt_u32 ( const mp_int * a , uint32_t b , mp_int * c ) MP_WUR` |
| [`number\bigint\mp_exptmod`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L636) | `mp_err mp_exptmod ( const mp_int * G , const mp_int * X , const mp_int * P , mp_int * Y ) MP_WUR` |
| [`number\bigint\mp_exteuclid`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L548) | `mp_err mp_exteuclid ( const mp_int * a , const mp_int * b , mp_int * U1 , mp_int * U2 , mp_int * U3 ) MP_WUR` |
| [`number\bigint\mp_fread`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L759) | `mp_err mp_fread ( mp_int * a , int radix , FILE * stream ) MP_WUR` |
| [`number\bigint\mp_from_sbin`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L749) | `mp_err mp_from_sbin ( mp_int * a , const unsigned char * buf , size_t size ) MP_WUR` |
| [`number\bigint\mp_from_ubin`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L745) | `mp_err mp_from_ubin ( mp_int * a , const unsigned char * buf , size_t size ) MP_WUR` |
| [`number\bigint\mp_fwrite`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L760) | `mp_err mp_fwrite ( const mp_int * a , int radix , FILE * stream ) MP_WUR` |
| [`number\bigint\mp_gcd`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L545) | `mp_err mp_gcd ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR` |
| [`number\bigint\mp_get_bit`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L448) | `MP_DEPRECATED ( s_mp_get_bit ) int mp_get_bit ( const mp_int * a , int b ) MP_WUR` |
| [`number\bigint\mp_get_double`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L301) | `double mp_get_double ( const mp_int * a ) MP_WUR` |
| [`number\bigint\mp_get_i32`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L305) | `int32_t mp_get_i32 ( const mp_int * a ) MP_WUR` |
| [`number\bigint\mp_get_i64`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L315) | `int64_t mp_get_i64 ( const mp_int * a ) MP_WUR` |
| [`number\bigint\mp_get_int`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L355) | `MP_DEPRECATED ( mp_get_mag_u32 / mp_get_u32 ) unsigned long mp_get_int ( const mp_int * a ) MP_WUR` |
| [`number\bigint\mp_get_l`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L331) | `long mp_get_l ( const mp_int * a ) MP_WUR` |
| [`number\bigint\mp_get_ll`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L341) | `MP_DEPRECATED ( mp_get_i64 ) long long mp_get_ll ( const mp_int * a ) MP_WUR` |
| [`number\bigint\mp_get_long`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L356) | `MP_DEPRECATED ( mp_get_mag_ul / mp_get_ul ) unsigned long mp_get_long ( const mp_int * a ) MP_WUR` |
| [`number\bigint\mp_get_long_long`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L357) | `MP_DEPRECATED ( mp_get_mag_u64 / mp_get_u64 ) unsigned long long mp_get_long_long ( const mp_int * a ) MP_WUR` |
| [`number\bigint\mp_get_mag_u32`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L325) | `uint32_t mp_get_mag_u32 ( const mp_int * a ) MP_WUR` |
| [`number\bigint\mp_get_mag_u64`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L326) | `uint64_t mp_get_mag_u64 ( const mp_int * a ) MP_WUR` |
| [`number\bigint\mp_get_mag_ul`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L327) | `unsigned long mp_get_mag_ul ( const mp_int * a ) MP_WUR` |
| [`number\bigint\mp_get_mag_ull`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L328) | `MP_DEPRECATED ( mp_get_mag_u64 ) unsigned long long mp_get_mag_ull ( const mp_int * a ) MP_WUR` |
| [`number\bigint\mp_grow`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L286) | `mp_err mp_grow ( mp_int * a , int size ) MP_WUR` |
| [`number\bigint\mp_import`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L378) | `MP_DEPRECATED ( mp_unpack ) mp_err mp_import ( mp_int * rop , size_t count , int order , size_t size , int endian , size_t nails , const void * op ) MP_WUR` |
| [`number\bigint\mp_incr`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L502) | `mp_err mp_incr ( mp_int * a ) MP_WUR` |
| [`number\bigint\mp_init`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L268) | `mp_err mp_init ( mp_int * a ) MP_WUR` |
| [`number\bigint\mp_init_copy`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L367) | `mp_err mp_init_copy ( mp_int * a , const mp_int * b ) MP_WUR` |
| [`number\bigint\mp_init_i32`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L307) | `mp_err mp_init_i32 ( mp_int * a , int32_t b ) MP_WUR` |
| [`number\bigint\mp_init_i64`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L317) | `mp_err mp_init_i64 ( mp_int * a , int64_t b ) MP_WUR` |
| [`number\bigint\mp_init_l`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L333) | `mp_err mp_init_l ( mp_int * a , long b ) MP_WUR` |
| [`number\bigint\mp_init_ll`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L343) | `MP_DEPRECATED ( mp_init_i64 ) mp_err mp_init_ll ( mp_int * a , long long b ) MP_WUR` |
| [`number\bigint\mp_init_multi`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L274) | `mp_err mp_init_multi ( mp_int * mp , ... ) MP_NULL_TERMINATED MP_WUR` |
| [`number\bigint\mp_init_set`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L352) | `mp_err mp_init_set ( mp_int * a , mp_digit b ) MP_WUR` |
| [`number\bigint\mp_init_set_int`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L361) | `MP_DEPRECATED ( mp_init_ul ) mp_err mp_init_set_int ( mp_int * a , unsigned long b ) MP_WUR` |
| [`number\bigint\mp_init_size`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L289) | `mp_err mp_init_size ( mp_int * a , int size ) MP_WUR` |
| [`number\bigint\mp_init_u32`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L312) | `mp_err mp_init_u32 ( mp_int * a , uint32_t b ) MP_WUR` |
| [`number\bigint\mp_init_u64`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L322) | `mp_err mp_init_u64 ( mp_int * a , uint64_t b ) MP_WUR` |
| [`number\bigint\mp_init_ul`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L338) | `mp_err mp_init_ul ( mp_int * a , unsigned long b ) MP_WUR` |
| [`number\bigint\mp_init_ull`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L348) | `MP_DEPRECATED ( mp_init_u64 ) mp_err mp_init_ull ( mp_int * a , unsigned long long b ) MP_WUR` |
| [`number\bigint\mp_invmod`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L542) | `mp_err mp_invmod ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR` |
| [`number\bigint\mp_is_square`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L579) | `mp_err mp_is_square ( const mp_int * arg , mp_bool * ret ) MP_WUR` |
| [`number\bigint\mp_iseven`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L293) | `mp_bool mp_iseven ( const mp_int * a ) MP_WUR` |
| [`number\bigint\mp_isodd`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L294) | `mp_bool mp_isodd ( const mp_int * a ) MP_WUR` |
| [`number\bigint\mp_jacobi`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L582) | `MP_DEPRECATED ( mp_kronecker ) mp_err mp_jacobi ( const mp_int * a , const mp_int * n , int * c ) MP_WUR` |
| [`number\bigint\mp_kronecker`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L585) | `mp_err mp_kronecker ( const mp_int * a , const mp_int * p , int * c ) MP_WUR` |
| [`number\bigint\mp_lcm`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L551) | `mp_err mp_lcm ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR` |
| [`number\bigint\mp_log_n`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L554) | `mp_err mp_log_n ( const mp_int * a , int base , int * c ) MP_WUR` |
| [`number\bigint\mp_log_u32`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L555) | `MP_DEPRECATED ( mp_log_n ) mp_err mp_log_u32 ( const mp_int * a , uint32_t base , uint32_t * c ) MP_WUR` |
| [`number\bigint\mp_lshd`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L397) | `mp_err mp_lshd ( mp_int * a , int b ) MP_WUR` |
| [`number\bigint\mp_mod`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L499) | `mp_err mp_mod ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR` |
| [`number\bigint\mp_mod_2d`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L415) | `mp_err mp_mod_2d ( const mp_int * a , int b , mp_int * c ) MP_WUR` |
| [`number\bigint\mp_mod_d`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L525) | `mp_err mp_mod_d ( const mp_int * a , mp_digit b , mp_digit * c ) MP_WUR` |
| [`number\bigint\mp_montgomery_calc_normalization`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L603) | `mp_err mp_montgomery_calc_normalization ( mp_int * a , const mp_int * b ) MP_WUR` |
| [`number\bigint\mp_montgomery_reduce`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L606) | `mp_err mp_montgomery_reduce ( mp_int * x , const mp_int * n , mp_digit rho ) MP_WUR` |
| [`number\bigint\mp_montgomery_setup`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L598) | `mp_err mp_montgomery_setup ( const mp_int * n , mp_digit * rho ) MP_WUR` |
| [`number\bigint\mp_mul`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L490) | `mp_err mp_mul ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR` |
| [`number\bigint\mp_mul_2`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L412) | `mp_err mp_mul_2 ( const mp_int * a , mp_int * b ) MP_WUR` |
| [`number\bigint\mp_mul_2d`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L409) | `mp_err mp_mul_2d ( const mp_int * a , int b , mp_int * c ) MP_WUR` |
| [`number\bigint\mp_mul_d`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L519) | `mp_err mp_mul_d ( const mp_int * a , mp_digit b , mp_int * c ) MP_WUR` |
| [`number\bigint\mp_mulmod`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L536) | `mp_err mp_mulmod ( const mp_int * a , const mp_int * b , const mp_int * c , mp_int * d ) MP_WUR` |
| [`number\bigint\mp_n_root`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L569) | `MP_DEPRECATED ( mp_root_n ) mp_err mp_n_root ( const mp_int * a , mp_digit b , mp_int * c ) MP_WUR` |
| [`number\bigint\mp_n_root_ex`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L570) | `MP_DEPRECATED ( mp_root_n ) mp_err mp_n_root_ex ( const mp_int * a , mp_digit b , mp_int * c , int fast ) MP_WUR` |
| [`number\bigint\mp_neg`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L472) | `mp_err mp_neg ( const mp_int * a , mp_int * b ) MP_WUR` |
| [`number\bigint\mp_or`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L456) | `mp_err mp_or ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR` |
| [`number\bigint\mp_pack`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L388) | `mp_err mp_pack ( void * rop , size_t maxcount , size_t * written , mp_order order , size_t size , mp_endian endian , size_t nails , const mp_int * op ) MP_WUR` |
| [`number\bigint\mp_pack_count`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L387) | `size_t mp_pack_count ( const mp_int * a , size_t nails , size_t size ) MP_WUR` |
| [`number\bigint\mp_prime_fermat`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L657) | `mp_err mp_prime_fermat ( const mp_int * a , const mp_int * b , mp_bool * result ) MP_WUR` |
| [`number\bigint\mp_prime_frobenius_underwood`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L677) | `mp_err mp_prime_frobenius_underwood ( const mp_int * N , mp_bool * result ) MP_WUR` |
| [`number\bigint\mp_prime_is_divisible`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L652) | `MP_DEPRECATED ( mp_prime_is_prime ) mp_err mp_prime_is_divisible ( const mp_int * a , mp_bool * result ) MP_WUR` |
| [`number\bigint\mp_prime_is_prime`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L693) | `mp_err mp_prime_is_prime ( const mp_int * a , int t , mp_bool * result ) MP_WUR` |
| [`number\bigint\mp_prime_miller_rabin`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L662) | `mp_err mp_prime_miller_rabin ( const mp_int * a , const mp_int * b , mp_bool * result ) MP_WUR` |
| [`number\bigint\mp_prime_next_prime`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L700) | `mp_err mp_prime_next_prime ( mp_int * a , int t , int bbs_style ) MP_WUR` |
| [`number\bigint\mp_prime_rabin_miller_trials`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L667) | `int mp_prime_rabin_miller_trials ( int size ) MP_WUR` |
| [`number\bigint\mp_prime_rand`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L728) | `mp_err mp_prime_rand ( mp_int * a , int t , int size , int flags ) MP_WUR` |
| [`number\bigint\mp_prime_random_ex`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L726) | `MP_DEPRECATED ( mp_prime_rand ) mp_err mp_prime_random_ex ( mp_int * a , int t , int size , int flags , private_mp_prime_callback cb , void * dat ) MP_WUR` |
| [`number\bigint\mp_prime_strong_lucas_selfridge`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L672) | `mp_err mp_prime_strong_lucas_selfridge ( const mp_int * a , mp_bool * result ) MP_WUR` |
| [`number\bigint\mp_radix_size`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L756) | `mp_err mp_radix_size ( const mp_int * a , int radix , int * size ) MP_WUR` |
| [`number\bigint\mp_rand`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L426) | `mp_err mp_rand ( mp_int * a , int digits ) MP_WUR` |
| [`number\bigint\mp_rand_digit`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L428) | `MP_DEPRECATED ( mp_rand ) mp_err mp_rand_digit ( mp_digit * r ) MP_WUR` |
| [`number\bigint\mp_rand_source`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L430) | `void mp_rand_source ( mp_err ( * source ) ( void * out , size_t size ) )` |
| [`number\bigint\mp_read_radix`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L752) | `mp_err mp_read_radix ( mp_int * a , const char * str , int radix ) MP_WUR` |
| [`number\bigint\mp_read_signed_bin`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L740) | `MP_DEPRECATED ( mp_from_sbin ) mp_err mp_read_signed_bin ( mp_int * a , const unsigned char * b , int c ) MP_WUR` |
| [`number\bigint\mp_read_unsigned_bin`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L735) | `MP_DEPRECATED ( mp_from_ubin ) mp_err mp_read_unsigned_bin ( mp_int * a , const unsigned char * b , int c ) MP_WUR` |
| [`number\bigint\mp_reduce`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L595) | `mp_err mp_reduce ( mp_int * x , const mp_int * m , const mp_int * mu ) MP_WUR` |
| [`number\bigint\mp_reduce_2k`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L624) | `mp_err mp_reduce_2k ( mp_int * a , const mp_int * n , mp_digit d ) MP_WUR` |
| [`number\bigint\mp_reduce_2k_l`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L633) | `mp_err mp_reduce_2k_l ( mp_int * a , const mp_int * n , const mp_int * d ) MP_WUR` |
| [`number\bigint\mp_reduce_2k_setup`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L621) | `mp_err mp_reduce_2k_setup ( const mp_int * a , mp_digit * d ) MP_WUR` |
| [`number\bigint\mp_reduce_2k_setup_l`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L630) | `mp_err mp_reduce_2k_setup_l ( const mp_int * a , mp_int * d ) MP_WUR` |
| [`number\bigint\mp_reduce_is_2k`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L618) | `mp_bool mp_reduce_is_2k ( const mp_int * a ) MP_WUR` |
| [`number\bigint\mp_reduce_is_2k_l`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L627) | `mp_bool mp_reduce_is_2k_l ( const mp_int * a ) MP_WUR` |
| [`number\bigint\mp_reduce_setup`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L588) | `mp_err mp_reduce_setup ( mp_int * a , const mp_int * b ) MP_WUR` |
| [`number\bigint\mp_root_n`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L567) | `mp_err mp_root_n ( const mp_int * a , int b , mp_int * c ) MP_WUR` |
| [`number\bigint\mp_root_u32`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L568) | `MP_DEPRECATED ( mp_root_n ) mp_err mp_root_u32 ( const mp_int * a , uint32_t b , mp_int * c ) MP_WUR` |
| [`number\bigint\mp_rshd`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L394) | `void mp_rshd ( mp_int * a , int b )` |
| [`number\bigint\mp_sbin_size`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L748) | `size_t mp_sbin_size ( const mp_int * a ) MP_WUR` |
| [`number\bigint\mp_set`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L351) | `void mp_set ( mp_int * a , mp_digit b )` |
| [`number\bigint\mp_set_double`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L302) | `mp_err mp_set_double ( mp_int * a , double b ) MP_WUR` |
| [`number\bigint\mp_set_i32`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L306) | `void mp_set_i32 ( mp_int * a , int32_t b )` |
| [`number\bigint\mp_set_i64`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L316) | `void mp_set_i64 ( mp_int * a , int64_t b )` |
| [`number\bigint\mp_set_int`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L358) | `MP_DEPRECATED ( mp_set_ul ) mp_err mp_set_int ( mp_int * a , unsigned long b )` |
| [`number\bigint\mp_set_l`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L332) | `void mp_set_l ( mp_int * a , long b )` |
| [`number\bigint\mp_set_ll`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L342) | `MP_DEPRECATED ( mp_set_i64 ) void mp_set_ll ( mp_int * a , long long b )` |
| [`number\bigint\mp_set_long`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L359) | `MP_DEPRECATED ( mp_set_ul ) mp_err mp_set_long ( mp_int * a , unsigned long b )` |
| [`number\bigint\mp_set_long_long`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L360) | `MP_DEPRECATED ( mp_set_ull ) mp_err mp_set_long_long ( mp_int * a , unsigned long long b )` |
| [`number\bigint\mp_set_u32`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L311) | `void mp_set_u32 ( mp_int * a , uint32_t b )` |
| [`number\bigint\mp_set_u64`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L321) | `void mp_set_u64 ( mp_int * a , uint64_t b )` |
| [`number\bigint\mp_set_ul`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L337) | `void mp_set_ul ( mp_int * a , unsigned long b )` |
| [`number\bigint\mp_set_ull`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L347) | `MP_DEPRECATED ( mp_set_u64 ) void mp_set_ull ( mp_int * a , unsigned long long b )` |
| [`number\bigint\mp_shrink`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L283) | `mp_err mp_shrink ( mp_int * a ) MP_WUR` |
| [`number\bigint\mp_signed_bin_size`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L739) | `MP_DEPRECATED ( mp_sbin_size ) int mp_signed_bin_size ( const mp_int * a ) MP_WUR` |
| [`number\bigint\mp_signed_rsh`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L467) | `mp_err mp_signed_rsh ( const mp_int * a , int b , mp_int * c ) MP_WUR` |
| [`number\bigint\mp_sqr`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L493) | `mp_err mp_sqr ( const mp_int * a , mp_int * b ) MP_WUR` |
| [`number\bigint\mp_sqrmod`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L539) | `mp_err mp_sqrmod ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR` |
| [`number\bigint\mp_sqrt`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L573) | `mp_err mp_sqrt ( const mp_int * arg , mp_int * ret ) MP_WUR` |
| [`number\bigint\mp_sqrtmod_prime`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L576) | `mp_err mp_sqrtmod_prime ( const mp_int * n , const mp_int * prime , mp_int * ret ) MP_WUR` |
| [`number\bigint\mp_sub`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L487) | `mp_err mp_sub ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR` |
| [`number\bigint\mp_sub_d`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L516) | `mp_err mp_sub_d ( const mp_int * a , mp_digit b , mp_int * c ) MP_WUR` |
| [`number\bigint\mp_submod`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L533) | `mp_err mp_submod ( const mp_int * a , const mp_int * b , const mp_int * c , mp_int * d ) MP_WUR` |
| [`number\bigint\mp_tc_and`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L459) | `MP_DEPRECATED ( mp_and ) mp_err mp_tc_and ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR` |
| [`number\bigint\mp_tc_div_2d`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L466) | `MP_DEPRECATED ( mp_signed_rsh ) mp_err mp_tc_div_2d ( const mp_int * a , int b , mp_int * c ) MP_WUR` |
| [`number\bigint\mp_tc_or`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L455) | `MP_DEPRECATED ( mp_or ) mp_err mp_tc_or ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR` |
| [`number\bigint\mp_tc_xor`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L451) | `MP_DEPRECATED ( mp_xor ) mp_err mp_tc_xor ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR` |
| [`number\bigint\mp_to_radix`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L755) | `mp_err mp_to_radix ( const mp_int * a , char * str , size_t maxlen , size_t * written , int radix ) MP_WUR` |
| [`number\bigint\mp_to_sbin`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L750) | `mp_err mp_to_sbin ( const mp_int * a , unsigned char * buf , size_t maxlen , size_t * written ) MP_WUR` |
| [`number\bigint\mp_to_signed_bin`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L741) | `MP_DEPRECATED ( mp_to_sbin ) mp_err mp_to_signed_bin ( const mp_int * a , unsigned char * b ) MP_WUR` |
| [`number\bigint\mp_to_signed_bin_n`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L742) | `MP_DEPRECATED ( mp_to_sbin ) mp_err mp_to_signed_bin_n ( const mp_int * a , unsigned char * b , unsigned long * outlen ) MP_WUR` |
| [`number\bigint\mp_to_ubin`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L746) | `mp_err mp_to_ubin ( const mp_int * a , unsigned char * buf , size_t maxlen , size_t * written ) MP_WUR` |
| [`number\bigint\mp_to_unsigned_bin`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L736) | `MP_DEPRECATED ( mp_to_ubin ) mp_err mp_to_unsigned_bin ( const mp_int * a , unsigned char * b ) MP_WUR` |
| [`number\bigint\mp_to_unsigned_bin_n`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L737) | `MP_DEPRECATED ( mp_to_ubin ) mp_err mp_to_unsigned_bin_n ( const mp_int * a , unsigned char * b , unsigned long * outlen ) MP_WUR` |
| [`number\bigint\mp_toradix`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L753) | `MP_DEPRECATED ( mp_to_radix ) mp_err mp_toradix ( const mp_int * a , char * str , int radix ) MP_WUR` |
| [`number\bigint\mp_toradix_n`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L754) | `MP_DEPRECATED ( mp_to_radix ) mp_err mp_toradix_n ( const mp_int * a , char * str , int radix , int maxlen ) MP_WUR` |
| [`number\bigint\mp_ubin_size`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L744) | `size_t mp_ubin_size ( const mp_int * a ) MP_WUR` |
| [`number\bigint\mp_unpack`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L383) | `mp_err mp_unpack ( mp_int * rop , size_t count , mp_order order , size_t size , mp_endian endian , size_t nails , const void * op ) MP_WUR` |
| [`number\bigint\mp_unsigned_bin_size`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L734) | `MP_DEPRECATED ( mp_ubin_size ) int mp_unsigned_bin_size ( const mp_int * a ) MP_WUR` |
| [`number\bigint\mp_xor`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L452) | `mp_err mp_xor ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR` |
| [`number\bigint\mp_zero`](../../third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L298) | `void mp_zero ( mp_int * a )` |

<a id="library-numeric-extra-imath"></a>
## imath

Целая и рациональная арифметика произвольной точности с явной C-инициализацией и освобождением.

[Справка библиотеки](../../docs/core_catalog/bindings/numeric_extra_imath.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/numeric_extra_imath.lm3) · [Каталог операций](../../docs/core_catalog/catalog/numeric_extra_imath.lmx)

### Пример

Сравнение инициализированного целого произвольной точности со значением 42 с нулём.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_numeric_extra_imath\capi_c005a5e48cc4df6e(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_z` | An initialized mp\_int whose numeric value is +42, for example from successful mp\_int\_init\_value. |

Условия примера:

- The fixture owns the initialized mpz\_t and clears it after the borrowed comparison; an mp\_int is not a raw machine integer.

В проверке примера ожидается: `1`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/numeric_extra_imath.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `imath/imath.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`number\bigint\MP_ALLOC`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L67) | `static inline mp_size MP_ALLOC ( mp_int Z )` |
| [`number\bigint\MP_DIGITS`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L66) | `static inline mp_digit * MP_DIGITS ( mp_int Z )` |
| [`number\bigint\MP_SIGN`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L69) | `static inline mp_sign MP_SIGN ( mp_int Z )` |
| [`number\bigint\MP_USED`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L68) | `static inline mp_size MP_USED ( mp_int Z )` |
| [`number\bigint\mp_error_string`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L417) | `const char * mp_error_string ( mp_result res )` |
| [`number\bigint\mp_int_abs`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L160) | Sets \`c\` to the absolute value of \`a\`. `mp_result mp_int_abs ( mp_int a , mp_int c )` |
| [`number\bigint\mp_int_add`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L166) | Sets \`c\` to the sum of \`a\` and \`b\`. `mp_result mp_int_add ( mp_int a , mp_int b , mp_int c )` |
| [`number\bigint\mp_int_add_value`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L169) | Sets \`c\` to the sum of \`a\` and \`value\`. `mp_result mp_int_add_value ( mp_int a , mp_small value , mp_int c )` |
| [`number\bigint\mp_int_alloc`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L119) | Allocates a fresh zero-valued \`mpz\_t\` on the heap, returning NULL in case of error. `mp_int mp_int_alloc ( void )` |
| [`number\bigint\mp_int_binary_len`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L392) | `mp_size mp_int_binary_len ( mp_int z )` |
| [`number\bigint\mp_int_clear`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L143) | Releases the storage used by \`z\`. `void mp_int_clear ( mp_int z )` |
| [`number\bigint\mp_int_compare`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L233) | `int mp_int_compare ( mp_int a , mp_int b )` |
| [`number\bigint\mp_int_compare_unsigned`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L237) | `int mp_int_compare_unsigned ( mp_int a , mp_int b )` |
| [`number\bigint\mp_int_compare_uvalue`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L246) | `int mp_int_compare_uvalue ( mp_int z , mp_usmall uv )` |
| [`number\bigint\mp_int_compare_value`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L243) | `int mp_int_compare_value ( mp_int z , mp_small v )` |
| [`number\bigint\mp_int_compare_zero`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L240) | `int mp_int_compare_zero ( mp_int z )` |
| [`number\bigint\mp_int_copy`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L151) | Replaces the value of \`c\` with a copy of the value of \`a\`. `mp_result mp_int_copy ( mp_int a , mp_int c )` |
| [`number\bigint\mp_int_count_bits`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L369) | `mp_size mp_int_count_bits ( mp_int z )` |
| [`number\bigint\mp_int_default_precision`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L94) | Sets the default number of digits allocated to an \`mp\_int\` constructed by \`mp\_int\_init\_size()\` with \`prec == 0\`. `void mp_int_default_precision ( mp_size ndigits )` |
| [`number\bigint\mp_int_div`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L195) | Sets \`q\` and \`r\` to the quotient and remainder of \`a / b\`, so that the equation \`a == b\*q + r\` is satisfied and \`0 <= \|r\| < \|b\|\`. `mp_result mp_int_div ( mp_int a , mp_int b , mp_int q , mp_int r )` |
| [`number\bigint\mp_int_div_pow2`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L206) | Sets \`q\` and \`r\` to the quotient and remainder of \`a / 2^p2\`. `mp_result mp_int_div_pow2 ( mp_int a , mp_small p2 , mp_int q , mp_int r )` |
| [`number\bigint\mp_int_div_value`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L200) | Sets \`q\` and \`\*r\` to the quotient and remainder of \`a / value\`. `mp_result mp_int_div_value ( mp_int a , mp_small value , mp_int q , mp_small * r )` |
| [`number\bigint\mp_int_divisible_value`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L249) | Reports whether \`a\` is divisible by \`v\`. `bool mp_int_divisible_value ( mp_int a , mp_small v )` |
| [`number\bigint\mp_int_egcd`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L296) | Sets \`c\` to the greatest common divisor of \`a\` and \`b\`, and sets \`x\` and \`y\` to values satisfying Bezout's identity \`gcd(a, b) = ax + by\`. `mp_result mp_int_egcd ( mp_int a , mp_int b , mp_int c , mp_int x , mp_int y )` |
| [`number\bigint\mp_int_expt`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L215) | Sets \`c\` to the value of \`a\` raised to the \`b\` power. `mp_result mp_int_expt ( mp_int a , mp_small b , mp_int c )` |
| [`number\bigint\mp_int_expt_full`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L223) | Sets \`c\` to the value of \`a\` raised to the \`b\` power. `mp_result mp_int_expt_full ( mp_int a , mp_int b , mp_int c )` |
| [`number\bigint\mp_int_expt_value`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L219) | Sets \`c\` to the value of \`a\` raised to the \`b\` power. `mp_result mp_int_expt_value ( mp_small a , mp_small b , mp_int c )` |
| [`number\bigint\mp_int_exptmod`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L257) | Sets \`c\` to the value of \`a\` raised to the \`b\` power, reduced modulo \`m\`. `mp_result mp_int_exptmod ( mp_int a , mp_int b , mp_int m , mp_int c )` |
| [`number\bigint\mp_int_exptmod_bvalue`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L265) | Sets \`c\` to the value of \`value\` raised to the \`b\` power, modulo \`m\`. `mp_result mp_int_exptmod_bvalue ( mp_small value , mp_int b , mp_int m , mp_int c )` |
| [`number\bigint\mp_int_exptmod_evalue`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L261) | Sets \`c\` to the value of \`a\` raised to the \`value\` power, modulo \`m\`. `mp_result mp_int_exptmod_evalue ( mp_int a , mp_small value , mp_int m , mp_int c )` |
| [`number\bigint\mp_int_exptmod_known`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L272) | Sets \`c\` to the value of \`a\` raised to the \`b\` power, reduced modulo \`m\`, given a precomputed reduction constant \`mu\` defined for Barrett's modular reduction algorithm. `mp_result mp_int_exptmod_known ( mp_int a , mp_int b , mp_int m , mp_int mu , mp_int c )` |
| [`number\bigint\mp_int_free`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L147) | Releases the storage used by \`z\` and also \`z\` itself. `void mp_int_free ( mp_int z )` |
| [`number\bigint\mp_int_gcd`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L289) | Sets \`c\` to the greatest common divisor of \`a\` and \`b\`. `mp_result mp_int_gcd ( mp_int a , mp_int b , mp_int c )` |
| [`number\bigint\mp_int_init`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L115) | Initializes \`z\` with 1-digit precision and sets it to zero. `mp_result mp_int_init ( mp_int z )` |
| [`number\bigint\mp_int_init_copy`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L128) | Initializes \`z\` to be a copy of an already-initialized value in \`old\`. `mp_result mp_int_init_copy ( mp_int z , mp_int old )` |
| [`number\bigint\mp_int_init_size`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L124) | Initializes \`z\` with at least \`prec\` digits of storage, and sets it to zero. `mp_result mp_int_init_size ( mp_int z , mp_size prec )` |
| [`number\bigint\mp_int_init_uvalue`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L134) | Initializes \`z\` to the specified unsigned \`value\` at default precision. `mp_result mp_int_init_uvalue ( mp_int z , mp_usmall uvalue )` |
| [`number\bigint\mp_int_init_value`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L131) | Initializes \`z\` to the specified signed \`value\` at default precision. `mp_result mp_int_init_value ( mp_int z , mp_small value )` |
| [`number\bigint\mp_int_invmod`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L283) | Sets \`c\` to the multiplicative inverse of \`a\` modulo \`m\`, if it exists. `mp_result mp_int_invmod ( mp_int a , mp_int m , mp_int c )` |
| [`number\bigint\mp_int_is_even`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L111) | Reports whether \`z\` is even, having remainder 0 when divided by 2. `static inline bool mp_int_is_even ( mp_int z )` |
| [`number\bigint\mp_int_is_odd`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L108) | Reports whether \`z\` is odd, having remainder 1 when divided by 2. `static inline bool mp_int_is_odd ( mp_int z )` |
| [`number\bigint\mp_int_is_pow2`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L253) | `int mp_int_is_pow2 ( mp_int z )` |
| [`number\bigint\mp_int_lcm`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L302) | Sets \`c\` to the least common multiple of \`a\` and \`b\`. `mp_result mp_int_lcm ( mp_int a , mp_int b , mp_int c )` |
| [`number\bigint\mp_int_mod`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L211) | Sets \`c\` to the remainder of \`a / m\`. `mp_result mp_int_mod ( mp_int a , mp_int m , mp_int c )` |
| [`number\bigint\mp_int_mod_value`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L228) | Sets \`\*r\` to the remainder of \`a / value\`. `static inline mp_result mp_int_mod_value ( mp_int a , mp_small value , mp_small * r )` |
| [`number\bigint\mp_int_mul`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L178) | Sets \`c\` to the product of \`a\` and \`b\`. `mp_result mp_int_mul ( mp_int a , mp_int b , mp_int c )` |
| [`number\bigint\mp_int_mul_pow2`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L184) | Sets \`c\` to the product of \`a\` and \`2^p2\`. `mp_result mp_int_mul_pow2 ( mp_int a , mp_small p2 , mp_int c )` |
| [`number\bigint\mp_int_mul_value`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L181) | Sets \`c\` to the product of \`a\` and \`value\`. `mp_result mp_int_mul_value ( mp_int a , mp_small value , mp_int c )` |
| [`number\bigint\mp_int_multiply_threshold`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L99) | `void mp_int_multiply_threshold ( mp_size ndigits )` |
| [`number\bigint\mp_int_neg`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L163) | Sets \`c\` to the additive inverse (negation) of \`a\`. `mp_result mp_int_neg ( mp_int a , mp_int c )` |
| [`number\bigint\mp_int_read_binary`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L389) | Reads a 2's complement binary value from \`buf\` into \`z\`, where \`len\` is the length of the buffer. `mp_result mp_int_read_binary ( mp_int z , unsigned char * buf , int len )` |
| [`number\bigint\mp_int_read_cstring`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L366) | Reads a string of ASCII digits in the specified \`radix\` from the zero terminated \`str\` provided into \`z\`. `mp_result mp_int_read_cstring ( mp_int z , mp_size radix , const char * str , char * * end )` |
| [`number\bigint\mp_int_read_string`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L348) | Reads a string of ASCII digits in the specified \`radix\` from the zero terminated \`str\` provided into \`z\`. `mp_result mp_int_read_string ( mp_int z , mp_size radix , const char * str )` |
| [`number\bigint\mp_int_read_unsigned`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L408) | Reads an unsigned binary value from \`buf\` into \`z\`, where \`len\` is the length of the buffer. `mp_result mp_int_read_unsigned ( mp_int z , unsigned char * buf , int len )` |
| [`number\bigint\mp_int_redux_const`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L276) | Sets \`c\` to the reduction constant for Barrett reduction by modulus \`m\`. `mp_result mp_int_redux_const ( mp_int m , mp_int c )` |
| [`number\bigint\mp_int_root`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L307) | Sets \`c\` to the greatest integer not less than the \`b\`th root of \`a\`, using Newton's root-finding algorithm. `mp_result mp_int_root ( mp_int a , mp_small b , mp_int c )` |
| [`number\bigint\mp_int_set_uvalue`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L140) | Sets \`z\` to the value of the specified unsigned \`value\`. `mp_result mp_int_set_uvalue ( mp_int z , mp_usmall uvalue )` |
| [`number\bigint\mp_int_set_value`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L137) | Sets \`z\` to the value of the specified signed \`value\`. `mp_result mp_int_set_value ( mp_int z , mp_small value )` |
| [`number\bigint\mp_int_sqr`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L187) | Sets \`c\` to the square of \`a\`. `mp_result mp_int_sqr ( mp_int a , mp_int c )` |
| [`number\bigint\mp_int_sqrt`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L312) | Sets \`c\` to the greatest integer not less than the square root of \`a\`. `static inline mp_result mp_int_sqrt ( mp_int a , mp_int c )` |
| [`number\bigint\mp_int_string_len`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L333) | Reports the minimum number of characters required to represent \`z\` as a zero-terminated string in the given \`radix\`. `mp_size mp_int_string_len ( mp_int z , mp_size radix )` |
| [`number\bigint\mp_int_sub`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L172) | Sets \`c\` to the difference of \`a\` less \`b\`. `mp_result mp_int_sub ( mp_int a , mp_int b , mp_int c )` |
| [`number\bigint\mp_int_sub_value`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L175) | Sets \`c\` to the difference of \`a\` less \`value\`. `mp_result mp_int_sub_value ( mp_int a , mp_small value , mp_int c )` |
| [`number\bigint\mp_int_swap`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L154) | Swaps the values and storage between \`a\` and \`c\`. `void mp_int_swap ( mp_int a , mp_int c )` |
| [`number\bigint\mp_int_to_binary`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L384) | Converts \`z\` to 2's complement binary, writing at most \`limit\` bytes into the given \`buf\`. `mp_result mp_int_to_binary ( mp_int z , unsigned char * buf , int limit )` |
| [`number\bigint\mp_int_to_int`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L316) | `mp_result mp_int_to_int ( mp_int z , mp_small * out )` |
| [`number\bigint\mp_int_to_string`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L328) | Converts \`z\` to a zero-terminated string of characters in the specified \`radix\`, writing at most \`limit\` characters to \`str\` including the terminating NUL value. `mp_result mp_int_to_string ( mp_int z , mp_size radix , char * str , int limit )` |
| [`number\bigint\mp_int_to_uint`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L320) | `mp_result mp_int_to_uint ( mp_int z , mp_usmall * out )` |
| [`number\bigint\mp_int_to_unsigned`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L403) | Converts the magnitude of \`z\` to unsigned binary, writing at most \`limit\` bytes into the given \`buf\`. `mp_result mp_int_to_unsigned ( mp_int z , unsigned char * buf , int limit )` |
| [`number\bigint\mp_int_unsigned_len`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L412) | `mp_size mp_int_unsigned_len ( mp_int z )` |
| [`number\bigint\mp_int_zero`](../../third_party/lmx_c99_compact/vendor/imath/imath.h#L157) | Sets \`z\` to zero. `void mp_int_zero ( mp_int z )` |

#### `imath/imrat.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`number\bigint\MP_DENOM_P`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L47) | `static inline mp_int MP_DENOM_P ( mp_rat Q )` |
| [`number\bigint\MP_NUMER_P`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L44) | `static inline mp_int MP_NUMER_P ( mp_rat Q )` |
| [`number\bigint\mp_rat_abs`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L129) | Sets \`c\` to the absolute value of \`a\`. `mp_result mp_rat_abs ( mp_rat a , mp_rat c )` |
| [`number\bigint\mp_rat_add`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L139) | Sets \`c\` to the sum of \`a\` and \`b\`. `mp_result mp_rat_add ( mp_rat a , mp_rat b , mp_rat c )` |
| [`number\bigint\mp_rat_add_int`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L152) | Sets \`c\` to the sum of \`a\` and integer \`b\`. `mp_result mp_rat_add_int ( mp_rat a , mp_int b , mp_rat c )` |
| [`number\bigint\mp_rat_alloc`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L63) | Allocates a fresh zero-valued \`mpq\_t\` on the heap, returning NULL in case of error. `mp_rat mp_rat_alloc ( void )` |
| [`number\bigint\mp_rat_clear`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L99) | Releases the storage used by \`r\`. `void mp_rat_clear ( mp_rat r )` |
| [`number\bigint\mp_rat_compare`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L178) | `int mp_rat_compare ( mp_rat a , mp_rat b )` |
| [`number\bigint\mp_rat_compare_unsigned`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L182) | `int mp_rat_compare_unsigned ( mp_rat a , mp_rat b )` |
| [`number\bigint\mp_rat_compare_value`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L189) | `int mp_rat_compare_value ( mp_rat r , mp_small n , mp_small d )` |
| [`number\bigint\mp_rat_compare_zero`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L185) | `int mp_rat_compare_zero ( mp_rat r )` |
| [`number\bigint\mp_rat_copy`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L123) | Sets \`c\` to a copy of the value of \`a\`. `mp_result mp_rat_copy ( mp_rat a , mp_rat c )` |
| [`number\bigint\mp_rat_decimal_len`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L243) | Reports the length in bytes of the buffer needed to convert \`r\` using the \`mp\_rat\_to\_decimal()\` function with the specified \`radix\` and \`prec\`. `mp_size mp_rat_decimal_len ( mp_rat r , mp_size radix , mp_size prec )` |
| [`number\bigint\mp_rat_decompose`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L175) | Sets \`ipart\` to the integer part of \`r\` and \`fpart\` to the difference of \`r - ipart\`. `mp_result mp_rat_decompose ( mp_rat r , mp_int ipart , mp_rat fpart )` |
| [`number\bigint\mp_rat_denom`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L112) | Sets \`z\` to a copy of the denominator of \`r\`. `mp_result mp_rat_denom ( mp_rat r , mp_int z )` |
| [`number\bigint\mp_rat_denom_ref`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L115) | `mp_int mp_rat_denom_ref ( mp_rat r )` |
| [`number\bigint\mp_rat_div`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L149) | Sets \`c\` to the ratio \`a / b\` if that ratio is defined. `mp_result mp_rat_div ( mp_rat a , mp_rat b , mp_rat c )` |
| [`number\bigint\mp_rat_div_int`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L162) | Sets \`c\` to the ratio \`a / b\` if that ratio is defined. `mp_result mp_rat_div_int ( mp_rat a , mp_int b , mp_rat c )` |
| [`number\bigint\mp_rat_expt`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L166) | Sets \`c\` to the value of \`a\` raised to the \`b\` power. `mp_result mp_rat_expt ( mp_rat a , mp_small b , mp_rat c )` |
| [`number\bigint\mp_rat_free`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L103) | Releases the storage used by \`r\` and also \`r\` itself. `void mp_rat_free ( mp_rat r )` |
| [`number\bigint\mp_rat_init`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L59) | Initializes \`r\` with 1-digit precision and sets it to zero. `mp_result mp_rat_init ( mp_rat r )` |
| [`number\bigint\mp_rat_init_copy`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L80) | Initializes \`r\` to be a copy of an already-initialized value in \`old\`. `mp_result mp_rat_init_copy ( mp_rat r , mp_rat old )` |
| [`number\bigint\mp_rat_init_size`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L76) | Initializes \`r\` with at least \`n\_prec\` digits of storage for the numerator and \`d\_prec\` digits of storage for the denominator, and value zero. `mp_result mp_rat_init_size ( mp_rat r , mp_size n_prec , mp_size d_prec )` |
| [`number\bigint\mp_rat_is_integer`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L192) | Reports whether \`r\` is an integer, having canonical denominator 1. `bool mp_rat_is_integer ( mp_rat r )` |
| [`number\bigint\mp_rat_mul`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L145) | Sets \`c\` to the product of \`a\` and \`b\`. `mp_result mp_rat_mul ( mp_rat a , mp_rat b , mp_rat c )` |
| [`number\bigint\mp_rat_mul_int`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L158) | Sets \`c\` to the product of \`a\` and integer \`b\`. `mp_result mp_rat_mul_int ( mp_rat a , mp_int b , mp_rat c )` |
| [`number\bigint\mp_rat_neg`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L132) | Sets \`c\` to the absolute value of \`a\`. `mp_result mp_rat_neg ( mp_rat a , mp_rat c )` |
| [`number\bigint\mp_rat_numer`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L106) | Sets \`z\` to a copy of the numerator of \`r\`. `mp_result mp_rat_numer ( mp_rat r , mp_int z )` |
| [`number\bigint\mp_rat_numer_ref`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L109) | `mp_int mp_rat_numer_ref ( mp_rat r )` |
| [`number\bigint\mp_rat_read_cdecimal`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L282) | Sets \`r\` to the value represented by a zero-terminated string \`str\` in the format \`"z.ffff"\` including a sign flag. `mp_result mp_rat_read_cdecimal ( mp_rat r , mp_size radix , const char * str , char * * end )` |
| [`number\bigint\mp_rat_read_cstring`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L255) | Sets \`r\` to the value represented by a zero-terminated string \`str\` in the format \`"n/d"\` including a sign flag. `mp_result mp_rat_read_cstring ( mp_rat r , mp_size radix , const char * str , char * * end )` |
| [`number\bigint\mp_rat_read_decimal`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L275) | Sets \`r\` to the value represented by a zero-terminated string \`str\` in the format \`"z.ffff"\` including a sign flag. `mp_result mp_rat_read_decimal ( mp_rat r , mp_size radix , const char * str )` |
| [`number\bigint\mp_rat_read_string`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L248) | Sets \`r\` to the value represented by a zero-terminated string \`str\` in the format \`"n/d"\` including a sign flag. `mp_result mp_rat_read_string ( mp_rat r , mp_size radix , const char * str )` |
| [`number\bigint\mp_rat_read_ustring`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L269) | Sets \`r\` to the value represented by a zero-terminated string \`str\` having one of the following formats, each with an optional leading sign flag: `mp_result mp_rat_read_ustring ( mp_rat r , mp_size radix , const char * str , char * * end )` |
| [`number\bigint\mp_rat_recip`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L136) | Sets \`c\` to the reciprocal of \`a\` if the reciprocal is defined. `mp_result mp_rat_recip ( mp_rat a , mp_rat c )` |
| [`number\bigint\mp_rat_reduce`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L69) | Reduces \`r\` in-place to lowest terms and canonical form. `mp_result mp_rat_reduce ( mp_rat r )` |
| [`number\bigint\mp_rat_set`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L88) | Sets the value of \`r\` to the ratio of signed \`numer\` to signed \`denom\`. `mp_result mp_rat_set ( mp_rat r , mp_int numer , mp_int denom )` |
| [`number\bigint\mp_rat_set_uvalue`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L96) | Sets the value of \`r\` to the ratio of unsigned \`numer\` to unsigned \`denom\`. `mp_result mp_rat_set_uvalue ( mp_rat r , mp_usmall numer , mp_usmall denom )` |
| [`number\bigint\mp_rat_set_value`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L92) | Sets the value of \`r\` to the ratio of signed \`numer\` to signed \`denom\`. `mp_result mp_rat_set_value ( mp_rat r , mp_small numer , mp_small denom )` |
| [`number\bigint\mp_rat_sign`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L118) | Reports the sign of \`r\`. `mp_sign mp_rat_sign ( mp_rat r )` |
| [`number\bigint\mp_rat_string_len`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L238) | Reports the minimum number of characters required to represent \`r\` as a zero-terminated string in the given \`radix\`. `mp_size mp_rat_string_len ( mp_rat r , mp_size radix )` |
| [`number\bigint\mp_rat_sub`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L142) | Sets \`c\` to the difference of \`a\` less \`b\`. `mp_result mp_rat_sub ( mp_rat a , mp_rat b , mp_rat c )` |
| [`number\bigint\mp_rat_sub_int`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L155) | Sets \`c\` to the difference of \`a\` less integer \`b\`. `mp_result mp_rat_sub_int ( mp_rat a , mp_int b , mp_rat c )` |
| [`number\bigint\mp_rat_to_decimal`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L232) | Converts the value of \`r\` to a string in decimal-point notation with the specified radix, writing no more than \`limit\` bytes of data to the given output buffer. `mp_result mp_rat_to_decimal ( mp_rat r , mp_size radix , mp_size prec , mp_round_mode round , char * str , int limit )` |
| [`number\bigint\mp_rat_to_ints`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L197) | Reports whether the numerator and denominator of \`r\` can be represented as small signed integers, and if so stores the corresponding values to \`num\` and \`den\`. `mp_result mp_rat_to_ints ( mp_rat r , mp_small * num , mp_small * den )` |
| [`number\bigint\mp_rat_to_string`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L203) | Converts \`r\` to a zero-terminated string of the format \`"n/d"\` with \`n\` and \`d\` in the specified radix and writing no more than \`limit\` bytes to the given output buffer \`str\`. `mp_result mp_rat_to_string ( mp_rat r , mp_size radix , char * str , int limit )` |
| [`number\bigint\mp_rat_zero`](../../third_party/lmx_c99_compact/vendor/imath/imrat.h#L126) | Sets \`r\` to zero. `void mp_rat_zero ( mp_rat r )` |

[Все группы операторов](../operators.ru.md)
