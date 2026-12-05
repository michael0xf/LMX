# mpdecimal — mpdecimal/libmpdec/mpdecimal.h.in: mpd_abs … mpd_qsqrt

[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)

Группа: `number\decimal`.

<a id="library-base-mpdecimal"></a>
## mpdecimal

Десятичная арифметика произвольной точности с явными контекстами округления и состояния. Значения создаются и освобождаются соответствующими операциями библиотеки.

[Справка библиотеки](../../docs/core_catalog/bindings/base_mpdecimal.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/base_mpdecimal.lm3) · [Каталог операций](../../docs/core_catalog/catalog/base_mpdecimal.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`number\decimal\mpd_abs`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L597) | `void mpd_abs ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )` |
| [`number\decimal\mpd_abs_uint`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L574) | `mpd_uint_t mpd_abs_uint ( const mpd_t * a , mpd_context_t * ctx )` |
| [`number\decimal\mpd_add`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L601) | `void mpd_add ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_add_i32`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L603) | `void mpd_add_i32 ( mpd_t * result , const mpd_t * a , int32_t b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_add_i64`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L651) | `void mpd_add_i64 ( mpd_t * result , const mpd_t * a , int64_t b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_add_ssize`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L602) | `void mpd_add_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_add_u32`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L605) | `void mpd_add_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_add_u64`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L652) | `void mpd_add_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_add_uint`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L604) | `void mpd_add_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_addstatus_raise`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L293) | `void mpd_addstatus_raise ( mpd_context_t * ctx , uint32_t flags )` |
| [`number\decimal\mpd_adjexp`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L678) | `mpd_ssize_t mpd_adjexp ( const mpd_t * dec )` |
| [`number\decimal\mpd_alloc`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L780) | `void * mpd_alloc ( mpd_size_t nmemb , mpd_size_t size )` |
| [`number\decimal\mpd_and`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L581) | `void mpd_and ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_arith_sign`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L718) | `int mpd_arith_sign ( const mpd_t * dec )` |
| [`number\decimal\mpd_as_uint128_triple`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L346) | `mpd_uint128_triple_t mpd_as_uint128_triple ( const mpd_t * a )` |
| [`number\decimal\mpd_basiccontext`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L273) | `void mpd_basiccontext ( mpd_context_t * ctx )` |
| [`number\decimal\mpd_calloc`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L781) | `void * mpd_calloc ( mpd_size_t nmemb , mpd_size_t size )` |
| [`number\decimal\mpd_callocfunc_em`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L778) | `void * mpd_callocfunc_em ( size_t nmemb , size_t size )` |
| [`number\decimal\mpd_canonical`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L583) | `void mpd_canonical ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )` |
| [`number\decimal\mpd_ceil`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L647) | `void mpd_ceil ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )` |
| [`number\decimal\mpd_check_nan`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L556) | `int mpd_check_nan ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )` |
| [`number\decimal\mpd_check_nans`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L557) | `int mpd_check_nans ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_class`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L436) | `const char * mpd_class ( const mpd_t * a , const mpd_context_t * ctx )` |
| [`number\decimal\mpd_clear_flags`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L749) | `void mpd_clear_flags ( mpd_t * result )` |
| [`number\decimal\mpd_cmp`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L598) | `int mpd_cmp ( const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_cmp_total`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L463) | `int mpd_cmp_total ( const mpd_t * a , const mpd_t * b )` |
| [`number\decimal\mpd_cmp_total_mag`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L464) | `int mpd_cmp_total_mag ( const mpd_t * a , const mpd_t * b )` |
| [`number\decimal\mpd_compare`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L599) | `int mpd_compare ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_compare_signal`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L600) | `int mpd_compare_signal ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_compare_total`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L465) | `int mpd_compare_total ( mpd_t * result , const mpd_t * a , const mpd_t * b )` |
| [`number\decimal\mpd_compare_total_mag`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L466) | `int mpd_compare_total_mag ( mpd_t * result , const mpd_t * a , const mpd_t * b )` |
| [`number\decimal\mpd_copy`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L582) | `void mpd_copy ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )` |
| [`number\decimal\mpd_copy_abs`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L584) | `void mpd_copy_abs ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )` |
| [`number\decimal\mpd_copy_flags`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L751) | `void mpd_copy_flags ( mpd_t * result , const mpd_t * a )` |
| [`number\decimal\mpd_copy_negate`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L585) | `void mpd_copy_negate ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )` |
| [`number\decimal\mpd_copy_sign`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L586) | `void mpd_copy_sign ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_defaultcontext`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L272) | `void mpd_defaultcontext ( mpd_context_t * ctx )` |
| [`number\decimal\mpd_del`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L788) | `void mpd_del ( mpd_t * dec )` |
| [`number\decimal\mpd_dflt_traphandler`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L266) | `void mpd_dflt_traphandler ( mpd_context_t * )` |
| [`number\decimal\mpd_digits_to_size`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L688) | `mpd_ssize_t mpd_digits_to_size ( mpd_ssize_t digits )` |
| [`number\decimal\mpd_div`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L611) | `void mpd_div ( mpd_t * q , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_div_i32`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L613) | `void mpd_div_i32 ( mpd_t * result , const mpd_t * a , int32_t b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_div_i64`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L655) | `void mpd_div_i64 ( mpd_t * result , const mpd_t * a , int64_t b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_div_ssize`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L612) | `void mpd_div_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_div_u32`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L615) | `void mpd_div_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_div_u64`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L656) | `void mpd_div_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_div_uint`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L614) | `void mpd_div_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_divint`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L617) | `void mpd_divint ( mpd_t * q , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_divmod`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L616) | `void mpd_divmod ( mpd_t * q , mpd_t * r , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_etiny`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L679) | `mpd_ssize_t mpd_etiny ( const mpd_context_t * ctx )` |
| [`number\decimal\mpd_etop`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L680) | `mpd_ssize_t mpd_etop ( const mpd_context_t * ctx )` |
| [`number\decimal\mpd_exp`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L618) | `void mpd_exp ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )` |
| [`number\decimal\mpd_exp_digits`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L690) | `int mpd_exp_digits ( mpd_ssize_t exp )` |
| [`number\decimal\mpd_export_u16`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L553) | `size_t mpd_export_u16 ( uint16_t * * rdata , size_t rlen , uint32_t base , const mpd_t * src , mpd_context_t * ctx )` |
| [`number\decimal\mpd_export_u32`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L554) | `size_t mpd_export_u32 ( uint32_t * * rdata , size_t rlen , uint32_t base , const mpd_t * src , mpd_context_t * ctx )` |
| [`number\decimal\mpd_finalize`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L555) | `void mpd_finalize ( mpd_t * result , mpd_context_t * ctx )` |
| [`number\decimal\mpd_floor`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L646) | `void mpd_floor ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )` |
| [`number\decimal\mpd_fma`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L619) | `void mpd_fma ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_t * c , mpd_context_t * ctx )` |
| [`number\decimal\mpd_format`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L550) | `char * mpd_format ( const mpd_t * dec , const char * fmt , mpd_context_t * ctx )` |
| [`number\decimal\mpd_fprint`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L386) | `void mpd_fprint ( FILE * file , const mpd_t * dec )` |
| [`number\decimal\mpd_from_uint128_triple`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L345) | `int mpd_from_uint128_triple ( mpd_t * result , const mpd_uint128_triple_t * triple , uint32_t * status )` |
| [`number\decimal\mpd_get_i32`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L575) | `int32_t mpd_get_i32 ( const mpd_t * a , mpd_context_t * ctx )` |
| [`number\decimal\mpd_get_i64`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L578) | `int64_t mpd_get_i64 ( const mpd_t * a , mpd_context_t * ctx )` |
| [`number\decimal\mpd_get_ssize`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L572) | `mpd_ssize_t mpd_get_ssize ( const mpd_t * a , mpd_context_t * ctx )` |
| [`number\decimal\mpd_get_u32`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L576) | `uint32_t mpd_get_u32 ( const mpd_t * a , mpd_context_t * ctx )` |
| [`number\decimal\mpd_get_u64`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L579) | `uint64_t mpd_get_u64 ( const mpd_t * a , mpd_context_t * ctx )` |
| [`number\decimal\mpd_get_uint`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L573) | `mpd_uint_t mpd_get_uint ( const mpd_t * a , mpd_context_t * ctx )` |
| [`number\decimal\mpd_getclamp`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L282) | `int mpd_getclamp ( const mpd_context_t * ctx )` |
| [`number\decimal\mpd_getcr`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L283) | `int mpd_getcr ( const mpd_context_t * ctx )` |
| [`number\decimal\mpd_getemax`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L277) | `mpd_ssize_t mpd_getemax ( const mpd_context_t * ctx )` |
| [`number\decimal\mpd_getemin`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L278) | `mpd_ssize_t mpd_getemin ( const mpd_context_t * ctx )` |
| [`number\decimal\mpd_getprec`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L276) | `mpd_ssize_t mpd_getprec ( const mpd_context_t * ctx )` |
| [`number\decimal\mpd_getround`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L279) | `int mpd_getround ( const mpd_context_t * ctx )` |
| [`number\decimal\mpd_getstatus`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L281) | `uint32_t mpd_getstatus ( const mpd_context_t * ctx )` |
| [`number\decimal\mpd_gettraps`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L280) | `uint32_t mpd_gettraps ( const mpd_context_t * ctx )` |
| [`number\decimal\mpd_ieee_context`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L274) | `int mpd_ieee_context ( mpd_context_t * ctx , int bits )` |
| [`number\decimal\mpd_import_u16`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L551) | `void mpd_import_u16 ( mpd_t * result , const uint16_t * srcdata , size_t srclen , uint8_t srcsign , uint32_t base , mpd_context_t * ctx )` |
| [`number\decimal\mpd_import_u32`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L552) | `void mpd_import_u32 ( mpd_t * result , const uint32_t * srcdata , size_t srclen , uint8_t srcsign , uint32_t base , mpd_context_t * ctx )` |
| [`number\decimal\mpd_init`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L269) | `void mpd_init ( mpd_context_t * ctx , mpd_ssize_t prec )` |
| [`number\decimal\mpd_invert`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L587) | `void mpd_invert ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )` |
| [`number\decimal\mpd_invroot`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L649) | `void mpd_invroot ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )` |
| [`number\decimal\mpd_iscanonical`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L691) | `int mpd_iscanonical ( const mpd_t * dec )` |
| [`number\decimal\mpd_isconst_data`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L725) | `int mpd_isconst_data ( const mpd_t * dec )` |
| [`number\decimal\mpd_isdynamic`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L720) | `int mpd_isdynamic ( const mpd_t * dec )` |
| [`number\decimal\mpd_isdynamic_data`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L722) | `int mpd_isdynamic_data ( const mpd_t * dec )` |
| [`number\decimal\mpd_iseven`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L714) | `int mpd_iseven ( const mpd_t * dec )` |
| [`number\decimal\mpd_isfinite`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L692) | `int mpd_isfinite ( const mpd_t * dec )` |
| [`number\decimal\mpd_isinfinite`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L693) | `int mpd_isinfinite ( const mpd_t * dec )` |
| [`number\decimal\mpd_isinteger`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L694) | `int mpd_isinteger ( const mpd_t * dec )` |
| [`number\decimal\mpd_isnan`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L695) | `int mpd_isnan ( const mpd_t * dec )` |
| [`number\decimal\mpd_isnegative`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L696) | `int mpd_isnegative ( const mpd_t * dec )` |
| [`number\decimal\mpd_isnormal`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L705) | `int mpd_isnormal ( const mpd_t * dec , const mpd_context_t * ctx )` |
| [`number\decimal\mpd_isodd`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L712) | `int mpd_isodd ( const mpd_t * dec )` |
| [`number\decimal\mpd_isoddcoeff`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L710) | `int mpd_isoddcoeff ( const mpd_t * dec )` |
| [`number\decimal\mpd_isoddword`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L708) | `int mpd_isoddword ( mpd_uint_t word )` |
| [`number\decimal\mpd_ispositive`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L697) | `int mpd_ispositive ( const mpd_t * dec )` |
| [`number\decimal\mpd_isqnan`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L698) | `int mpd_isqnan ( const mpd_t * dec )` |
| [`number\decimal\mpd_isshared_data`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L724) | `int mpd_isshared_data ( const mpd_t * dec )` |
| [`number\decimal\mpd_issigned`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L699) | `int mpd_issigned ( const mpd_t * dec )` |
| [`number\decimal\mpd_issnan`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L700) | `int mpd_issnan ( const mpd_t * dec )` |
| [`number\decimal\mpd_isspecial`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L701) | `int mpd_isspecial ( const mpd_t * dec )` |
| [`number\decimal\mpd_isstatic`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L721) | `int mpd_isstatic ( const mpd_t * dec )` |
| [`number\decimal\mpd_isstatic_data`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L723) | `int mpd_isstatic_data ( const mpd_t * dec )` |
| [`number\decimal\mpd_issubnormal`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L706) | `int mpd_issubnormal ( const mpd_t * dec , const mpd_context_t * ctx )` |
| [`number\decimal\mpd_iszero`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L702) | `int mpd_iszero ( const mpd_t * dec )` |
| [`number\decimal\mpd_iszerocoeff`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L704) | `int mpd_iszerocoeff ( const mpd_t * dec )` |
| [`number\decimal\mpd_ln`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L620) | `void mpd_ln ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )` |
| [`number\decimal\mpd_log10`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L621) | `void mpd_log10 ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )` |
| [`number\decimal\mpd_logb`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L588) | `void mpd_logb ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )` |
| [`number\decimal\mpd_lsd`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L686) | `mpd_uint_t mpd_lsd ( mpd_uint_t word )` |
| [`number\decimal\mpd_lsnprint_flags`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L382) | `int mpd_lsnprint_flags ( char * dest , int nmemb , uint32_t flags , const char * flag_string [ ] )` |
| [`number\decimal\mpd_lsnprint_signals`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L383) | `int mpd_lsnprint_signals ( char * dest , int nmemb , uint32_t flags , const char * signal_string [ ] )` |
| [`number\decimal\mpd_max`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L622) | `void mpd_max ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_max_mag`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L623) | `void mpd_max_mag ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_maxcoeff`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L559) | `void mpd_maxcoeff ( mpd_t * result , mpd_context_t * ctx )` |
| [`number\decimal\mpd_maxcontext`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L271) | `void mpd_maxcontext ( mpd_context_t * ctx )` |
| [`number\decimal\mpd_min`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L624) | `void mpd_min ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_min_mag`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L625) | `void mpd_min_mag ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_minalloc`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L793) | `void mpd_minalloc ( mpd_t * result )` |
| [`number\decimal\mpd_minus`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L626) | `void mpd_minus ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )` |
| [`number\decimal\mpd_msd`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L684) | `mpd_uint_t mpd_msd ( mpd_uint_t word )` |
| [`number\decimal\mpd_msword`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L681) | `mpd_uint_t mpd_msword ( const mpd_t * dec )` |
| [`number\decimal\mpd_mul`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L627) | `void mpd_mul ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_mul_i32`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L629) | `void mpd_mul_i32 ( mpd_t * result , const mpd_t * a , int32_t b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_mul_i64`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L657) | `void mpd_mul_i64 ( mpd_t * result , const mpd_t * a , int64_t b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_mul_ssize`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L628) | `void mpd_mul_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_mul_u32`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L631) | `void mpd_mul_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_mul_u64`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L658) | `void mpd_mul_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_mul_uint`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L630) | `void mpd_mul_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_new`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L786) | `mpd_t * mpd_new ( mpd_context_t * ctx )` |
| [`number\decimal\mpd_next_minus`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L632) | `void mpd_next_minus ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )` |
| [`number\decimal\mpd_next_plus`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L633) | `void mpd_next_plus ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )` |
| [`number\decimal\mpd_next_toward`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L634) | `void mpd_next_toward ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_or`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L589) | `void mpd_or ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_parse_fmt_str`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L373) | `int mpd_parse_fmt_str ( mpd_spec_t * spec , const char * fmt , int caps )` |
| [`number\decimal\mpd_plus`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L635) | `void mpd_plus ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )` |
| [`number\decimal\mpd_pow`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L636) | `void mpd_pow ( mpd_t * result , const mpd_t * base , const mpd_t * exp , mpd_context_t * ctx )` |
| [`number\decimal\mpd_powmod`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L637) | `void mpd_powmod ( mpd_t * result , const mpd_t * base , const mpd_t * exp , const mpd_t * mod , mpd_context_t * ctx )` |
| [`number\decimal\mpd_print`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L387) | `void mpd_print ( const mpd_t * dec )` |
| [`number\decimal\mpd_qabs`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L474) | `void mpd_qabs ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qabs_uint`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L422) | `mpd_uint_t mpd_qabs_uint ( const mpd_t * dec , uint32_t * status )` |
| [`number\decimal\mpd_qadd`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L488) | `void mpd_qadd ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qadd_i32`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L490) | `void mpd_qadd_i32 ( mpd_t * result , const mpd_t * a , int32_t b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qadd_i64`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L522) | `void mpd_qadd_i64 ( mpd_t * result , const mpd_t * a , int64_t b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qadd_ssize`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L489) | `void mpd_qadd_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qadd_u32`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L492) | `void mpd_qadd_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qadd_u64`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L523) | `void mpd_qadd_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qadd_uint`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L491) | `void mpd_qadd_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qand`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L445) | `void mpd_qand ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qceil`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L472) | `void mpd_qceil ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qcheck_nan`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L432) | `int mpd_qcheck_nan ( mpd_t * nanresult , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qcheck_nans`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L433) | `int mpd_qcheck_nans ( mpd_t * nanresult , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qcmp`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L460) | `int mpd_qcmp ( const mpd_t * a , const mpd_t * b , uint32_t * status )` |
| [`number\decimal\mpd_qcompare`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L461) | `int mpd_qcompare ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qcompare_signal`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L462) | `int mpd_qcompare_signal ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qcopy`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L438) | `int mpd_qcopy ( mpd_t * result , const mpd_t * a , uint32_t * status )` |
| [`number\decimal\mpd_qcopy_abs`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L441) | `int mpd_qcopy_abs ( mpd_t * result , const mpd_t * a , uint32_t * status )` |
| [`number\decimal\mpd_qcopy_cxx`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L439) | `int mpd_qcopy_cxx ( mpd_t * result , const mpd_t * a )` |
| [`number\decimal\mpd_qcopy_negate`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L442) | `int mpd_qcopy_negate ( mpd_t * result , const mpd_t * a , uint32_t * status )` |
| [`number\decimal\mpd_qcopy_sign`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L443) | `int mpd_qcopy_sign ( mpd_t * result , const mpd_t * a , const mpd_t * b , uint32_t * status )` |
| [`number\decimal\mpd_qdiv`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L504) | `void mpd_qdiv ( mpd_t * q , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qdiv_i32`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L506) | `void mpd_qdiv_i32 ( mpd_t * result , const mpd_t * a , int32_t b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qdiv_i64`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L528) | `void mpd_qdiv_i64 ( mpd_t * result , const mpd_t * a , int64_t b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qdiv_ssize`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L505) | `void mpd_qdiv_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qdiv_u32`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L508) | `void mpd_qdiv_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qdiv_u64`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L529) | `void mpd_qdiv_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qdiv_uint`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L507) | `void mpd_qdiv_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qdivint`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L509) | `void mpd_qdivint ( mpd_t * q , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qdivmod`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L512) | `void mpd_qdivmod ( mpd_t * q , mpd_t * r , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qexp`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L515) | `void mpd_qexp ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qexport_u16`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L540) | `size_t mpd_qexport_u16 ( uint16_t * * rdata , size_t rlen , uint32_t base , const mpd_t * src , uint32_t * status )` |
| [`number\decimal\mpd_qexport_u32`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L542) | `size_t mpd_qexport_u32 ( uint32_t * * rdata , size_t rlen , uint32_t base , const mpd_t * src , uint32_t * status )` |
| [`number\decimal\mpd_qfinalize`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L434) | `void mpd_qfinalize ( mpd_t * result , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qfloor`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L471) | `void mpd_qfloor ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qfma`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L503) | `void mpd_qfma ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_t * c , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qformat`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L375) | `char * mpd_qformat ( const mpd_t * dec , const char * fmt , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qformat_spec`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L374) | `char * mpd_qformat_spec ( const mpd_t * dec , const mpd_spec_t * spec , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qget_i32`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L424) | `int32_t mpd_qget_i32 ( const mpd_t * dec , uint32_t * status )` |
| [`number\decimal\mpd_qget_i64`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L427) | `int64_t mpd_qget_i64 ( const mpd_t * dec , uint32_t * status )` |
| [`number\decimal\mpd_qget_ssize`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L420) | `mpd_ssize_t mpd_qget_ssize ( const mpd_t * dec , uint32_t * status )` |
| [`number\decimal\mpd_qget_u32`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L425) | `uint32_t mpd_qget_u32 ( const mpd_t * dec , uint32_t * status )` |
| [`number\decimal\mpd_qget_u64`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L428) | `uint64_t mpd_qget_u64 ( const mpd_t * dec , uint32_t * status )` |
| [`number\decimal\mpd_qget_uint`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L421) | `mpd_uint_t mpd_qget_uint ( const mpd_t * dec , uint32_t * status )` |
| [`number\decimal\mpd_qimport_u16`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L534) | `void mpd_qimport_u16 ( mpd_t * result , const uint16_t * srcdata , size_t srclen , uint8_t srcsign , uint32_t srcbase , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qimport_u32`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L537) | `void mpd_qimport_u32 ( mpd_t * result , const uint32_t * srcdata , size_t srclen , uint8_t srcsign , uint32_t srcbase , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qinvert`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L446) | `void mpd_qinvert ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qinvroot`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L520) | `void mpd_qinvroot ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qln`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L517) | `void mpd_qln ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qln10`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L516) | `void mpd_qln10 ( mpd_t * result , mpd_ssize_t prec , uint32_t * status )` |
| [`number\decimal\mpd_qlog10`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L518) | `void mpd_qlog10 ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qlogb`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L447) | `void mpd_qlogb ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qmax`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L475) | `void mpd_qmax ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qmax_mag`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L476) | `void mpd_qmax_mag ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qmaxcoeff`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L399) | `void mpd_qmaxcoeff ( mpd_t * result , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qmin`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L477) | `void mpd_qmin ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qmin_mag`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L478) | `void mpd_qmin_mag ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qminus`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L479) | `void mpd_qminus ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qmul`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L498) | `void mpd_qmul ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qmul_i32`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L500) | `void mpd_qmul_i32 ( mpd_t * result , const mpd_t * a , int32_t b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qmul_i64`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L526) | `void mpd_qmul_i64 ( mpd_t * result , const mpd_t * a , int64_t b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qmul_ssize`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L499) | `void mpd_qmul_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qmul_u32`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L502) | `void mpd_qmul_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qmul_u64`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L527) | `void mpd_qmul_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qmul_uint`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L501) | `void mpd_qmul_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qncopy`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L440) | `mpd_t * mpd_qncopy ( const mpd_t * a )` |
| [`number\decimal\mpd_qnew`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L785) | `mpd_t * mpd_qnew ( void )` |
| [`number\decimal\mpd_qnew_size`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L787) | `mpd_t * mpd_qnew_size ( mpd_ssize_t nwords )` |
| [`number\decimal\mpd_qnext_minus`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L481) | `void mpd_qnext_minus ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qnext_plus`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L482) | `void mpd_qnext_plus ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qnext_toward`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L483) | `void mpd_qnext_toward ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qor`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L448) | `void mpd_qor ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qplus`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L480) | `void mpd_qplus ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qpow`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L513) | `void mpd_qpow ( mpd_t * result , const mpd_t * base , const mpd_t * exp , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qpowmod`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L514) | `void mpd_qpowmod ( mpd_t * result , const mpd_t * base , const mpd_t * exp , const mpd_t * mod , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qquantize`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L484) | `void mpd_qquantize ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qreduce`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L487) | `void mpd_qreduce ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qrem`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L510) | `void mpd_qrem ( mpd_t * r , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qrem_near`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L511) | `void mpd_qrem_near ( mpd_t * r , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qrescale`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L485) | `void mpd_qrescale ( mpd_t * result , const mpd_t * a , mpd_ssize_t exp , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qrescale_fmt`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L486) | `void mpd_qrescale_fmt ( mpd_t * result , const mpd_t * a , mpd_ssize_t exp , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qresize`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L791) | `int mpd_qresize ( mpd_t * result , mpd_ssize_t nwords , uint32_t * status )` |
| [`number\decimal\mpd_qresize_zero`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L792) | `int mpd_qresize_zero ( mpd_t * result , mpd_ssize_t nwords , uint32_t * status )` |
| [`number\decimal\mpd_qrotate`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L453) | `void mpd_qrotate ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qround_to_int`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L469) | `void mpd_qround_to_int ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qround_to_intx`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L468) | `void mpd_qround_to_intx ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qscaleb`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L449) | `void mpd_qscaleb ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qset_i32`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L403) | `void mpd_qset_i32 ( mpd_t * result , int32_t a , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qset_i64`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L407) | `void mpd_qset_i64 ( mpd_t * result , int64_t a , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qset_i64_exact`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L409) | `void mpd_qset_i64_exact ( mpd_t * result , int64_t a , uint32_t * status )` |
| [`number\decimal\mpd_qset_ssize`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L402) | `void mpd_qset_ssize ( mpd_t * result , mpd_ssize_t a , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qset_string`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L390) | `void mpd_qset_string ( mpd_t * dec , const char * s , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qset_string_exact`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L391) | `void mpd_qset_string_exact ( mpd_t * dec , const char * s , uint32_t * status )` |
| [`number\decimal\mpd_qset_u32`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L405) | `void mpd_qset_u32 ( mpd_t * result , uint32_t a , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qset_u64`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L408) | `void mpd_qset_u64 ( mpd_t * result , uint64_t a , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qset_u64_exact`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L410) | `void mpd_qset_u64_exact ( mpd_t * result , uint64_t a , uint32_t * status )` |
| [`number\decimal\mpd_qset_uint`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L404) | `void mpd_qset_uint ( mpd_t * result , mpd_uint_t a , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qsetclamp`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L291) | `int mpd_qsetclamp ( mpd_context_t * ctx , int c )` |
| [`number\decimal\mpd_qsetcr`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L292) | `int mpd_qsetcr ( mpd_context_t * ctx , int c )` |
| [`number\decimal\mpd_qsetemax`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L286) | `int mpd_qsetemax ( mpd_context_t * ctx , mpd_ssize_t emax )` |
| [`number\decimal\mpd_qsetemin`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L287) | `int mpd_qsetemin ( mpd_context_t * ctx , mpd_ssize_t emin )` |
| [`number\decimal\mpd_qsetprec`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L285) | `int mpd_qsetprec ( mpd_context_t * ctx , mpd_ssize_t prec )` |
| [`number\decimal\mpd_qsetround`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L288) | `int mpd_qsetround ( mpd_context_t * ctx , int newround )` |
| [`number\decimal\mpd_qsetstatus`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L290) | `int mpd_qsetstatus ( mpd_context_t * ctx , uint32_t flags )` |
| [`number\decimal\mpd_qsettraps`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L289) | `int mpd_qsettraps ( mpd_context_t * ctx , uint32_t flags )` |
| [`number\decimal\mpd_qshift`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L457) | `void mpd_qshift ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qshiftl`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L454) | `int mpd_qshiftl ( mpd_t * result , const mpd_t * a , mpd_ssize_t n , uint32_t * status )` |
| [`number\decimal\mpd_qshiftn`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L458) | `void mpd_qshiftn ( mpd_t * result , const mpd_t * a , mpd_ssize_t n , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qshiftr`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L455) | `mpd_uint_t mpd_qshiftr ( mpd_t * result , const mpd_t * a , mpd_ssize_t n , uint32_t * status )` |
| [`number\decimal\mpd_qshiftr_inplace`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L456) | `mpd_uint_t mpd_qshiftr_inplace ( mpd_t * result , mpd_ssize_t n )` |
| [`number\decimal\mpd_qsqrt`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L519) | `void mpd_qsqrt ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )` |

[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)
