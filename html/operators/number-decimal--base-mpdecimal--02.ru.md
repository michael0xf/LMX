# mpdecimal — mpdecimal/libmpdec/mpdecimal.h.in: mpd_qsset_i32 … mpd_zerocoeff

[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)

Группа: `number\decimal`.

<a id="library-base-mpdecimal"></a>
## mpdecimal

Десятичная арифметика произвольной точности с явными контекстами округления и состояния. Значения создаются и освобождаются соответствующими операциями библиотеки.

[Справка библиотеки](../../docs/core_catalog/bindings/base_mpdecimal.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/base_mpdecimal.lm3) · [Каталог операций](../../docs/core_catalog/catalog/base_mpdecimal.lmx)

### Пример

Чтение основания арифметики.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_base_mpdecimal\capi_f065b1982630f0cd(request := activeRequest)
```

В проверке примера ожидается: `10`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/base_mpdecimal.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`number\decimal\mpd_qsset_i32`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L415) | `void mpd_qsset_i32 ( mpd_t * result , int32_t a , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qsset_i64`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L667) | `void mpd_qsset_i64 ( mpd_t * result , int64_t a , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qsset_ssize`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L414) | `void mpd_qsset_ssize ( mpd_t * result , mpd_ssize_t a , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qsset_u32`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L417) | `void mpd_qsset_u32 ( mpd_t * result , uint32_t a , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qsset_u64`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L668) | `void mpd_qsset_u64 ( mpd_t * result , uint64_t a , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qsset_uint`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L416) | `void mpd_qsset_uint ( mpd_t * result , mpd_uint_t a , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qsub`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L493) | `void mpd_qsub ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qsub_i32`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L495) | `void mpd_qsub_i32 ( mpd_t * result , const mpd_t * a , int32_t b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qsub_i64`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L524) | `void mpd_qsub_i64 ( mpd_t * result , const mpd_t * a , int64_t b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qsub_ssize`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L494) | `void mpd_qsub_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qsub_u32`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L497) | `void mpd_qsub_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qsub_u64`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L525) | `void mpd_qsub_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qsub_uint`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L496) | `void mpd_qsub_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_qtrunc`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L470) | `void mpd_qtrunc ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_quantize`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L638) | `void mpd_quantize ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_qxor`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L450) | `void mpd_qxor ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )` |
| [`number\decimal\mpd_radix`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L719) | `long mpd_radix ( void )` |
| [`number\decimal\mpd_realloc`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L782) | `void * mpd_realloc ( void * ptr , mpd_size_t nmemb , mpd_size_t size , uint8_t * err )` |
| [`number\decimal\mpd_reduce`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L640) | `void mpd_reduce ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )` |
| [`number\decimal\mpd_rem`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L641) | `void mpd_rem ( mpd_t * r , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_rem_near`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L642) | `void mpd_rem_near ( mpd_t * r , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_rescale`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L639) | `void mpd_rescale ( mpd_t * result , const mpd_t * a , mpd_ssize_t exp , mpd_context_t * ctx )` |
| [`number\decimal\mpd_resize`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L795) | `int mpd_resize ( mpd_t * result , mpd_ssize_t nwords , mpd_context_t * ctx )` |
| [`number\decimal\mpd_resize_zero`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L796) | `int mpd_resize_zero ( mpd_t * result , mpd_ssize_t nwords , mpd_context_t * ctx )` |
| [`number\decimal\mpd_rotate`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L590) | `void mpd_rotate ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_round_to_int`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L644) | `void mpd_round_to_int ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )` |
| [`number\decimal\mpd_round_to_intx`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L643) | `void mpd_round_to_intx ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )` |
| [`number\decimal\mpd_same_quantum`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L451) | `int mpd_same_quantum ( const mpd_t * a , const mpd_t * b )` |
| [`number\decimal\mpd_scaleb`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L591) | `void mpd_scaleb ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_set_const_data`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L748) | `void mpd_set_const_data ( mpd_t * result )` |
| [`number\decimal\mpd_set_dynamic`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L743) | `void mpd_set_dynamic ( mpd_t * result )` |
| [`number\decimal\mpd_set_dynamic_data`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L745) | `void mpd_set_dynamic_data ( mpd_t * result )` |
| [`number\decimal\mpd_set_flags`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L750) | `void mpd_set_flags ( mpd_t * result , uint8_t flags )` |
| [`number\decimal\mpd_set_i32`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L565) | `void mpd_set_i32 ( mpd_t * result , int32_t a , mpd_context_t * ctx )` |
| [`number\decimal\mpd_set_i64`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L569) | `void mpd_set_i64 ( mpd_t * result , int64_t a , mpd_context_t * ctx )` |
| [`number\decimal\mpd_set_infinity`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L738) | `void mpd_set_infinity ( mpd_t * result )` |
| [`number\decimal\mpd_set_negative`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L741) | `void mpd_set_negative ( mpd_t * result )` |
| [`number\decimal\mpd_set_positive`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L742) | `void mpd_set_positive ( mpd_t * result )` |
| [`number\decimal\mpd_set_qnan`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L739) | `void mpd_set_qnan ( mpd_t * result )` |
| [`number\decimal\mpd_set_shared_data`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L747) | `void mpd_set_shared_data ( mpd_t * result )` |
| [`number\decimal\mpd_set_sign`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L735) | `void mpd_set_sign ( mpd_t * result , uint8_t sign )` |
| [`number\decimal\mpd_set_snan`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L740) | `void mpd_set_snan ( mpd_t * result )` |
| [`number\decimal\mpd_set_ssize`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L564) | `void mpd_set_ssize ( mpd_t * result , mpd_ssize_t a , mpd_context_t * ctx )` |
| [`number\decimal\mpd_set_static`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L744) | `void mpd_set_static ( mpd_t * result )` |
| [`number\decimal\mpd_set_static_data`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L746) | `void mpd_set_static_data ( mpd_t * result )` |
| [`number\decimal\mpd_set_string`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L558) | `void mpd_set_string ( mpd_t * result , const char * s , mpd_context_t * ctx )` |
| [`number\decimal\mpd_set_u32`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L567) | `void mpd_set_u32 ( mpd_t * result , uint32_t a , mpd_context_t * ctx )` |
| [`number\decimal\mpd_set_u64`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L570) | `void mpd_set_u64 ( mpd_t * result , uint64_t a , mpd_context_t * ctx )` |
| [`number\decimal\mpd_set_uint`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L566) | `void mpd_set_uint ( mpd_t * result , mpd_uint_t a , mpd_context_t * ctx )` |
| [`number\decimal\mpd_setdigits`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L734) | `void mpd_setdigits ( mpd_t * result )` |
| [`number\decimal\mpd_seterror`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L394) | `void mpd_seterror ( mpd_t * result , uint32_t flags , uint32_t * status )` |
| [`number\decimal\mpd_setminalloc`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L268) | `void mpd_setminalloc ( mpd_ssize_t n )` |
| [`number\decimal\mpd_setspecial`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L396) | `void mpd_setspecial ( mpd_t * result , uint8_t sign , uint8_t type )` |
| [`number\decimal\mpd_sh_alloc`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L783) | `void * mpd_sh_alloc ( mpd_size_t struct_size , mpd_size_t nmemb , mpd_size_t size )` |
| [`number\decimal\mpd_shift`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L595) | `void mpd_shift ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_shiftl`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L592) | `void mpd_shiftl ( mpd_t * result , const mpd_t * a , mpd_ssize_t n , mpd_context_t * ctx )` |
| [`number\decimal\mpd_shiftn`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L594) | `void mpd_shiftn ( mpd_t * result , const mpd_t * a , mpd_ssize_t n , mpd_context_t * ctx )` |
| [`number\decimal\mpd_shiftr`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L593) | `mpd_uint_t mpd_shiftr ( mpd_t * result , const mpd_t * a , mpd_ssize_t n , mpd_context_t * ctx )` |
| [`number\decimal\mpd_sign`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L716) | `uint8_t mpd_sign ( const mpd_t * dec )` |
| [`number\decimal\mpd_signcpy`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L737) | `void mpd_signcpy ( mpd_t * result , const mpd_t * a )` |
| [`number\decimal\mpd_sizeinbase`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L533) | `size_t mpd_sizeinbase ( const mpd_t * a , uint32_t base )` |
| [`number\decimal\mpd_snprint_flags`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L381) | `int mpd_snprint_flags ( char * dest , int nmemb , uint32_t flags )` |
| [`number\decimal\mpd_sqrt`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L648) | `void mpd_sqrt ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )` |
| [`number\decimal\mpd_sset_i32`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L561) | `void mpd_sset_i32 ( mpd_t * result , int32_t a , mpd_context_t * ctx )` |
| [`number\decimal\mpd_sset_i64`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L669) | `void mpd_sset_i64 ( mpd_t * result , int64_t a , mpd_context_t * ctx )` |
| [`number\decimal\mpd_sset_ssize`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L560) | `void mpd_sset_ssize ( mpd_t * result , mpd_ssize_t a , mpd_context_t * ctx )` |
| [`number\decimal\mpd_sset_u32`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L563) | `void mpd_sset_u32 ( mpd_t * result , uint32_t a , mpd_context_t * ctx )` |
| [`number\decimal\mpd_sset_u64`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L670) | `void mpd_sset_u64 ( mpd_t * result , uint64_t a , mpd_context_t * ctx )` |
| [`number\decimal\mpd_sset_uint`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L562) | `void mpd_sset_uint ( mpd_t * result , mpd_uint_t a , mpd_context_t * ctx )` |
| [`number\decimal\mpd_sub`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L606) | `void mpd_sub ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_sub_i32`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L608) | `void mpd_sub_i32 ( mpd_t * result , const mpd_t * a , int32_t b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_sub_i64`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L653) | `void mpd_sub_i64 ( mpd_t * result , const mpd_t * a , int64_t b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_sub_ssize`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L607) | `void mpd_sub_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_sub_u32`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L610) | `void mpd_sub_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_sub_u64`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L654) | `void mpd_sub_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_sub_uint`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L609) | `void mpd_sub_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_to_eng`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L369) | `char * mpd_to_eng ( const mpd_t * dec , int fmt )` |
| [`number\decimal\mpd_to_eng_size`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L371) | `mpd_ssize_t mpd_to_eng_size ( char * * res , const mpd_t * dec , int fmt )` |
| [`number\decimal\mpd_to_sci`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L368) | `char * mpd_to_sci ( const mpd_t * dec , int fmt )` |
| [`number\decimal\mpd_to_sci_size`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L370) | `mpd_ssize_t mpd_to_sci_size ( char * * res , const mpd_t * dec , int fmt )` |
| [`number\decimal\mpd_trail_zeros`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L726) | `mpd_ssize_t mpd_trail_zeros ( const mpd_t * dec )` |
| [`number\decimal\mpd_trunc`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L645) | `void mpd_trunc ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )` |
| [`number\decimal\mpd_uint_zero`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L790) | `void mpd_uint_zero ( mpd_uint_t * dest , mpd_size_t len )` |
| [`number\decimal\mpd_validate_lconv`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L372) | `int mpd_validate_lconv ( mpd_spec_t * spec )` |
| [`number\decimal\mpd_version`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L76) | `const char * mpd_version ( void )` |
| [`number\decimal\mpd_word_digits`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L682) | `int mpd_word_digits ( mpd_uint_t word )` |
| [`number\decimal\mpd_xor`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L596) | `void mpd_xor ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )` |
| [`number\decimal\mpd_zerocoeff`](../../third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L398) | `void mpd_zerocoeff ( mpd_t * result )` |

[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)
