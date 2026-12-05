# Вещественная арифметика

[Все группы операторов](../operators.ru.md)

Группа: `number\real`.

## Библиотеки

- [libbf](#library-numeric-extra-libbf)
- [libtomfloat](#library-numeric-extra-libtomfloat)

<a id="library-numeric-extra-libbf"></a>
## libbf

Двоичная арифметика с плавающей точкой произвольной точности. Значения принадлежат инициализированному bf_context_t и имеют явное время жизни.

[Справка библиотеки](../../docs/core_catalog/bindings/numeric_extra_libbf.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3) · [Каталог операций](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx)

### Пример

Сравнение конечных значений LibBF 2 и 3.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_numeric_extra_libbf\capi_da0b7b16007e4fd2(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_a` | A live bf\_t set exactly to 2 with bf\_set\_ui after bf\_init. |
| `arg_b` | A live bf\_t in the same valid allocation context, set exactly to 3. |

Условия примера:

- The fixture checks both initializations and setters; the values contain neither NaN nor infinity.
- The comparison borrows both values. Call bf\_delete for each before ending its owning context.

В проверке примера ожидается: `-1`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/numeric_extra_libbf.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `libbf/cutils.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`number\real\clamp_int`](../../third_party/lmx_c99_compact/vendor/libbf/cutils.h#L77) | `static inline int clamp_int ( int val , int min_val , int max_val )` |
| [`number\real\clz32`](../../third_party/lmx_c99_compact/vendor/libbf/cutils.h#L88) | `static inline int clz32 ( unsigned int a )` |
| [`number\real\clz64`](../../third_party/lmx_c99_compact/vendor/libbf/cutils.h#L94) | `static inline int clz64 ( uint64_t a )` |
| [`number\real\ctz32`](../../third_party/lmx_c99_compact/vendor/libbf/cutils.h#L100) | `static inline int ctz32 ( unsigned int a )` |
| [`number\real\ctz64`](../../third_party/lmx_c99_compact/vendor/libbf/cutils.h#L106) | `static inline int ctz64 ( uint64_t a )` |
| [`number\real\dbuf_error`](../../third_party/lmx_c99_compact/vendor/libbf/cutils.h#L168) | `static inline BOOL dbuf_error ( DynBuf * s )` |
| [`number\real\dbuf_free`](../../third_party/lmx_c99_compact/vendor/libbf/cutils.h#L167) | `void dbuf_free ( DynBuf * s )` |
| [`number\real\dbuf_init`](../../third_party/lmx_c99_compact/vendor/libbf/cutils.h#L150) | `void dbuf_init ( DynBuf * s )` |
| [`number\real\dbuf_init2`](../../third_party/lmx_c99_compact/vendor/libbf/cutils.h#L151) | `void dbuf_init2 ( DynBuf * s , void * opaque , DynBufReallocFunc * realloc_func )` |
| [`number\real\dbuf_printf`](../../third_party/lmx_c99_compact/vendor/libbf/cutils.h#L165) | `int __attribute__ ( ( format ( printf , 2 , 3 ) ) ) dbuf_printf ( DynBuf * s , const char * fmt , ... )` |
| [`number\real\dbuf_put`](../../third_party/lmx_c99_compact/vendor/libbf/cutils.h#L154) | `int dbuf_put ( DynBuf * s , const uint8_t * data , size_t len )` |
| [`number\real\dbuf_put_u16`](../../third_party/lmx_c99_compact/vendor/libbf/cutils.h#L161) | `static inline int dbuf_put_u16 ( DynBuf * s , uint16_t val )` |
| [`number\real\dbuf_put_u32`](../../third_party/lmx_c99_compact/vendor/libbf/cutils.h#L157) | `static inline int dbuf_put_u32 ( DynBuf * s , uint32_t val )` |
| [`number\real\dbuf_putc`](../../third_party/lmx_c99_compact/vendor/libbf/cutils.h#L155) | `int dbuf_putc ( DynBuf * s , uint8_t c )` |
| [`number\real\dbuf_putstr`](../../third_party/lmx_c99_compact/vendor/libbf/cutils.h#L156) | `int dbuf_putstr ( DynBuf * s , const char * str )` |
| [`number\real\dbuf_realloc`](../../third_party/lmx_c99_compact/vendor/libbf/cutils.h#L152) | `int dbuf_realloc ( DynBuf * s , size_t new_size )` |
| [`number\real\dbuf_write`](../../third_party/lmx_c99_compact/vendor/libbf/cutils.h#L153) | `int dbuf_write ( DynBuf * s , size_t offset , const uint8_t * data , size_t len )` |
| [`number\real\get_u16`](../../third_party/lmx_c99_compact/vendor/libbf/cutils.h#L129) | `static inline uint32_t get_u16 ( const uint8_t * tab )` |
| [`number\real\get_u32`](../../third_party/lmx_c99_compact/vendor/libbf/cutils.h#L119) | `static inline uint32_t get_u32 ( const uint8_t * tab )` |
| [`number\real\max_int`](../../third_party/lmx_c99_compact/vendor/libbf/cutils.h#L61) | `static inline int max_int ( int a , int b )` |
| [`number\real\min_int`](../../third_party/lmx_c99_compact/vendor/libbf/cutils.h#L69) | `static inline int min_int ( int a , int b )` |
| [`number\real\pstrcat`](../../third_party/lmx_c99_compact/vendor/libbf/cutils.h#L58) | `char * pstrcat ( char * buf , int buf_size , const char * s )` |
| [`number\real\pstrcpy`](../../third_party/lmx_c99_compact/vendor/libbf/cutils.h#L57) | `void pstrcpy ( char * buf , int buf_size , const char * str )` |
| [`number\real\put_u16`](../../third_party/lmx_c99_compact/vendor/libbf/cutils.h#L134) | `static inline void put_u16 ( uint8_t * tab , uint16_t val )` |
| [`number\real\put_u32`](../../third_party/lmx_c99_compact/vendor/libbf/cutils.h#L124) | `static inline void put_u32 ( uint8_t * tab , uint32_t val )` |
| [`number\real\strstart`](../../third_party/lmx_c99_compact/vendor/libbf/cutils.h#L59) | `int strstart ( const char * str , const char * val , const char * * ptr )` |
| [`number\real\unicode_from_utf8`](../../third_party/lmx_c99_compact/vendor/libbf/cutils.h#L176) | `int unicode_from_utf8 ( const uint8_t * p , int max_len , const uint8_t * * pp )` |
| [`number\real\unicode_to_utf8`](../../third_party/lmx_c99_compact/vendor/libbf/cutils.h#L175) | `int unicode_to_utf8 ( uint8_t * buf , unsigned int c )` |

#### `libbf/libbf.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`number\real\bf_acos`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L414) | `int bf_acos ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )` |
| [`number\real\bf_add`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L282) | `int bf_add ( bf_t * r , const bf_t * a , const bf_t * b , limb_t prec , bf_flags_t flags )` |
| [`number\real\bf_add_si`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L284) | `int bf_add_si ( bf_t * r , const bf_t * a , int64_t b1 , limb_t prec , bf_flags_t flags )` |
| [`number\real\bf_asin`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L413) | `int bf_asin ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )` |
| [`number\real\bf_atan`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L410) | `int bf_atan ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )` |
| [`number\real\bf_atan2`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L411) | `int bf_atan2 ( bf_t * r , const bf_t * y , const bf_t * x , limb_t prec , bf_flags_t flags )` |
| [`number\real\bf_atof`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L318) | `int bf_atof ( bf_t * a , const char * str , const char * * pnext , int radix , limb_t prec , bf_flags_t flags )` |
| [`number\real\bf_atof2`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L322) | `int bf_atof2 ( bf_t * r , slimb_t * pexponent , const char * str , const char * * pnext , int radix , limb_t prec , bf_flags_t flags )` |
| [`number\real\bf_can_round`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L387) | `int bf_can_round ( const bf_t * a , slimb_t prec , bf_rnd_t rnd_mode , slimb_t k )` |
| [`number\real\bf_clear_cache`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L198) | `void bf_clear_cache ( bf_context_t * s )` |
| [`number\real\bf_cmp`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L266) | `int bf_cmp ( const bf_t * a , const bf_t * b )` |
| [`number\real\bf_cmp_eq`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L267) | `static inline int bf_cmp_eq ( const bf_t * a , const bf_t * b )` |
| [`number\real\bf_cmp_full`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L265) | `int bf_cmp_full ( const bf_t * a , const bf_t * b )` |
| [`number\real\bf_cmp_le`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L272) | `static inline int bf_cmp_le ( const bf_t * a , const bf_t * b )` |
| [`number\real\bf_cmp_lt`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L277) | `static inline int bf_cmp_lt ( const bf_t * a , const bf_t * b )` |
| [`number\real\bf_cmpu`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L264) | `int bf_cmpu ( const bf_t * a , const bf_t * b )` |
| [`number\real\bf_const_log2`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L401) | `int bf_const_log2 ( bf_t * T , limb_t prec , bf_flags_t flags )` |
| [`number\real\bf_const_pi`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L402) | `int bf_const_pi ( bf_t * T , limb_t prec , bf_flags_t flags )` |
| [`number\real\bf_context_end`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L196) | `void bf_context_end ( bf_context_t * s )` |
| [`number\real\bf_context_init`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L194) | `void bf_context_init ( bf_context_t * s , bf_realloc_func_t * realloc_func , void * realloc_opaque )` |
| [`number\real\bf_cos`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L407) | `int bf_cos ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )` |
| [`number\real\bf_delete`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L220) | `static inline void bf_delete ( bf_t * r )` |
| [`number\real\bf_div`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L290) | `int bf_div ( bf_t * r , const bf_t * a , const bf_t * b , limb_t prec , bf_flags_t flags )` |
| [`number\real\bf_divrem`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L292) | `int bf_divrem ( bf_t * q , bf_t * r , const bf_t * a , const bf_t * b , limb_t prec , bf_flags_t flags , int rnd_mode )` |
| [`number\real\bf_exp`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L403) | `int bf_exp ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )` |
| [`number\real\bf_free`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L211) | `static inline void bf_free ( bf_context_t * s , void * ptr )` |
| [`number\real\bf_ftoa`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L372) | `char * bf_ftoa ( size_t * plen , const bf_t * a , int radix , limb_t prec , bf_flags_t flags )` |
| [`number\real\bf_get_exp_bits`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L152) | `static inline int bf_get_exp_bits ( bf_flags_t flags )` |
| [`number\real\bf_get_exp_min`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L303) | `slimb_t bf_get_exp_min ( const bf_t * a )` |
| [`number\real\bf_get_fft_size`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L385) | `int bf_get_fft_size ( int * pdpl , int * pnb_mods , limb_t len )` |
| [`number\real\bf_get_float64`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L261) | `int bf_get_float64 ( const bf_t * a , double * pres , bf_rnd_t rnd_mode )` |
| [`number\real\bf_get_int32`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L377) | `int bf_get_int32 ( int * pres , const bf_t * a , int flags )` |
| [`number\real\bf_get_int64`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L378) | `int bf_get_int64 ( int64_t * pres , const bf_t * a , int flags )` |
| [`number\real\bf_get_uint64`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L379) | `int bf_get_uint64 ( uint64_t * pres , const bf_t * a )` |
| [`number\real\bf_init`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L218) | `void bf_init ( bf_context_t * s , bf_t * r )` |
| [`number\real\bf_is_finite`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L234) | `static inline int bf_is_finite ( const bf_t * a )` |
| [`number\real\bf_is_nan`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L239) | `static inline int bf_is_nan ( const bf_t * a )` |
| [`number\real\bf_is_zero`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L244) | `static inline int bf_is_zero ( const bf_t * a )` |
| [`number\real\bf_isqrt`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L398) | `limb_t bf_isqrt ( limb_t a )` |
| [`number\real\bf_log`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L404) | `int bf_log ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )` |
| [`number\real\bf_logic_and`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L306) | `int bf_logic_and ( bf_t * r , const bf_t * a , const bf_t * b )` |
| [`number\real\bf_logic_or`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L304) | `int bf_logic_or ( bf_t * r , const bf_t * a , const bf_t * b )` |
| [`number\real\bf_logic_xor`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L305) | `int bf_logic_xor ( bf_t * r , const bf_t * a , const bf_t * b )` |
| [`number\real\bf_malloc`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L206) | `static inline void * bf_malloc ( bf_context_t * s , size_t size )` |
| [`number\real\bf_max`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L178) | `static inline slimb_t bf_max ( slimb_t a , slimb_t b )` |
| [`number\real\bf_memcpy`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L249) | `static inline void bf_memcpy ( bf_t * r , const bf_t * a )` |
| [`number\real\bf_min`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L186) | `static inline slimb_t bf_min ( slimb_t a , slimb_t b )` |
| [`number\real\bf_move`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L260) | `void bf_move ( bf_t * r , bf_t * a )` |
| [`number\real\bf_mul`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L285) | `int bf_mul ( bf_t * r , const bf_t * a , const bf_t * b , limb_t prec , bf_flags_t flags )` |
| [`number\real\bf_mul_2exp`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L289) | `int bf_mul_2exp ( bf_t * r , slimb_t e , limb_t prec , bf_flags_t flags )` |
| [`number\real\bf_mul_log2_radix`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L388) | `slimb_t bf_mul_log2_radix ( slimb_t a1 , unsigned int radix , int is_inv , int is_ceil1 )` |
| [`number\real\bf_mul_pow_radix`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L325) | `int bf_mul_pow_radix ( bf_t * r , const bf_t * T , limb_t radix , slimb_t expn , limb_t prec , bf_flags_t flags )` |
| [`number\real\bf_mul_si`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L287) | `int bf_mul_si ( bf_t * r , const bf_t * a , int64_t b1 , limb_t prec , bf_flags_t flags )` |
| [`number\real\bf_mul_ui`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L286) | `int bf_mul_ui ( bf_t * r , const bf_t * a , uint64_t b1 , limb_t prec , bf_flags_t flags )` |
| [`number\real\bf_neg`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L229) | `static inline void bf_neg ( bf_t * r )` |
| [`number\real\bf_normalize_and_round`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L386) | `int bf_normalize_and_round ( bf_t * r , limb_t prec1 , bf_flags_t flags )` |
| [`number\real\bf_pow`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L406) | `int bf_pow ( bf_t * r , const bf_t * x , const bf_t * y , limb_t prec , bf_flags_t flags )` |
| [`number\real\bf_print_str`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L383) | `void bf_print_str ( const char * str , const bf_t * a )` |
| [`number\real\bf_realloc`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L200) | `static inline void * bf_realloc ( bf_context_t * s , void * ptr , size_t size )` |
| [`number\real\bf_rem`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L294) | `int bf_rem ( bf_t * r , const bf_t * a , const bf_t * b , limb_t prec , bf_flags_t flags , int rnd_mode )` |
| [`number\real\bf_remquo`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L296) | `int bf_remquo ( slimb_t * pq , bf_t * r , const bf_t * a , const bf_t * b , limb_t prec , bf_flags_t flags , int rnd_mode )` |
| [`number\real\bf_resize`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L384) | `int bf_resize ( bf_t * r , limb_t len )` |
| [`number\real\bf_rint`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L299) | `int bf_rint ( bf_t * r , int rnd_mode )` |
| [`number\real\bf_round`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L300) | `int bf_round ( bf_t * r , limb_t prec , bf_flags_t flags )` |
| [`number\real\bf_set`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L259) | `int bf_set ( bf_t * r , const bf_t * a )` |
| [`number\real\bf_set_exp_bits`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L162) | `static inline bf_flags_t bf_set_exp_bits ( int n )` |
| [`number\real\bf_set_float64`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L262) | `int bf_set_float64 ( bf_t * a , double d )` |
| [`number\real\bf_set_inf`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L258) | `void bf_set_inf ( bf_t * r , int is_neg )` |
| [`number\real\bf_set_nan`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L256) | `void bf_set_nan ( bf_t * r )` |
| [`number\real\bf_set_si`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L255) | `int bf_set_si ( bf_t * r , int64_t a )` |
| [`number\real\bf_set_ui`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L254) | `int bf_set_ui ( bf_t * r , uint64_t a )` |
| [`number\real\bf_set_zero`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L257) | `void bf_set_zero ( bf_t * r , int is_neg )` |
| [`number\real\bf_sin`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L408) | `int bf_sin ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )` |
| [`number\real\bf_sqrt`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L302) | `int bf_sqrt ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )` |
| [`number\real\bf_sqrtrem`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L301) | `int bf_sqrtrem ( bf_t * r , bf_t * rem1 , const bf_t * a )` |
| [`number\real\bf_sub`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L283) | `int bf_sub ( bf_t * r , const bf_t * a , const bf_t * b , limb_t prec , bf_flags_t flags )` |
| [`number\real\bf_tan`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L409) | `int bf_tan ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )` |
| [`number\real\bfdec_add`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L500) | `int bfdec_add ( bfdec_t * r , const bfdec_t * a , const bfdec_t * b , limb_t prec , bf_flags_t flags )` |
| [`number\real\bfdec_add_si`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L504) | `int bfdec_add_si ( bfdec_t * r , const bfdec_t * a , int64_t b1 , limb_t prec , bf_flags_t flags )` |
| [`number\real\bfdec_atof`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L523) | `int bfdec_atof ( bfdec_t * r , const char * str , const char * * pnext , limb_t prec , bf_flags_t flags )` |
| [`number\real\bfdec_cmp`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L483) | `static inline int bfdec_cmp ( const bfdec_t * a , const bfdec_t * b )` |
| [`number\real\bfdec_cmp_eq`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L487) | `static inline int bfdec_cmp_eq ( const bfdec_t * a , const bfdec_t * b )` |
| [`number\real\bfdec_cmp_full`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L479) | `static inline int bfdec_cmp_full ( const bfdec_t * a , const bfdec_t * b )` |
| [`number\real\bfdec_cmp_le`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L491) | `static inline int bfdec_cmp_le ( const bfdec_t * a , const bfdec_t * b )` |
| [`number\real\bfdec_cmp_lt`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L495) | `static inline int bfdec_cmp_lt ( const bfdec_t * a , const bfdec_t * b )` |
| [`number\real\bfdec_cmpu`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L475) | `static inline int bfdec_cmpu ( const bfdec_t * a , const bfdec_t * b )` |
| [`number\real\bfdec_delete`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L422) | `static inline void bfdec_delete ( bfdec_t * r )` |
| [`number\real\bfdec_div`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L510) | `int bfdec_div ( bfdec_t * r , const bfdec_t * a , const bfdec_t * b , limb_t prec , bf_flags_t flags )` |
| [`number\real\bfdec_divrem`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L512) | `int bfdec_divrem ( bfdec_t * q , bfdec_t * r , const bfdec_t * a , const bfdec_t * b , limb_t prec , bf_flags_t flags , int rnd_mode )` |
| [`number\real\bfdec_from_f`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L526) | `int bfdec_from_f ( bfdec_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )` |
| [`number\real\bfdec_ftoa`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L522) | `char * bfdec_ftoa ( size_t * plen , const bfdec_t * a , limb_t prec , bf_flags_t flags )` |
| [`number\real\bfdec_get_int32`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L519) | `int bfdec_get_int32 ( int * pres , const bfdec_t * a )` |
| [`number\real\bfdec_init`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L418) | `static inline void bfdec_init ( bf_context_t * s , bfdec_t * r )` |
| [`number\real\bfdec_is_finite`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L432) | `static inline int bfdec_is_finite ( const bfdec_t * a )` |
| [`number\real\bfdec_is_nan`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L437) | `static inline int bfdec_is_nan ( const bfdec_t * a )` |
| [`number\real\bfdec_is_zero`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L442) | `static inline int bfdec_is_zero ( const bfdec_t * a )` |
| [`number\real\bfdec_memcpy`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L447) | `static inline void bfdec_memcpy ( bfdec_t * r , const bfdec_t * a )` |
| [`number\real\bfdec_move`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L471) | `static inline void bfdec_move ( bfdec_t * r , bfdec_t * a )` |
| [`number\real\bfdec_mul`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L506) | `int bfdec_mul ( bfdec_t * r , const bfdec_t * a , const bfdec_t * b , limb_t prec , bf_flags_t flags )` |
| [`number\real\bfdec_mul_si`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L508) | `int bfdec_mul_si ( bfdec_t * r , const bfdec_t * a , int64_t b1 , limb_t prec , bf_flags_t flags )` |
| [`number\real\bfdec_neg`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L427) | `static inline void bfdec_neg ( bfdec_t * r )` |
| [`number\real\bfdec_normalize_and_round`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L535) | `int bfdec_normalize_and_round ( bfdec_t * r , limb_t prec1 , bf_flags_t flags )` |
| [`number\real\bfdec_pow_ui`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L520) | `int bfdec_pow_ui ( bfdec_t * r , const bfdec_t * a , limb_t b )` |
| [`number\real\bfdec_print_str`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L530) | `void bfdec_print_str ( const char * str , const bfdec_t * a )` |
| [`number\real\bfdec_rem`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L514) | `int bfdec_rem ( bfdec_t * r , const bfdec_t * a , const bfdec_t * b , limb_t prec , bf_flags_t flags , int rnd_mode )` |
| [`number\real\bfdec_resize`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L531) | `static inline int bfdec_resize ( bfdec_t * r , limb_t len )` |
| [`number\real\bfdec_rint`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L516) | `int bfdec_rint ( bfdec_t * r , int rnd_mode )` |
| [`number\real\bfdec_round`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L518) | `int bfdec_round ( bfdec_t * r , limb_t prec , bf_flags_t flags )` |
| [`number\real\bfdec_set`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L467) | `static inline int bfdec_set ( bfdec_t * r , const bfdec_t * a )` |
| [`number\real\bfdec_set_inf`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L463) | `static inline void bfdec_set_inf ( bfdec_t * r , int is_neg )` |
| [`number\real\bfdec_set_nan`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L455) | `static inline void bfdec_set_nan ( bfdec_t * r )` |
| [`number\real\bfdec_set_si`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L453) | `int bfdec_set_si ( bfdec_t * r , int64_t a )` |
| [`number\real\bfdec_set_ui`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L452) | `int bfdec_set_ui ( bfdec_t * r , uint64_t a )` |
| [`number\real\bfdec_set_zero`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L459) | `static inline void bfdec_set_zero ( bfdec_t * r , int is_neg )` |
| [`number\real\bfdec_sqrt`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L517) | `int bfdec_sqrt ( bfdec_t * r , const bfdec_t * a , limb_t prec , bf_flags_t flags )` |
| [`number\real\bfdec_sub`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L502) | `int bfdec_sub ( bfdec_t * r , const bfdec_t * a , const bfdec_t * b , limb_t prec , bf_flags_t flags )` |
| [`number\real\bfdec_to_f`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L525) | `int bfdec_to_f ( bf_t * r , const bfdec_t * a , limb_t prec , bf_flags_t flags )` |
| [`number\real\mp_add`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L393) | `limb_t mp_add ( limb_t * res , const limb_t * op1 , const limb_t * op2 , limb_t n , limb_t carry )` |
| [`number\real\mp_add_ui`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L395) | `limb_t mp_add_ui ( limb_t * tab , limb_t b , size_t n )` |
| [`number\real\mp_mul`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L390) | `int mp_mul ( bf_context_t * s , limb_t * result , const limb_t * op1 , limb_t op1_size , const limb_t * op2 , limb_t op2_size )` |
| [`number\real\mp_print_str`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L382) | `void mp_print_str ( const char * str , const limb_t * tab , limb_t n )` |
| [`number\real\mp_recip`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L397) | `int mp_recip ( bf_context_t * s , limb_t * tabr , const limb_t * taba , limb_t n )` |
| [`number\real\mp_sqrtrem`](../../third_party/lmx_c99_compact/vendor/libbf/libbf.h#L396) | `int mp_sqrtrem ( bf_context_t * s , limb_t * tabs , limb_t * taba , limb_t n )` |

<a id="library-numeric-extra-libtomfloat"></a>
## libtomfloat

Арифметика с плавающей точкой произвольной точности на целочисленных мантиссах LibTomMath.

[Справка библиотеки](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3) · [Каталог операций](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx)

### Пример

Сравнение нормализованных конечных mp_float 1 и 2 с одинаковой точностью.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_numeric_extra_libtomfloat\capi_48095c3c0ba9665c(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_a` | An initialized normalized mp\_float representing exactly 1. |
| `arg_b` | An initialized normalized mp\_float representing exactly 2 at the same precision. |

Условия примера:

- Use the retained LibTomMath ABI with this LibTomFloat build; prepare both values with successful library setters.
- The fixture clears both mp\_float values after comparison; the comparison does not transfer ownership.

В проверке примера ожидается: `-1`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`number\real\mpf_abs`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L63) | `int mpf_abs ( mp_float * a , mp_float * b )` |
| [`number\real\mpf_acos`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L97) | `int mpf_acos ( mp_float * a , mp_float * b )` |
| [`number\real\mpf_add`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L69) | `int mpf_add ( mp_float * a , mp_float * b , mp_float * c )` |
| [`number\real\mpf_add_d`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L75) | `int mpf_add_d ( mp_float * a , long b , mp_float * c )` |
| [`number\real\mpf_asin`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L98) | `int mpf_asin ( mp_float * a , mp_float * b )` |
| [`number\real\mpf_atan`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L99) | `int mpf_atan ( mp_float * a , mp_float * b )` |
| [`number\real\mpf_clear`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L27) | `void mpf_clear ( mp_float * a )` |
| [`number\real\mpf_clear_multi`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L30) | `void mpf_clear_multi ( mp_float * a , ... )` |
| [`number\real\mpf_cmp`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L81) | `int mpf_cmp ( mp_float * a , mp_float * b )` |
| [`number\real\mpf_cmp_d`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L82) | `int mpf_cmp_d ( mp_float * a , long b , int * res )` |
| [`number\real\mpf_const_0`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L43) | `int mpf_const_0 ( mp_float * a )` |
| [`number\real\mpf_const_1pi`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L56) | `int mpf_const_1pi ( mp_float * a )` |
| [`number\real\mpf_const_1r2`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L60) | `int mpf_const_1r2 ( mp_float * a )` |
| [`number\real\mpf_const_2pi`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L57) | `int mpf_const_2pi ( mp_float * a )` |
| [`number\real\mpf_const_2rpi`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L58) | `int mpf_const_2rpi ( mp_float * a )` |
| [`number\real\mpf_const_d`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L44) | `int mpf_const_d ( mp_float * a , long d )` |
| [`number\real\mpf_const_e`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L49) | `int mpf_const_e ( mp_float * a )` |
| [`number\real\mpf_const_l10e`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L51) | `int mpf_const_l10e ( mp_float * a )` |
| [`number\real\mpf_const_l2e`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L50) | `int mpf_const_l2e ( mp_float * a )` |
| [`number\real\mpf_const_le2`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L52) | `int mpf_const_le2 ( mp_float * a )` |
| [`number\real\mpf_const_ln_d`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L45) | `int mpf_const_ln_d ( mp_float * a , long b )` |
| [`number\real\mpf_const_pi`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L53) | `int mpf_const_pi ( mp_float * a )` |
| [`number\real\mpf_const_pi2`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L54) | `int mpf_const_pi2 ( mp_float * a )` |
| [`number\real\mpf_const_pi4`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L55) | `int mpf_const_pi4 ( mp_float * a )` |
| [`number\real\mpf_const_r2`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L59) | `int mpf_const_r2 ( mp_float * a )` |
| [`number\real\mpf_const_sqrt_d`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L46) | `int mpf_const_sqrt_d ( mp_float * a , long b )` |
| [`number\real\mpf_copy`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L34) | `int mpf_copy ( mp_float * src , mp_float * dest )` |
| [`number\real\mpf_cos`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L94) | `int mpf_cos ( mp_float * a , mp_float * b )` |
| [`number\real\mpf_div`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L72) | `int mpf_div ( mp_float * a , mp_float * b , mp_float * c )` |
| [`number\real\mpf_div_2`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L68) | `int mpf_div_2 ( mp_float * a , mp_float * b )` |
| [`number\real\mpf_div_d`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L78) | `int mpf_div_d ( mp_float * a , long b , mp_float * c )` |
| [`number\real\mpf_exch`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L35) | `void mpf_exch ( mp_float * a , mp_float * b )` |
| [`number\real\mpf_exp`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L86) | `int mpf_exp ( mp_float * a , mp_float * b )` |
| [`number\real\mpf_from_string`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L103) | `int mpf_from_string ( mp_float * a , const char * str , mp_digit radix )` |
| [`number\real\mpf_init`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L26) | `int mpf_init ( mp_float * a , long radix )` |
| [`number\real\mpf_init_copy`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L32) | `int mpf_init_copy ( mp_float * a , mp_float * b )` |
| [`number\real\mpf_init_multi`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L29) | `int mpf_init_multi ( long radix , mp_float * a , ... )` |
| [`number\real\mpf_inv`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L90) | `int mpf_inv ( mp_float * a , mp_float * b )` |
| [`number\real\mpf_invsqrt`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L89) | `int mpf_invsqrt ( mp_float * a , mp_float * b )` |
| [`number\real\mpf_iterations`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L40) | `int mpf_iterations ( mp_float * a )` |
| [`number\real\mpf_ln`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L88) | `int mpf_ln ( mp_float * a , mp_float * b )` |
| [`number\real\mpf_mul`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L71) | `int mpf_mul ( mp_float * a , mp_float * b , mp_float * c )` |
| [`number\real\mpf_mul_2`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L67) | `int mpf_mul_2 ( mp_float * a , mp_float * b )` |
| [`number\real\mpf_mul_d`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L77) | `int mpf_mul_d ( mp_float * a , long b , mp_float * c )` |
| [`number\real\mpf_neg`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L64) | `int mpf_neg ( mp_float * a , mp_float * b )` |
| [`number\real\mpf_normalize`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L38) | `int mpf_normalize ( mp_float * a )` |
| [`number\real\mpf_normalize_to`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L39) | `int mpf_normalize_to ( mp_float * a , long radix )` |
| [`number\real\mpf_pow`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L87) | `int mpf_pow ( mp_float * a , mp_float * b , mp_float * c )` |
| [`number\real\mpf_sin`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L95) | `int mpf_sin ( mp_float * a , mp_float * b )` |
| [`number\real\mpf_sqr`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L73) | `int mpf_sqr ( mp_float * a , mp_float * b )` |
| [`number\real\mpf_sqrt`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L91) | `int mpf_sqrt ( mp_float * a , mp_float * b )` |
| [`number\real\mpf_sub`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L70) | `int mpf_sub ( mp_float * a , mp_float * b , mp_float * c )` |
| [`number\real\mpf_sub_d`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L76) | `int mpf_sub_d ( mp_float * a , long b , mp_float * c )` |
| [`number\real\mpf_tan`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L96) | `int mpf_tan ( mp_float * a , mp_float * b )` |
| [`number\real\mpf_to_string`](../../third_party/lmx_c99_compact/vendor/libtomfloat/tomfloat.h#L102) | `char * mpf_to_string ( mp_float * a , mp_digit radix )` |

[Все группы операторов](../operators.ru.md)
