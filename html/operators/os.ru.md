# Операционная система

[Все группы операторов](../operators.ru.md)

Группа: `os`.

## Связанные группы

- [Память](os-memory.ru.md) — `os\memory`.
- [Пути файловой системы](os-path.ru.md) — `os\path`.
- [Потоки и синхронизация](os-thread.ru.md) — `os\thread`.
- [Время](os-time.ru.md) — `os\time`.

## Библиотеки

- [gb](#library-bundles-extra-gb)
- [APR](#library-platform-extra-apr)
- [APR-util](#library-platform-extra-apr-util)
- [SDL3](#library-platform-extra-sdl3)

<a id="library-bundles-extra-gb"></a>
## gb

C-утилиты памяти, строк, контейнеров и платформенных служб. Учитываются точный профиль платформы и владелец каждой выделенной области.

[Справка библиотеки](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) · [Каталог операций](../../docs/core_catalog/catalog/bundles_extra_gb.lmx)

### Пример

Преобразование ASCII-буквы A в код строчной буквы.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_bundles_extra_gb\capi_c74dca6e262e96e0(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `c` | `65` — The native char value 65, ASCII A. |

Условия примера:

- This fixture uses the ASCII execution character set of the supported build profile.

В проверке примера ожидается: `97`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`os\gb_affinity_destroy`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1050) | `GB_DEF void gb_affinity_destroy ( gbAffinity * a )` |
| [`os\gb_affinity_init`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1049) | `GB_DEF void gb_affinity_init ( gbAffinity * a )` |
| [`os\gb_affinity_set`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1051) | `GB_DEF b32 gb_affinity_set ( gbAffinity * a , isize core , isize thread )` |
| [`os\gb_affinity_thread_count_for_core`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1052) | `GB_DEF isize gb_affinity_thread_count_for_core ( gbAffinity * a , isize core )` |
| [`os\gb_align_forward`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L801) | `GB_DEF void * gb_align_forward ( void * ptr , isize alignment )` |
| [`os\gb_assert_handler`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L788) | `GB_DEF void gb_assert_handler ( char const * prefix , char const * condition , char const * file , i32 line , char const * msg , ... )` |
| [`os\gb_binary_search`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1338) | `GB_DEF isize gb_binary_search ( void const * base , isize count , isize size , void const * key , gbCompareProc compare_proc )` |
| [`os\gb_char_first_occurence`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1381) | `GB_DEF char const * gb_char_first_occurence ( char const * str , char c )` |
| [`os\gb_char_is_alpha`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1357) | `GB_DEF b32 gb_char_is_alpha ( char c )` |
| [`os\gb_char_is_alphanumeric`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1358) | `GB_DEF b32 gb_char_is_alphanumeric ( char c )` |
| [`os\gb_char_is_digit`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1355) | `GB_DEF b32 gb_char_is_digit ( char c )` |
| [`os\gb_char_is_hex_digit`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1356) | `GB_DEF b32 gb_char_is_hex_digit ( char c )` |
| [`os\gb_char_is_space`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1354) | `GB_DEF b32 gb_char_is_space ( char c )` |
| [`os\gb_char_last_occurence`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1382) | `GB_DEF char const * gb_char_last_occurence ( char const * str , char c )` |
| [`os\gb_char_to_lower`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1352) | `GB_DEF char gb_char_to_lower ( char c )` |
| [`os\gb_char_to_upper`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1353) | `GB_DEF char gb_char_to_upper ( char c )` |
| [`os\gb_count_set_bits`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2157) | `GB_DEF isize gb_count_set_bits ( u64 mask )` |
| [`os\gb_default_resize_align`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1138) | `GB_DEF void * gb_default_resize_align ( gbAllocator a , void * ptr , isize old_size , isize new_size , isize alignment )` |
| [`os\gb_digit_to_int`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1359) | `GB_DEF i32 gb_digit_to_int ( char c )` |
| [`os\gb_dll_load`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2107) | `GB_DEF gbDllHandle gb_dll_load ( char const * filepath )` |
| [`os\gb_dll_proc_address`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2109) | `GB_DEF gbDllProc gb_dll_proc_address ( gbDllHandle dll , char const * proc_name )` |
| [`os\gb_dll_unload`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2108) | `GB_DEF void gb_dll_unload ( gbDllHandle dll )` |
| [`os\gb_endian_swap16`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2153) | `GB_DEF u16 gb_endian_swap16 ( u16 i )` |
| [`os\gb_endian_swap32`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2154) | `GB_DEF u32 gb_endian_swap32 ( u32 i )` |
| [`os\gb_endian_swap64`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2155) | `GB_DEF u64 gb_endian_swap64 ( u64 i )` |
| [`os\gb_exit`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2148) | `GB_DEF void gb_exit ( u32 code )` |
| [`os\gb_hex_digit_to_int`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1360) | `GB_DEF i32 gb_hex_digit_to_int ( char c )` |
| [`os\gb_i64_to_str`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1392) | `GB_DEF void gb_i64_to_str ( i64 value , char * string , i32 base )` |
| [`os\gb_is_power_of_two`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L799) | `GB_DEF b32 gb_is_power_of_two ( isize x )` |
| [`os\gb_key_state_update`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2314) | `GB_DEF void gb_key_state_update ( gbKeyState * s , b32 is_down )` |
| [`os\gb_lfence`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L917) | `GB_DEF void gb_lfence ( void )` |
| [`os\gb_mfence`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L915) | `GB_DEF void gb_mfence ( void )` |
| [`os\gb_platform_destroy`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2509) | `GB_DEF void gb_platform_destroy ( gbPlatform * p )` |
| [`os\gb_platform_display`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2508) | `GB_DEF void gb_platform_display ( gbPlatform * p )` |
| [`os\gb_platform_get_clipboard_text`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2515) | `GB_DEF char * gb_platform_get_clipboard_text ( gbPlatform * p , gbAllocator a )` |
| [`os\gb_platform_has_clipboard_text`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2513) | `GB_DEF b32 gb_platform_has_clipboard_text ( gbPlatform * p )` |
| [`os\gb_platform_hide_window`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2522) | `GB_DEF void gb_platform_hide_window ( gbPlatform * p )` |
| [`os\gb_platform_init_with_opengl`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2506) | `GB_DEF b32 gb_platform_init_with_opengl ( gbPlatform * p , char const * window_title , i32 width , i32 height , u32 window_flags , i32 major , i32 minor , b32 core , b32 compatible )` |
| [`os\gb_platform_init_with_software`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2504) | `GB_DEF b32 gb_platform_init_with_software ( gbPlatform * p , char const * window_title , i32 width , i32 height , u32 window_flags )` |
| [`os\gb_platform_make_opengl_context_current`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2520) | `GB_DEF void gb_platform_make_opengl_context_current ( gbPlatform * p )` |
| [`os\gb_platform_set_clipboard_text`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2514) | `GB_DEF void gb_platform_set_clipboard_text ( gbPlatform * p , char const * str )` |
| [`os\gb_platform_set_controller_vibration`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2512) | `GB_DEF void gb_platform_set_controller_vibration ( gbPlatform * p , isize index , f32 left_motor , f32 right_motor )` |
| [`os\gb_platform_set_mouse_position`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2511) | `GB_DEF void gb_platform_set_mouse_position ( gbPlatform * p , i32 x , i32 y )` |
| [`os\gb_platform_set_window_position`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2516) | `GB_DEF void gb_platform_set_window_position ( gbPlatform * p , i32 x , i32 y )` |
| [`os\gb_platform_set_window_title`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2517) | `GB_DEF void gb_platform_set_window_title ( gbPlatform * p , char const * title , ... ) GB_PRINTF_ARGS ( 2 )` |
| [`os\gb_platform_show_cursor`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2510) | `GB_DEF void gb_platform_show_cursor ( gbPlatform * p , b32 show )` |
| [`os\gb_platform_show_window`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2521) | `GB_DEF void gb_platform_show_window ( gbPlatform * p )` |
| [`os\gb_platform_toggle_borderless`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2519) | `GB_DEF void gb_platform_toggle_borderless ( gbPlatform * p )` |
| [`os\gb_platform_toggle_fullscreen`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2518) | `GB_DEF void gb_platform_toggle_fullscreen ( gbPlatform * p , b32 fullscreen_desktop )` |
| [`os\gb_platform_update`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2507) | `GB_DEF void gb_platform_update ( gbPlatform * p )` |
| [`os\gb_pointer_add`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L803) | `GB_DEF void * gb_pointer_add ( void * ptr , isize bytes )` |
| [`os\gb_pointer_add_const`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L805) | `GB_DEF void const * gb_pointer_add_const ( void const * ptr , isize bytes )` |
| [`os\gb_pointer_diff`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L807) | `GB_DEF isize gb_pointer_diff ( void const * begin , void const * end )` |
| [`os\gb_pointer_sub`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L804) | `GB_DEF void * gb_pointer_sub ( void * ptr , isize bytes )` |
| [`os\gb_pointer_sub_const`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L806) | `GB_DEF void const * gb_pointer_sub_const ( void const * ptr , isize bytes )` |
| [`os\gb_rdtsc`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2118) | `GB_DEF u64 gb_rdtsc ( void )` |
| [`os\gb_reverse`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1344) | `GB_DEF void gb_reverse ( void * base , isize count , isize size )` |
| [`os\gb_scratch_allocator`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1288) | `GB_DEF gbAllocator gb_scratch_allocator ( gbScratchMemory * s )` |
| [`os\gb_scratch_allocator_proc`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1289) | `extern void * gb_scratch_allocator_proc ( void * allocator_data , gbAllocationType type , isize size , isize alignment , void * old_memory , isize old_size , u64 flags )` |
| [`os\gb_scratch_memory_init`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1283) | `GB_DEF void gb_scratch_memory_init ( gbScratchMemory * s , void * start , isize size )` |
| [`os\gb_scratch_memory_is_in_use`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1284) | `GB_DEF b32 gb_scratch_memory_is_in_use ( gbScratchMemory * s , void * ptr )` |
| [`os\gb_set_env`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2150) | `GB_DEF void gb_set_env ( char const * name , char const * value )` |
| [`os\gb_sfence`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L916) | `GB_DEF void gb_sfence ( void )` |
| [`os\gb_shuffle`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1341) | `GB_DEF void gb_shuffle ( void * base , isize count , isize size )` |
| [`os\gb_sleep_ms`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2121) | `GB_DEF void gb_sleep_ms ( u32 ms )` |
| [`os\gb_temp_arena_memory_begin`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1187) | `GB_DEF gbTempArenaMemory gb_temp_arena_memory_begin ( gbArena * arena )` |
| [`os\gb_temp_arena_memory_end`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1188) | `GB_DEF void gb_temp_arena_memory_end ( gbTempArenaMemory tmp_mem )` |
| [`os\gb_u64_to_str`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1393) | `GB_DEF void gb_u64_to_str ( u64 value , char * string , i32 base )` |
| [`os\gb_ucs2_to_utf8`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1408) | `GB_DEF u8 * gb_ucs2_to_utf8 ( u8 * buffer , isize len , u16 const * str )` |
| [`os\gb_ucs2_to_utf8_buf`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1410) | `GB_DEF u8 * gb_ucs2_to_utf8_buf ( u16 const * str )` |
| [`os\gb_unset_env`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2151) | `GB_DEF void gb_unset_env ( char const * name )` |
| [`os\gb_utc_time_now`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2120) | `GB_DEF u64 gb_utc_time_now ( void )` |
| [`os\gb_video_mode`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2495) | `GB_DEF gbVideoMode gb_video_mode ( i32 width , i32 height , i32 bits_per_pixel )` |
| [`os\gb_video_mode_get_desktop`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2497) | `GB_DEF gbVideoMode gb_video_mode_get_desktop ( void )` |
| [`os\gb_video_mode_get_fullscreen_modes`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2498) | `GB_DEF isize gb_video_mode_get_fullscreen_modes ( gbVideoMode * modes , isize max_mode_count )` |
| [`os\gb_video_mode_is_valid`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2496) | `GB_DEF b32 gb_video_mode_is_valid ( gbVideoMode mode )` |
| [`os\gb_vm_alloc`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1069) | `GB_DEF gbVirtualMemory gb_vm_alloc ( void * addr , isize size )` |
| [`os\gb_vm_free`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1070) | `GB_DEF b32 gb_vm_free ( gbVirtualMemory vm )` |
| [`os\gb_vm_purge`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1072) | `GB_DEF b32 gb_vm_purge ( gbVirtualMemory vm )` |
| [`os\gb_vm_trim`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1071) | `GB_DEF gbVirtualMemory gb_vm_trim ( gbVirtualMemory vm , isize lead_size , isize size )` |
| [`os\gb_yield`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2149) | `GB_DEF void gb_yield ( void )` |
| [`os\gb_yield_thread`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L914) | `GB_DEF void gb_yield_thread ( void )` |
| [`os\gb_zero_size`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L810) | `GB_DEF void gb_zero_size ( void * ptr , isize size )` |

<a id="library-platform-extra-apr"></a>
## APR

Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. Хеш-таблицы принадлежат пулу.

[Справка библиотеки](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/platform_extra_apr.lm3) · [Каталог операций](../../docs/core_catalog/catalog/platform_extra_apr.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `apr_dso.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`os\apr_dso_error`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_dso.h#L84) | Report more information when a DSO function fails. `APR_DECLARE ( const char * ) apr_dso_error ( apr_dso_handle_t * dso , char * buf , apr_size_t bufsize )` |
| [`os\apr_dso_load`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_dso.h#L59) | Load a DSO library. `APR_DECLARE ( apr_status_t ) apr_dso_load ( apr_dso_handle_t * * res_handle , const char * path , apr_pool_t * ctx )` |
| [`os\apr_dso_sym`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_dso.h#L74) | Load a symbol from a DSO handle. `APR_DECLARE ( apr_status_t ) apr_dso_sym ( apr_dso_handle_sym_t * ressym , apr_dso_handle_t * handle , const char * symname )` |
| [`os\apr_dso_unload`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_dso.h#L66) | Close a DSO library. `APR_DECLARE ( apr_status_t ) apr_dso_unload ( apr_dso_handle_t * handle )` |

#### `apr_env.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`os\apr_env_delete`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_env.h#L59) | Delete a variable from the environment `APR_DECLARE ( apr_status_t ) apr_env_delete ( const char * envvar , apr_pool_t * pool )` |
| [`os\apr_env_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_env.h#L42) | Get the value of an environment variable `APR_DECLARE ( apr_status_t ) apr_env_get ( char * * value , const char * envvar , apr_pool_t * pool )` |
| [`os\apr_env_set`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_env.h#L51) | Set the value of an environment variable `APR_DECLARE ( apr_status_t ) apr_env_set ( const char * envvar , const char * value , apr_pool_t * pool )` |

#### `apr_errno.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`os\apr_strerror`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_errno.h#L52) | `APR_DECLARE ( char * ) apr_strerror ( apr_status_t statcode , char * buf , apr_size_t bufsize )` |

#### `apr_general.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`os\apr_app_initialize`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L198) | Set up an application with normalized argc, argv (and optionally env) in order to deal with platform-specific oddities, such as Win32 services, code pages and signals. `APR_DECLARE ( apr_status_t ) apr_app_initialize ( int * argc , char const * const * * argv , char const * const * * env )` |
| [`os\apr_generate_random_bytes`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L241) | `APR_DECLARE ( apr_status_t ) apr_generate_random_bytes ( unsigned char * buf , apr_size_t length )` |
| [`os\apr_initialize`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L184) | Setup any APR internal data structures. `APR_DECLARE ( apr_status_t ) apr_initialize ( void )` |
| [`os\apr_terminate`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L213) | Tear down any APR internal data structures which aren't torn down automatically. apr\_terminate must be called once for every call to apr\_initialize() or apr\_app\_initialize(). @remark An APR program must call this function at termination once it has stopped using APR services. `APR_DECLARE_NONSTD ( void ) apr_terminate ( void )` |
| [`os\apr_terminate2`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L224) | Tear down any APR internal data structures which aren't torn down automatically, same as apr\_terminate() @remark An APR program must call either the apr\_terminate() or apr\_terminate2 function once it it has finished using APR services. `APR_DECLARE ( void ) apr_terminate2 ( void )` |
| [`os\memchr`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L167) | `void * memchr ( const void * s , int c , size_t n )` |
| [`os\strcasecmp`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L127) | `int strcasecmp ( const char * a , const char * b )` |
| [`os\strncasecmp`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L133) | `int strncasecmp ( const char * a , const char * b , size_t n )` |

#### `apr_portable.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`os\apr_os_default_encoding`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L532) | Get the name of the system default character set. `APR_DECLARE ( const char * ) apr_os_default_encoding ( apr_pool_t * pool )` |
| [`os\apr_os_dir_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L239) | convert the dir from apr type to os specific type. `APR_DECLARE ( apr_status_t ) apr_os_dir_get ( apr_os_dir_t * * thedir , apr_dir_t * dir )` |
| [`os\apr_os_dir_put`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L398) | convert the dir from os specific type to apr type. `APR_DECLARE ( apr_status_t ) apr_os_dir_put ( apr_dir_t * * dir , apr_os_dir_t * thedir , apr_pool_t * cont )` |
| [`os\apr_os_dso_handle_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L513) | convert the apr dso handle into an os specific one `APR_DECLARE ( apr_status_t ) apr_os_dso_handle_get ( apr_os_dso_handle_t * dso , apr_dso_handle_t * aprdso )` |
| [`os\apr_os_dso_handle_put`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L504) | convert the dso handle from os specific to apr `APR_DECLARE ( apr_status_t ) apr_os_dso_handle_put ( apr_dso_handle_t * * dso , apr_os_dso_handle_t thedso , apr_pool_t * pool )` |
| [`os\apr_os_exp_time_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L276) | Get the exploded time in the platforms native format. `APR_DECLARE ( apr_status_t ) apr_os_exp_time_get ( apr_os_exp_time_t * * ostime , apr_time_exp_t * aprtime )` |
| [`os\apr_os_exp_time_put`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L475) | Put the exploded time in the APR format. `APR_DECLARE ( apr_status_t ) apr_os_exp_time_put ( apr_time_exp_t * aprtime , apr_os_exp_time_t * * ostime , apr_pool_t * cont )` |
| [`os\apr_os_file_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L231) | convert the file from apr type to os specific type. `APR_DECLARE ( apr_status_t ) apr_os_file_get ( apr_os_file_t * thefile , apr_file_t * file )` |
| [`os\apr_os_file_put`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L361) | `APR_DECLARE ( apr_status_t ) apr_os_file_put ( apr_file_t * * file , apr_os_file_t * thefile , apr_int32_t flags , apr_pool_t * cont )` |
| [`os\apr_os_global_mutex_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L219) | `APR_DECLARE ( apr_status_t ) apr_os_global_mutex_get ( apr_os_global_mutex_t * ospmutex , apr_global_mutex_t * pmutex )` |
| [`os\apr_os_imp_time_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L284) | Get the imploded time in the platforms native format. `APR_DECLARE ( apr_status_t ) apr_os_imp_time_get ( apr_os_imp_time_t * * ostime , apr_time_t * aprtime )` |
| [`os\apr_os_imp_time_put`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L465) | Put the imploded time in the APR format. `APR_DECLARE ( apr_status_t ) apr_os_imp_time_put ( apr_time_t * aprtime , apr_os_imp_time_t * * ostime , apr_pool_t * cont )` |
| [`os\apr_os_locale_encoding`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L541) | Get the name of the current locale character set. `APR_DECLARE ( const char * ) apr_os_locale_encoding ( apr_pool_t * pool )` |
| [`os\apr_os_pipe_put`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L373) | convert the file from os specific type to apr type. `APR_DECLARE ( apr_status_t ) apr_os_pipe_put ( apr_file_t * * file , apr_os_file_t * thefile , apr_pool_t * cont )` |
| [`os\apr_os_pipe_put_ex`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L387) | convert the file from os specific type to apr type. `APR_DECLARE ( apr_status_t ) apr_os_pipe_put_ex ( apr_file_t * * file , apr_os_file_t * thefile , int register_cleanup , apr_pool_t * cont )` |
| [`os\apr_os_proc_mutex_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L255) | Convert the proc mutex from apr type to os specific type `APR_DECLARE ( apr_status_t ) apr_os_proc_mutex_get ( apr_os_proc_mutex_t * ospmutex , apr_proc_mutex_t * pmutex )` |
| [`os\apr_os_proc_mutex_get_ex`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L267) | Convert the proc mutex from apr type to os specific type, also providing the mechanism used by the apr mutex. `APR_DECLARE ( apr_status_t ) apr_os_proc_mutex_get_ex ( apr_os_proc_mutex_t * ospmutex , apr_proc_mutex_t * pmutex , apr_lockmech_e * mech )` |
| [`os\apr_os_proc_mutex_put`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L437) | Convert the proc mutex from os specific type to apr type `APR_DECLARE ( apr_status_t ) apr_os_proc_mutex_put ( apr_proc_mutex_t * * pmutex , apr_os_proc_mutex_t * ospmutex , apr_pool_t * cont )` |
| [`os\apr_os_proc_mutex_put_ex`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L453) | Convert the proc mutex from os specific type to apr type, using the specified mechanism. `APR_DECLARE ( apr_status_t ) apr_os_proc_mutex_put_ex ( apr_proc_mutex_t * * pmutex , apr_os_proc_mutex_t * ospmutex , apr_lockmech_e mech , int register_cleanup , apr_pool_t * cont )` |
| [`os\apr_os_shm_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L292) | convert the shm from apr type to os specific type. `APR_DECLARE ( apr_status_t ) apr_os_shm_get ( apr_os_shm_t * osshm , apr_shm_t * shm )` |
| [`os\apr_os_shm_put`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L488) | convert the shared memory from os specific type to apr type. `APR_DECLARE ( apr_status_t ) apr_os_shm_put ( apr_shm_t * * shm , apr_os_shm_t * osshm , apr_pool_t * cont )` |
| [`os\apr_os_sock_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L247) | Convert the socket from an apr type to an OS specific socket `APR_DECLARE ( apr_status_t ) apr_os_sock_get ( apr_os_sock_t * thesock , apr_socket_t * sock )` |
| [`os\apr_os_sock_make`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L427) | Create a socket from an existing descriptor and local and remote socket addresses. `APR_DECLARE ( apr_status_t ) apr_os_sock_make ( apr_socket_t * * apr_sock , apr_os_sock_info_t * os_sock_info , apr_pool_t * cont )` |
| [`os\apr_os_sock_put`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L413) | Convert a socket from the os specific type to the APR type. `APR_DECLARE ( apr_status_t ) apr_os_sock_put ( apr_socket_t * * sock , apr_os_sock_t * thesock , apr_pool_t * cont )` |
| [`os\apr_os_thread_current`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L338) | Get the thread ID `APR_DECLARE ( apr_os_thread_t ) apr_os_thread_current ( void )` |
| [`os\apr_os_thread_equal`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L346) | Compare two thread id's `APR_DECLARE ( int ) apr_os_thread_equal ( apr_os_thread_t tid1 , apr_os_thread_t tid2 )` |
| [`os\apr_os_thread_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L305) | convert the thread to os specific type from apr type. `APR_DECLARE ( apr_status_t ) apr_os_thread_get ( apr_os_thread_t * * thethd , apr_thread_t * thd )` |
| [`os\apr_os_thread_put`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L322) | convert the thread from os specific type to apr type. `APR_DECLARE ( apr_status_t ) apr_os_thread_put ( apr_thread_t * * thd , apr_os_thread_t * thethd , apr_pool_t * cont )` |
| [`os\apr_os_threadkey_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L313) | `APR_DECLARE ( apr_status_t ) apr_os_threadkey_get ( apr_os_threadkey_t * thekey , apr_threadkey_t * key )` |
| [`os\apr_os_threadkey_put`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L332) | `APR_DECLARE ( apr_status_t ) apr_os_threadkey_put ( apr_threadkey_t * * key , apr_os_threadkey_t * thekey , apr_pool_t * cont )` |
| [`os\apr_os_uuid_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L524) | `APR_DECLARE ( apr_status_t ) apr_os_uuid_get ( unsigned char * uuid_data )` |

#### `apr_skiplist.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`os\apr_skiplist_add`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L241) | Add an element into the skip list using the existing comparison function allowing for duplicates. `APR_DECLARE ( apr_skiplistnode * ) apr_skiplist_add ( apr_skiplist * sl , void * data )` |
| [`os\apr_skiplist_add_compare`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L230) | Add an element into the skip list using the specified comparison function allowing for duplicates. `APR_DECLARE ( apr_skiplistnode * ) apr_skiplist_add_compare ( apr_skiplist * sl , void * data , apr_skiplist_compare comp )` |
| [`os\apr_skiplist_add_index`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L122) | Set the indexing functions to the specified comparison functions and rebuild the index. `APR_DECLARE ( void ) apr_skiplist_add_index ( apr_skiplist * sl , apr_skiplist_compare XXX1 , apr_skiplist_compare XXX2 )` |
| [`os\apr_skiplist_alloc`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L76) | Allocate memory using the same mechanism as the skip list. `APR_DECLARE ( void * ) apr_skiplist_alloc ( apr_skiplist * sl , size_t size )` |
| [`os\apr_skiplist_destroy`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L317) | Remove each element from the skip list. `APR_DECLARE ( void ) apr_skiplist_destroy ( apr_skiplist * sl , apr_skiplist_freefunc myfree )` |
| [`os\apr_skiplist_element`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L201) | `APR_DECLARE ( void * ) apr_skiplist_element ( apr_skiplistnode * iter )` |
| [`os\apr_skiplist_find`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L153) | `APR_DECLARE ( void * ) apr_skiplist_find ( apr_skiplist * sl , void * data , apr_skiplistnode * * iter )` |
| [`os\apr_skiplist_find_compare`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L140) | `APR_DECLARE ( void * ) apr_skiplist_find_compare ( apr_skiplist * sl , void * data , apr_skiplistnode * * iter , apr_skiplist_compare func )` |
| [`os\apr_skiplist_free`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L88) | Free memory using the same mechanism as the skip list. `APR_DECLARE ( void ) apr_skiplist_free ( apr_skiplist * sl , void * mem )` |
| [`os\apr_skiplist_getlist`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L129) | `APR_DECLARE ( apr_skiplistnode * ) apr_skiplist_getlist ( apr_skiplist * sl )` |
| [`os\apr_skiplist_height`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L344) | `APR_DECLARE ( int ) apr_skiplist_height ( const apr_skiplist * sl )` |
| [`os\apr_skiplist_init`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L97) | Allocate a new skip list `APR_DECLARE ( apr_status_t ) apr_skiplist_init ( apr_skiplist * * sl , apr_pool_t * p )` |
| [`os\apr_skiplist_insert`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L221) | Insert an element into the skip list using the existing comparison function if it does not already exist. `APR_DECLARE ( apr_skiplistnode * ) apr_skiplist_insert ( apr_skiplist * sl , void * data )` |
| [`os\apr_skiplist_insert_compare`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L210) | Insert an element into the skip list using the specified comparison function if it does not already exist. `APR_DECLARE ( apr_skiplistnode * ) apr_skiplist_insert_compare ( apr_skiplist * sl , void * data , apr_skiplist_compare comp )` |
| [`os\apr_skiplist_last`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L176) | `APR_DECLARE ( void * ) apr_skiplist_last ( apr_skiplist * sl , void * data , apr_skiplistnode * * iter )` |
| [`os\apr_skiplist_last_compare`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L164) | `APR_DECLARE ( void * ) apr_skiplist_last_compare ( apr_skiplist * sl , void * data , apr_skiplistnode * * iter , apr_skiplist_compare comp )` |
| [`os\apr_skiplist_merge`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L373) | Merge two skip lists. `APR_DECLARE ( apr_skiplist * ) apr_skiplist_merge ( apr_skiplist * sl1 , apr_skiplist * sl2 )` |
| [`os\apr_skiplist_next`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L186) | `APR_DECLARE ( void * ) apr_skiplist_next ( apr_skiplist * sl , apr_skiplistnode * * iter )` |
| [`os\apr_skiplist_peek`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L332) | `APR_DECLARE ( void * ) apr_skiplist_peek ( apr_skiplist * sl )` |
| [`os\apr_skiplist_pop`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L325) | `APR_DECLARE ( void * ) apr_skiplist_pop ( apr_skiplist * sl , apr_skiplist_freefunc myfree )` |
| [`os\apr_skiplist_preheight`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L350) | `APR_DECLARE ( int ) apr_skiplist_preheight ( const apr_skiplist * sl )` |
| [`os\apr_skiplist_previous`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L195) | `APR_DECLARE ( void * ) apr_skiplist_previous ( apr_skiplist * sl , apr_skiplistnode * * iter )` |
| [`os\apr_skiplist_remove`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L303) | `APR_DECLARE ( int ) apr_skiplist_remove ( apr_skiplist * sl , void * data , apr_skiplist_freefunc myfree )` |
| [`os\apr_skiplist_remove_all`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L310) | Remove all elements from the skip list. `APR_DECLARE ( void ) apr_skiplist_remove_all ( apr_skiplist * sl , apr_skiplist_freefunc myfree )` |
| [`os\apr_skiplist_remove_compare`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L289) | `APR_DECLARE ( int ) apr_skiplist_remove_compare ( apr_skiplist * sl , void * data , apr_skiplist_freefunc myfree , apr_skiplist_compare comp )` |
| [`os\apr_skiplist_remove_node`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L275) | Remove a node from the skip list. `APR_DECLARE ( int ) apr_skiplist_remove_node ( apr_skiplist * sl , apr_skiplistnode * iter , apr_skiplist_freefunc myfree )` |
| [`os\apr_skiplist_replace`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L266) | Add an element into the skip list using the existing comparison function removing the existing duplicates. `APR_DECLARE ( apr_skiplistnode * ) apr_skiplist_replace ( apr_skiplist * sl , void * data , apr_skiplist_freefunc myfree )` |
| [`os\apr_skiplist_replace_compare`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L253) | Add an element into the skip list using the specified comparison function removing the existing duplicates. `APR_DECLARE ( apr_skiplistnode * ) apr_skiplist_replace_compare ( apr_skiplist * sl , void * data , apr_skiplist_freefunc myfree , apr_skiplist_compare comp )` |
| [`os\apr_skiplist_set_compare`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L109) | Set the comparison functions to be used for searching the skip list. `APR_DECLARE ( void ) apr_skiplist_set_compare ( apr_skiplist * sl , apr_skiplist_compare XXX1 , apr_skiplist_compare XXX2 )` |
| [`os\apr_skiplist_set_preheight`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L366) | Set a predefined maximum height for the skip list. `APR_DECLARE ( void ) apr_skiplist_set_preheight ( apr_skiplist * sl , int to )` |
| [`os\apr_skiplist_size`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L338) | `APR_DECLARE ( size_t ) apr_skiplist_size ( const apr_skiplist * sl )` |

#### `apr_user.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`os\apr_gid_compare`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L145) | `APR_DECLARE ( apr_status_t ) apr_gid_compare ( apr_gid_t left , apr_gid_t right )` |
| [`os\apr_gid_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L133) | Get the groupid for a specified group name `APR_DECLARE ( apr_status_t ) apr_gid_get ( apr_gid_t * groupid , const char * groupname , apr_pool_t * p )` |
| [`os\apr_gid_name_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L123) | Get the group name for a specified groupid `APR_DECLARE ( apr_status_t ) apr_gid_name_get ( char * * groupname , apr_gid_t groupid , apr_pool_t * p )` |
| [`os\apr_uid_compare`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L111) | `APR_DECLARE ( apr_status_t ) apr_uid_compare ( apr_uid_t left , apr_uid_t right )` |
| [`os\apr_uid_current`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L66) | Get the userid (and groupid) of the calling process `APR_DECLARE ( apr_status_t ) apr_uid_current ( apr_uid_t * userid , apr_gid_t * groupid , apr_pool_t * p )` |
| [`os\apr_uid_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L88) | Get the userid (and groupid) for the specified username `APR_DECLARE ( apr_status_t ) apr_uid_get ( apr_uid_t * userid , apr_gid_t * groupid , const char * username , apr_pool_t * p )` |
| [`os\apr_uid_homepath_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L98) | Get the home directory for the named user `APR_DECLARE ( apr_status_t ) apr_uid_homepath_get ( char * * dirname , const char * username , apr_pool_t * p )` |
| [`os\apr_uid_name_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L77) | Get the user name for a specified userid `APR_DECLARE ( apr_status_t ) apr_uid_name_get ( char * * username , apr_uid_t userid , apr_pool_t * p )` |

#### `apr_version.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`os\apr_version`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_version.h#L152) | `APR_DECLARE ( void ) apr_version ( apr_version_t * pvsn )` |
| [`os\apr_version_string`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_version.h#L155) | `APR_DECLARE ( const char * ) apr_version_string ( void )` |

<a id="library-platform-extra-apr-util"></a>
## APR-util

Дополнительные утилиты APR, включая Base64 с явным расчётом выходного буфера.

[Справка библиотеки](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) · [Каталог операций](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `apr_hooks.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`os\apr_hook_debug_show`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_hooks.h#L344) | Print all of the information about the current hook. `APU_DECLARE ( void ) apr_hook_debug_show ( const char * szName , const char * const * aszPre , const char * const * aszSucc )` |
| [`os\apr_hook_deregister_all`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_hooks.h#L351) | Remove all currently registered functions. `APU_DECLARE ( void ) apr_hook_deregister_all ( void )` |
| [`os\apr_hook_sort_all`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_hooks.h#L335) | Sort all of the registered functions for a given hook. `APU_DECLARE ( void ) apr_hook_sort_all ( void )` |
| [`os\apr_hook_sort_register`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_hooks.h#L330) | Register a hook function to be sorted. `APU_DECLARE ( void ) apr_hook_sort_register ( const char * szHookName , apr_array_header_t * * aHooks )` |

#### `apr_ldap_init.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`os\apr_ldap_info`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_init.h#L154) | APR LDAP info function `APU_DECLARE_LDAP ( int ) apr_ldap_info ( apr_pool_t * pool , apr_ldap_err_t * * result_err )` |
| [`os\apr_ldap_init`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_init.h#L139) | APR LDAP initialise function `APU_DECLARE_LDAP ( int ) apr_ldap_init ( apr_pool_t * pool , LDAP * * ldap , const char * hostname , int portno , int secure , apr_ldap_err_t * * result_err )` |
| [`os\apr_ldap_ssl_deinit`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_init.h#L103) | APR LDAP SSL De-Initialise function `APU_DECLARE_LDAP ( int ) apr_ldap_ssl_deinit ( void )` |
| [`os\apr_ldap_ssl_init`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_init.h#L89) | `APU_DECLARE_LDAP ( int ) apr_ldap_ssl_init ( apr_pool_t * pool , const char * cert_auth_file , int cert_file_type , apr_ldap_err_t * * result_err )` |

#### `apr_ldap_option.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`os\apr_ldap_get_option`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_option.h#L217) | APR LDAP get option function `APU_DECLARE_LDAP ( int ) apr_ldap_get_option ( apr_pool_t * pool , LDAP * ldap , int option , void * outvalue , apr_ldap_err_t * * result_err )` |
| [`os\apr_ldap_set_option`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_option.h#L239) | APR LDAP set option function `APU_DECLARE_LDAP ( int ) apr_ldap_set_option ( apr_pool_t * pool , LDAP * ldap , int option , const void * invalue , apr_ldap_err_t * * result_err )` |

#### `apr_ldap_rebind.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`os\apr_ldap_rebind_add`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_rebind.h#L75) | APR LDAP rebind\_add function `APU_DECLARE_LDAP ( apr_status_t ) apr_ldap_rebind_add ( apr_pool_t * pool , LDAP * ld , const char * bindDN , const char * bindPW )` |
| [`os\apr_ldap_rebind_init`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_rebind.h#L51) | APR LDAP initialize rebind lock `APU_DECLARE_LDAP ( apr_status_t ) apr_ldap_rebind_init ( apr_pool_t * pool )` |
| [`os\apr_ldap_rebind_remove`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_rebind.h#L91) | APR LDAP rebind\_remove function `APU_DECLARE_LDAP ( apr_status_t ) apr_ldap_rebind_remove ( LDAP * ld )` |

#### `apr_ldap_url.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`os\apr_ldap_is_ldap_url`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L74) | Is this URL an ldap url? ldap:// `APU_DECLARE ( int ) apr_ldap_is_ldap_url ( const char * url )` |
| [`os\apr_ldap_is_ldapi_url`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L86) | Is this URL an ldap socket url? ldapi:// `APU_DECLARE ( int ) apr_ldap_is_ldapi_url ( const char * url )` |
| [`os\apr_ldap_is_ldaps_url`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L80) | Is this URL an SSL ldap url? ldaps:// `APU_DECLARE ( int ) apr_ldap_is_ldaps_url ( const char * url )` |
| [`os\apr_ldap_url_parse`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L107) | Parse an LDAP URL. `APU_DECLARE ( int ) apr_ldap_url_parse ( apr_pool_t * pool , const char * url_in , apr_ldap_url_desc_t * * ludpp , apr_ldap_err_t * * result_err )` |
| [`os\apr_ldap_url_parse_ext`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L95) | Parse an LDAP URL. `APU_DECLARE ( int ) apr_ldap_url_parse_ext ( apr_pool_t * pool , const char * url_in , apr_ldap_url_desc_t * * ludpp , apr_ldap_err_t * * result_err )` |

#### `apr_optional.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`os\apr_dynamic_fn_register`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_optional.h#L61) | `APU_DECLARE_NONSTD ( void ) apr_dynamic_fn_register ( const char * szName , apr_opt_fn_t * pfn )` |
| [`os\apr_dynamic_fn_retrieve`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_optional.h#L78) | `APU_DECLARE ( apr_opt_fn_t * ) apr_dynamic_fn_retrieve ( const char * szName )` |

#### `apr_optional_hooks.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`os\apr_optional_hook_add`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_optional_hooks.h#L48) | `APU_DECLARE ( void ) apr_optional_hook_add ( const char * szName , void ( * pfn ) ( void ) , const char * const * aszPre , const char * const * aszSucc , int nOrder )` |
| [`os\apr_optional_hook_get`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_optional_hooks.h#L74) | `APU_DECLARE ( apr_array_header_t * ) apr_optional_hook_get ( const char * szName )` |

#### `apu_version.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`os\apu_version`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apu_version.h#L127) | `APU_DECLARE ( void ) apu_version ( apr_version_t * pvsn )` |
| [`os\apu_version_string`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apu_version.h#L130) | `APU_DECLARE ( const char * ) apu_version_string ( void )` |

<a id="library-platform-extra-sdl3"></a>
## SDL3

Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки.

[Справка библиотеки](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) · [Каталог операций](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `SDL3/SDL_cpuinfo.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`os\SDL_GetCPUCacheLineSize`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L87) | Determine the L1 cache line size of the CPU. `extern SDL_DECLSPEC int SDLCALL SDL_GetCPUCacheLineSize ( void )` |
| [`os\SDL_GetNumLogicalCPUCores`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L73) | Get the number of logical CPU cores available. `extern SDL_DECLSPEC int SDLCALL SDL_GetNumLogicalCPUCores ( void )` |
| [`os\SDL_GetSIMDAlignment`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L345) | Report the alignment this system needs for SIMD allocations. `extern SDL_DECLSPEC size_t SDLCALL SDL_GetSIMDAlignment ( void )` |
| [`os\SDL_GetSystemPageSize`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L366) | Report the size of a page of memory. `extern SDL_DECLSPEC int SDLCALL SDL_GetSystemPageSize ( void )` |
| [`os\SDL_GetSystemRAM`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L321) | Get the amount of RAM configured in the system. `extern SDL_DECLSPEC int SDLCALL SDL_GetSystemRAM ( void )` |
| [`os\SDL_HasARMSIMD`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L269) | Determine whether the CPU has ARM SIMD (ARMv6) features. `extern SDL_DECLSPEC bool SDLCALL SDL_HasARMSIMD ( void )` |
| [`os\SDL_HasAVX`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L220) | Determine whether the CPU has AVX features. `extern SDL_DECLSPEC bool SDLCALL SDL_HasAVX ( void )` |
| [`os\SDL_HasAVX2`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L236) | Determine whether the CPU has AVX2 features. `extern SDL_DECLSPEC bool SDLCALL SDL_HasAVX2 ( void )` |
| [`os\SDL_HasAVX512F`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L252) | Determine whether the CPU has AVX-512F (foundation) features. `extern SDL_DECLSPEC bool SDLCALL SDL_HasAVX512F ( void )` |
| [`os\SDL_HasAltiVec`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L101) | Determine whether the CPU has AltiVec features. `extern SDL_DECLSPEC bool SDLCALL SDL_HasAltiVec ( void )` |
| [`os\SDL_HasLASX`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L310) | Determine whether the CPU has LASX (LOONGARCH SIMD) features. `extern SDL_DECLSPEC bool SDLCALL SDL_HasLASX ( void )` |
| [`os\SDL_HasLSX`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L296) | Determine whether the CPU has LSX (LOONGARCH SIMD) features. `extern SDL_DECLSPEC bool SDLCALL SDL_HasLSX ( void )` |
| [`os\SDL_HasMMX`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L114) | Determine whether the CPU has MMX features. `extern SDL_DECLSPEC bool SDLCALL SDL_HasMMX ( void )` |
| [`os\SDL_HasNEON`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L282) | Determine whether the CPU has NEON (ARM SIMD) features. `extern SDL_DECLSPEC bool SDLCALL SDL_HasNEON ( void )` |
| [`os\SDL_HasSSE`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L132) | Determine whether the CPU has SSE features. `extern SDL_DECLSPEC bool SDLCALL SDL_HasSSE ( void )` |
| [`os\SDL_HasSSE2`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L150) | Determine whether the CPU has SSE2 features. `extern SDL_DECLSPEC bool SDLCALL SDL_HasSSE2 ( void )` |
| [`os\SDL_HasSSE3`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L168) | Determine whether the CPU has SSE3 features. `extern SDL_DECLSPEC bool SDLCALL SDL_HasSSE3 ( void )` |
| [`os\SDL_HasSSE41`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L186) | Determine whether the CPU has SSE4.1 features. `extern SDL_DECLSPEC bool SDLCALL SDL_HasSSE41 ( void )` |
| [`os\SDL_HasSSE42`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L204) | Determine whether the CPU has SSE4.2 features. `extern SDL_DECLSPEC bool SDLCALL SDL_HasSSE42 ( void )` |

#### `SDL3/SDL_error.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`os\SDL_ClearError`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_error.h#L172) | Clear any previous error message for this thread. `extern SDL_DECLSPEC bool SDLCALL SDL_ClearError ( void )` |
| [`os\SDL_GetError`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_error.h#L158) | Retrieve a message about the last error that occurred on the current thread. `extern SDL_DECLSPEC const char * SDLCALL SDL_GetError ( void )` |
| [`os\SDL_OutOfMemory`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_error.h#L121) | Set an error indicating that memory allocation failed. `extern SDL_DECLSPEC bool SDLCALL SDL_OutOfMemory ( void )` |
| [`os\SDL_SetError`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_error.h#L89) | Set the SDL error message for the current thread. `extern SDL_DECLSPEC bool SDLCALL SDL_SetError ( SDL_PRINTF_FORMAT_STRING const char * fmt , ... ) SDL_PRINTF_VARARG_FUNC ( 1 )` |
| [`os\SDL_SetErrorV`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_error.h#L108) | Set the SDL error message for the current thread. `extern SDL_DECLSPEC bool SDLCALL SDL_SetErrorV ( SDL_PRINTF_FORMAT_STRING const char * fmt , va_list ap ) SDL_PRINTF_VARARG_FUNCV ( 1 )` |

#### `SDL3/SDL_hints.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`os\SDL_AddHintCallback`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hints.h#L5015) | Add a function to watch a particular hint. `extern SDL_DECLSPEC bool SDLCALL SDL_AddHintCallback ( const char * name , SDL_HintCallback callback , void * userdata )` |
| [`os\SDL_GetHint`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hints.h#L4955) | Get the value of a hint. `extern SDL_DECLSPEC const char * SDLCALL SDL_GetHint ( const char * name )` |
| [`os\SDL_GetHintBoolean`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hints.h#L4972) | Get the boolean value of a hint variable. `extern SDL_DECLSPEC bool SDLCALL SDL_GetHintBoolean ( const char * name , bool default_value )` |
| [`os\SDL_RemoveHintCallback`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hints.h#L5031) | Remove a function watching a particular hint. `extern SDL_DECLSPEC void SDLCALL SDL_RemoveHintCallback ( const char * name , SDL_HintCallback callback , void * userdata )` |
| [`os\SDL_ResetHint`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hints.h#L4925) | Reset a hint to the default value. `extern SDL_DECLSPEC bool SDLCALL SDL_ResetHint ( const char * name )` |
| [`os\SDL_ResetHints`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hints.h#L4940) | Reset all hints to the default values. `extern SDL_DECLSPEC void SDLCALL SDL_ResetHints ( void )` |
| [`os\SDL_SetHint`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hints.h#L4905) | Set a hint with normal priority. `extern SDL_DECLSPEC bool SDLCALL SDL_SetHint ( const char * name , const char * value )` |
| [`os\SDL_SetHintWithPriority`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hints.h#L4883) | Set a hint with a specific priority. `extern SDL_DECLSPEC bool SDLCALL SDL_SetHintWithPriority ( const char * name , const char * value , SDL_HintPriority priority )` |

#### `SDL3/SDL_init.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`os\SDL_GetAppMetadataProperty`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L500) | Get metadata about your app. `extern SDL_DECLSPEC const char * SDLCALL SDL_GetAppMetadataProperty ( const char * name )` |
| [`os\SDL_Init`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L238) | Initialize the SDL library. `extern SDL_DECLSPEC bool SDLCALL SDL_Init ( SDL_InitFlags flags )` |
| [`os\SDL_InitSubSystem`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L257) | Compatibility function to initialize the SDL library. `extern SDL_DECLSPEC bool SDLCALL SDL_InitSubSystem ( SDL_InitFlags flags )` |
| [`os\SDL_IsMainThread`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L330) | `extern SDL_DECLSPEC bool SDLCALL SDL_IsMainThread ( void )` |
| [`os\SDL_Quit`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L310) | Clean up all initialized subsystems. `extern SDL_DECLSPEC void SDLCALL SDL_Quit ( void )` |
| [`os\SDL_QuitSubSystem`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L274) | Shut down specific SDL subsystems. `extern SDL_DECLSPEC void SDLCALL SDL_QuitSubSystem ( SDL_InitFlags flags )` |
| [`os\SDL_RunOnMainThread`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L367) | Call a function on the main thread during event processing. `extern SDL_DECLSPEC bool SDLCALL SDL_RunOnMainThread ( SDL_MainThreadCallback callback , void * userdata , bool wait_complete )` |
| [`os\SDL_SetAppMetadata`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L405) | Specify basic metadata about your app. `extern SDL_DECLSPEC bool SDLCALL SDL_SetAppMetadata ( const char * appname , const char * appversion , const char * appidentifier )` |
| [`os\SDL_SetAppMetadataProperty`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L469) | Specify metadata about your app through a set of properties. `extern SDL_DECLSPEC bool SDLCALL SDL_SetAppMetadataProperty ( const char * name , const char * value )` |
| [`os\SDL_WasInit`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L290) | Get a mask of the specified subsystems which are currently initialized. `extern SDL_DECLSPEC SDL_InitFlags SDLCALL SDL_WasInit ( SDL_InitFlags flags )` |

#### `SDL3/SDL_loadso.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`os\SDL_LoadFunction`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_loadso.h#L121) | Look up the address of the named function in a shared object. `extern SDL_DECLSPEC SDL_FunctionPointer SDLCALL SDL_LoadFunction ( SDL_SharedObject * handle , const char * name )` |
| [`os\SDL_LoadObject`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_loadso.h#L93) | Dynamically load a shared object. `extern SDL_DECLSPEC SDL_SharedObject * SDLCALL SDL_LoadObject ( const char * sofile )` |
| [`os\SDL_UnloadObject`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_loadso.h#L137) | Unload a shared object from memory. `extern SDL_DECLSPEC void SDLCALL SDL_UnloadObject ( SDL_SharedObject * handle )` |

#### `SDL3/SDL_log.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`os\SDL_GetDefaultLogOutputFunction`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L500) | Get the default log output function. `extern SDL_DECLSPEC SDL_LogOutputFunction SDLCALL SDL_GetDefaultLogOutputFunction ( void )` |
| [`os\SDL_GetLogOutputFunction`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L517) | Get the current log output function. `extern SDL_DECLSPEC void SDLCALL SDL_GetLogOutputFunction ( SDL_LogOutputFunction * callback , void * * userdata )` |
| [`os\SDL_GetLogPriority`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L186) | Get the priority of a particular log category. `extern SDL_DECLSPEC SDL_LogPriority SDLCALL SDL_GetLogPriority ( int category )` |
| [`os\SDL_Log`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L248) | Log a message with SDL\_LOG\_CATEGORY\_APPLICATION and SDL\_LOG\_PRIORITY\_INFO. `extern SDL_DECLSPEC void SDLCALL SDL_Log ( SDL_PRINTF_FORMAT_STRING const char * fmt , ... ) SDL_PRINTF_VARARG_FUNC ( 1 )` |
| [`os\SDL_LogCritical`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L415) | Log a message with SDL\_LOG\_PRIORITY\_CRITICAL. `extern SDL_DECLSPEC void SDLCALL SDL_LogCritical ( int category , SDL_PRINTF_FORMAT_STRING const char * fmt , ... ) SDL_PRINTF_VARARG_FUNC ( 2 )` |
| [`os\SDL_LogDebug`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L319) | Log a message with SDL\_LOG\_PRIORITY\_DEBUG. `extern SDL_DECLSPEC void SDLCALL SDL_LogDebug ( int category , SDL_PRINTF_FORMAT_STRING const char * fmt , ... ) SDL_PRINTF_VARARG_FUNC ( 2 )` |
| [`os\SDL_LogError`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L391) | Log a message with SDL\_LOG\_PRIORITY\_ERROR. `extern SDL_DECLSPEC void SDLCALL SDL_LogError ( int category , SDL_PRINTF_FORMAT_STRING const char * fmt , ... ) SDL_PRINTF_VARARG_FUNC ( 2 )` |
| [`os\SDL_LogInfo`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L343) | Log a message with SDL\_LOG\_PRIORITY\_INFO. `extern SDL_DECLSPEC void SDLCALL SDL_LogInfo ( int category , SDL_PRINTF_FORMAT_STRING const char * fmt , ... ) SDL_PRINTF_VARARG_FUNC ( 2 )` |
| [`os\SDL_LogMessage`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L440) | Log a message with the specified category and priority. `extern SDL_DECLSPEC void SDLCALL SDL_LogMessage ( int category , SDL_LogPriority priority , SDL_PRINTF_FORMAT_STRING const char * fmt , ... ) SDL_PRINTF_VARARG_FUNC ( 3 )` |
| [`os\SDL_LogMessageV`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L466) | Log a message with the specified category and priority. `extern SDL_DECLSPEC void SDLCALL SDL_LogMessageV ( int category , SDL_LogPriority priority , SDL_PRINTF_FORMAT_STRING const char * fmt , va_list ap ) SDL_PRINTF_VARARG_FUNCV ( 3 )` |
| [`os\SDL_LogTrace`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L272) | Log a message with SDL\_LOG\_PRIORITY\_TRACE. `extern SDL_DECLSPEC void SDLCALL SDL_LogTrace ( int category , SDL_PRINTF_FORMAT_STRING const char * fmt , ... ) SDL_PRINTF_VARARG_FUNC ( 2 )` |
| [`os\SDL_LogVerbose`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L295) | Log a message with SDL\_LOG\_PRIORITY\_VERBOSE. `extern SDL_DECLSPEC void SDLCALL SDL_LogVerbose ( int category , SDL_PRINTF_FORMAT_STRING const char * fmt , ... ) SDL_PRINTF_VARARG_FUNC ( 2 )` |
| [`os\SDL_LogWarn`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L367) | Log a message with SDL\_LOG\_PRIORITY\_WARN. `extern SDL_DECLSPEC void SDLCALL SDL_LogWarn ( int category , SDL_PRINTF_FORMAT_STRING const char * fmt , ... ) SDL_PRINTF_VARARG_FUNC ( 2 )` |
| [`os\SDL_ResetLogPriorities`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L200) | Reset all priorities to default. `extern SDL_DECLSPEC void SDLCALL SDL_ResetLogPriorities ( void )` |
| [`os\SDL_SetLogOutputFunction`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L532) | Replace the default log output function with one of your own. `extern SDL_DECLSPEC void SDLCALL SDL_SetLogOutputFunction ( SDL_LogOutputFunction callback , void * userdata )` |
| [`os\SDL_SetLogPriorities`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L156) | Set the priority of all log categories. `extern SDL_DECLSPEC void SDLCALL SDL_SetLogPriorities ( SDL_LogPriority priority )` |
| [`os\SDL_SetLogPriority`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L172) | Set the priority of a particular log category. `extern SDL_DECLSPEC void SDLCALL SDL_SetLogPriority ( int category , SDL_LogPriority priority )` |
| [`os\SDL_SetLogPriorityPrefix`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L225) | Set the text prepended to log messages of a given priority. `extern SDL_DECLSPEC bool SDLCALL SDL_SetLogPriorityPrefix ( SDL_LogPriority priority , const char * prefix )` |

#### `SDL3/SDL_main.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`os\SDL_AppEvent`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_main.h#L445) | App-implemented event entry point for SDL\_MAIN\_USE\_CALLBACKS apps. `extern SDLMAIN_DECLSPEC SDL_AppResult SDLCALL SDL_AppEvent ( void * appstate , SDL_Event * event )` |
| [`os\SDL_AppInit`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_main.h#L345) | App-implemented initial entry point for SDL\_MAIN\_USE\_CALLBACKS apps. `extern SDLMAIN_DECLSPEC SDL_AppResult SDLCALL SDL_AppInit ( void * * appstate , int argc , char * argv [ ] )` |
| [`os\SDL_AppIterate`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_main.h#L396) | App-implemented iteration entry point for SDL\_MAIN\_USE\_CALLBACKS apps. `extern SDLMAIN_DECLSPEC SDL_AppResult SDLCALL SDL_AppIterate ( void * appstate )` |
| [`os\SDL_AppQuit`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_main.h#L483) | App-implemented deinit entry point for SDL\_MAIN\_USE\_CALLBACKS apps. `extern SDLMAIN_DECLSPEC void SDLCALL SDL_AppQuit ( void * appstate , SDL_AppResult result )` |
| [`os\SDL_EnterAppMainCallbacks`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_main.h#L609) | An entry point for SDL's use in SDL\_MAIN\_USE\_CALLBACKS. `extern SDL_DECLSPEC int SDLCALL SDL_EnterAppMainCallbacks ( int argc , char * argv [ ] , SDL_AppInit_func appinit , SDL_AppIterate_func appiter , SDL_AppEvent_func appevent , SDL_AppQuit_func appquit )` |
| [`os\SDL_GDKSuspendComplete`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_main.h#L688) | Callback from the application to let the suspend continue. `extern SDL_DECLSPEC void SDLCALL SDL_GDKSuspendComplete ( void )` |
| [`os\SDL_RegisterApp`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_main.h#L641) | Register a win32 window class for SDL's use. `extern SDL_DECLSPEC bool SDLCALL SDL_RegisterApp ( const char * name , Uint32 style , void * hInst )` |
| [`os\SDL_RunApp`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_main.h#L582) | Initializes and launches an SDL application, by doing platform-specific initialization before calling your mainFunction and cleanups after it returns, if that is needed for a specific platform, otherwise it just calls mainFunction. `extern SDL_DECLSPEC int SDLCALL SDL_RunApp ( int argc , char * argv [ ] , SDL_main_func mainFunction , void * reserved )` |
| [`os\SDL_SetMainReady`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_main.h#L549) | Circumvent failure of SDL\_Init() when not using SDL\_main() as an entry point. `extern SDL_DECLSPEC void SDLCALL SDL_SetMainReady ( void )` |
| [`os\SDL_UnregisterApp`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_main.h#L660) | Deregister the win32 window class from an SDL\_RegisterApp call. `extern SDL_DECLSPEC void SDLCALL SDL_UnregisterApp ( void )` |
| [`os\SDL_main`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_main.h#L532) | An app-supplied function for program entry. `extern SDLMAIN_DECLSPEC int SDLCALL SDL_main ( int argc , char * argv [ ] )` |

#### `SDL3/SDL_power.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`os\SDL_GetPowerInfo`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_power.h#L100) | Get the current power supply details. `extern SDL_DECLSPEC SDL_PowerState SDLCALL SDL_GetPowerInfo ( int * seconds , int * percent )` |

#### `SDL3/SDL_stdinc.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`os\SDL_CreateEnvironment`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1695) | Create a set of environment variables `extern SDL_DECLSPEC SDL_Environment * SDLCALL SDL_CreateEnvironment ( bool populated )` |
| [`os\SDL_DestroyEnvironment`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1795) | Destroy a set of environment variables. `extern SDL_DECLSPEC void SDLCALL SDL_DestroyEnvironment ( SDL_Environment * env )` |
| [`os\SDL_GetEnvironment`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1673) | Get the process environment. `extern SDL_DECLSPEC SDL_Environment * SDLCALL SDL_GetEnvironment ( void )` |
| [`os\SDL_GetEnvironmentVariable`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1715) | Get the value of a variable in the environment. `extern SDL_DECLSPEC const char * SDLCALL SDL_GetEnvironmentVariable ( SDL_Environment * env , const char * name )` |
| [`os\SDL_GetEnvironmentVariables`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1736) | Get all variables in the environment. `extern SDL_DECLSPEC char * * SDLCALL SDL_GetEnvironmentVariables ( SDL_Environment * env )` |
| [`os\SDL_SetEnvironmentVariable`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1760) | Set the value of a variable in the environment. `extern SDL_DECLSPEC bool SDLCALL SDL_SetEnvironmentVariable ( SDL_Environment * env , const char * name , const char * value , bool overwrite )` |
| [`os\SDL_UnsetEnvironmentVariable`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1781) | Clear a variable from the environment. `extern SDL_DECLSPEC bool SDLCALL SDL_UnsetEnvironmentVariable ( SDL_Environment * env , const char * name )` |
| [`os\SDL_getenv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1812) | Get the value of a variable in the environment. `extern SDL_DECLSPEC const char * SDLCALL SDL_getenv ( const char * name )` |
| [`os\SDL_getenv_unsafe`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1836) | Get the value of a variable in the environment. `extern SDL_DECLSPEC const char * SDLCALL SDL_getenv_unsafe ( const char * name )` |
| [`os\SDL_setenv_unsafe`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1854) | Set the value of a variable in the environment. `extern SDL_DECLSPEC int SDLCALL SDL_setenv_unsafe ( const char * name , const char * value , int overwrite )` |
| [`os\SDL_unsetenv_unsafe`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1869) | Clear a variable from the environment. `extern SDL_DECLSPEC int SDLCALL SDL_unsetenv_unsafe ( const char * name )` |

#### `SDL3/SDL_system.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`os\SDL_GetAndroidActivity`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L351) | Retrieve the Java instance of the Android activity class. `extern SDL_DECLSPEC void * SDLCALL SDL_GetAndroidActivity ( void )` |
| [`os\SDL_GetAndroidCachePath`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L522) | Get the path used for caching data for this Android application. `extern SDL_DECLSPEC const char * SDLCALL SDL_GetAndroidCachePath ( void )` |
| [`os\SDL_GetAndroidExternalStoragePath`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L500) | Get the path used for external storage for this Android application. `extern SDL_DECLSPEC const char * SDLCALL SDL_GetAndroidExternalStoragePath ( void )` |
| [`os\SDL_GetAndroidExternalStorageState`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L476) | Get the current state of external storage for this Android application. `extern SDL_DECLSPEC Uint32 SDLCALL SDL_GetAndroidExternalStorageState ( void )` |
| [`os\SDL_GetAndroidInternalStoragePath`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L459) | Get the path used for internal storage for this Android application. `extern SDL_DECLSPEC const char * SDLCALL SDL_GetAndroidInternalStoragePath ( void )` |
| [`os\SDL_GetAndroidJNIEnv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L326) | Get the Android Java Native Interface Environment of the current thread. `extern SDL_DECLSPEC void * SDLCALL SDL_GetAndroidJNIEnv ( void )` |
| [`os\SDL_GetAndroidSDKVersion`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L389) | Query Android API level of the current device. `extern SDL_DECLSPEC int SDLCALL SDL_GetAndroidSDKVersion ( void )` |
| [`os\SDL_GetDXGIOutputInfo`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L131) | Get the DXGI Adapter and Output indices for the specified display. `extern SDL_DECLSPEC bool SDLCALL SDL_GetDXGIOutputInfo ( SDL_DisplayID displayID , int * adapterIndex , int * outputIndex )` |
| [`os\SDL_GetDirect3D9AdapterIndex`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L114) | Get the D3D9 adapter index that matches the specified display. `extern SDL_DECLSPEC int SDLCALL SDL_GetDirect3D9AdapterIndex ( SDL_DisplayID displayID )` |
| [`os\SDL_GetGDKDefaultUser`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L830) | Gets a reference to the default user handle for GDK. `extern SDL_DECLSPEC bool SDLCALL SDL_GetGDKDefaultUser ( XUserHandle * outUserHandle )` |
| [`os\SDL_GetGDKTaskQueue`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L815) | Gets a reference to the global async task queue handle for GDK, initializing if needed. `extern SDL_DECLSPEC bool SDLCALL SDL_GetGDKTaskQueue ( XTaskQueueHandle * outTaskQueue )` |
| [`os\SDL_GetSandbox`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L667) | Get the application sandbox environment, if any. `extern SDL_DECLSPEC SDL_Sandbox SDLCALL SDL_GetSandbox ( void )` |
| [`os\SDL_IsChromebook`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L400) | Query if the application is running on a Chromebook. `extern SDL_DECLSPEC bool SDLCALL SDL_IsChromebook ( void )` |
| [`os\SDL_IsDeXMode`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L411) | Query if the application is running on a Samsung DeX docking station. `extern SDL_DECLSPEC bool SDLCALL SDL_IsDeXMode ( void )` |
| [`os\SDL_IsTV`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L643) | Query if the current device is a TV. `extern SDL_DECLSPEC bool SDLCALL SDL_IsTV ( void )` |
| [`os\SDL_IsTablet`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L630) | Query if the current device is a tablet. `extern SDL_DECLSPEC bool SDLCALL SDL_IsTablet ( void )` |
| [`os\SDL_OnApplicationDidChangeStatusBarOrientation`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L791) | Let iOS apps with external event handling report onApplicationDidChangeStatusBarOrientation. `extern SDL_DECLSPEC void SDLCALL SDL_OnApplicationDidChangeStatusBarOrientation ( void )` |
| [`os\SDL_OnApplicationDidEnterBackground`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L738) | Let iOS apps with external event handling report onApplicationDidEnterBackground. `extern SDL_DECLSPEC void SDLCALL SDL_OnApplicationDidEnterBackground ( void )` |
| [`os\SDL_OnApplicationDidEnterForeground`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L772) | Let iOS apps with external event handling report onApplicationDidBecomeActive. `extern SDL_DECLSPEC void SDLCALL SDL_OnApplicationDidEnterForeground ( void )` |
| [`os\SDL_OnApplicationDidReceiveMemoryWarning`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L704) | Let iOS apps with external event handling report onApplicationDidReceiveMemoryWarning. `extern SDL_DECLSPEC void SDLCALL SDL_OnApplicationDidReceiveMemoryWarning ( void )` |
| [`os\SDL_OnApplicationWillEnterBackground`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L721) | Let iOS apps with external event handling report onApplicationWillResignActive. `extern SDL_DECLSPEC void SDLCALL SDL_OnApplicationWillEnterBackground ( void )` |
| [`os\SDL_OnApplicationWillEnterForeground`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L755) | Let iOS apps with external event handling report onApplicationWillEnterForeground. `extern SDL_DECLSPEC void SDLCALL SDL_OnApplicationWillEnterForeground ( void )` |
| [`os\SDL_OnApplicationWillTerminate`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L687) | Let iOS apps with external event handling report onApplicationWillTerminate. `extern SDL_DECLSPEC void SDLCALL SDL_OnApplicationWillTerminate ( void )` |
| [`os\SDL_RequestAndroidPermission`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L571) | Request permissions at runtime, asynchronously. `extern SDL_DECLSPEC bool SDLCALL SDL_RequestAndroidPermission ( const char * permission , SDL_RequestAndroidPermissionCallback cb , void * userdata )` |
| [`os\SDL_SendAndroidBackButton`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L420) | Trigger the Android system back button behavior. `extern SDL_DECLSPEC void SDLCALL SDL_SendAndroidBackButton ( void )` |
| [`os\SDL_SendAndroidMessage`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L615) | Send a user command to SDLActivity. `extern SDL_DECLSPEC bool SDLCALL SDL_SendAndroidMessage ( Uint32 command , int param )` |
| [`os\SDL_SetLinuxThreadPriority`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L197) | Sets the UNIX nice value for a thread. `extern SDL_DECLSPEC bool SDLCALL SDL_SetLinuxThreadPriority ( Sint64 threadID , int priority )` |
| [`os\SDL_SetLinuxThreadPriorityAndPolicy`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L215) | Sets the priority (not nice level) and scheduling policy for a thread. `extern SDL_DECLSPEC bool SDLCALL SDL_SetLinuxThreadPriorityAndPolicy ( Sint64 threadID , int sdlPriority , int schedPolicy )` |
| [`os\SDL_SetWindowsMessageHook`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L96) | Set a callback for every Windows message, run before TranslateMessage(). `extern SDL_DECLSPEC void SDLCALL SDL_SetWindowsMessageHook ( SDL_WindowsMessageHook callback , void * userdata )` |
| [`os\SDL_SetX11EventHook`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L178) | Set a callback for every X11 event. `extern SDL_DECLSPEC void SDLCALL SDL_SetX11EventHook ( SDL_X11EventHook callback , void * userdata )` |
| [`os\SDL_SetiOSAnimationCallback`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L281) | `extern SDL_DECLSPEC bool SDLCALL SDL_SetiOSAnimationCallback ( SDL_Window * window , int interval , SDL_iOSAnimationCallback callback , void * callbackParam )` |
| [`os\SDL_SetiOSEventPump`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L296) | Use this function to enable or disable the SDL event pump on Apple iOS. `extern SDL_DECLSPEC void SDLCALL SDL_SetiOSEventPump ( bool enabled )` |
| [`os\SDL_ShowAndroidToast`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L599) | Shows an Android toast notification. `extern SDL_DECLSPEC bool SDLCALL SDL_ShowAndroidToast ( const char * message , int duration , int gravity , int xoffset , int yoffset )` |

#### `SDL3/SDL_version.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`os\SDL_GetRevision`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_version.h#L189) | Get the code revision of the SDL library that is linked against your program. `extern SDL_DECLSPEC const char * SDLCALL SDL_GetRevision ( void )` |
| [`os\SDL_GetVersion`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_version.h#L160) | Get the version of SDL that is linked against your program. `extern SDL_DECLSPEC int SDLCALL SDL_GetVersion ( void )` |

[Все группы операторов](../operators.ru.md)
