# SDL3

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)

Группа: `seq`.

<a id="library-platform-extra-sdl3"></a>
## SDL3

Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки.

[Справка библиотеки](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) · [Каталог операций](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `SDL3/SDL_properties.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`seq\SDL_ClearProperty`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L509) | Clear a property from a group of properties. `extern SDL_DECLSPEC bool SDLCALL SDL_ClearProperty ( SDL_PropertiesID props , const char * name )` |
| [`seq\SDL_CopyProperties`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L155) | Copy a group of properties. `extern SDL_DECLSPEC bool SDLCALL SDL_CopyProperties ( SDL_PropertiesID src , SDL_PropertiesID dst )` |
| [`seq\SDL_CreateProperties`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L134) | Create a group of properties. `extern SDL_DECLSPEC SDL_PropertiesID SDLCALL SDL_CreateProperties ( void )` |
| [`seq\SDL_DestroyProperties`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L564) | Destroy a group of properties. `extern SDL_DECLSPEC void SDLCALL SDL_DestroyProperties ( SDL_PropertiesID props )` |
| [`seq\SDL_EnumerateProperties`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L546) | Enumerate the properties contained in a group of properties. `extern SDL_DECLSPEC bool SDLCALL SDL_EnumerateProperties ( SDL_PropertiesID props , SDL_EnumeratePropertiesCallback callback , void * userdata )` |
| [`seq\SDL_GetBooleanProperty`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L495) | Get a boolean property from a group of properties. `extern SDL_DECLSPEC bool SDLCALL SDL_GetBooleanProperty ( SDL_PropertiesID props , const char * name , bool default_value )` |
| [`seq\SDL_GetFloatProperty`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L473) | Get a floating point property from a group of properties. `extern SDL_DECLSPEC float SDLCALL SDL_GetFloatProperty ( SDL_PropertiesID props , const char * name , float default_value )` |
| [`seq\SDL_GetGlobalProperties`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L118) | Get the global SDL properties. `extern SDL_DECLSPEC SDL_PropertiesID SDLCALL SDL_GetGlobalProperties ( void )` |
| [`seq\SDL_GetNumberProperty`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L451) | Get a number property from a group of properties. `extern SDL_DECLSPEC Sint64 SDLCALL SDL_GetNumberProperty ( SDL_PropertiesID props , const char * name , Sint64 default_value )` |
| [`seq\SDL_GetPointerProperty`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L405) | Get a pointer property from a group of properties. `extern SDL_DECLSPEC void * SDLCALL SDL_GetPointerProperty ( SDL_PropertiesID props , const char * name , void * default_value )` |
| [`seq\SDL_GetPropertyType`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L372) | Get the type of a property in a group of properties. `extern SDL_DECLSPEC SDL_PropertyType SDLCALL SDL_GetPropertyType ( SDL_PropertiesID props , const char * name )` |
| [`seq\SDL_GetStringProperty`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L429) | Get a string property from a group of properties. `extern SDL_DECLSPEC const char * SDLCALL SDL_GetStringProperty ( SDL_PropertiesID props , const char * name , const char * default_value )` |
| [`seq\SDL_HasProperty`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L356) | `extern SDL_DECLSPEC bool SDLCALL SDL_HasProperty ( SDL_PropertiesID props , const char * name )` |
| [`seq\SDL_LockProperties`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L179) | Lock a group of properties. `extern SDL_DECLSPEC bool SDLCALL SDL_LockProperties ( SDL_PropertiesID props )` |
| [`seq\SDL_SetBooleanProperty`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L341) | Set a boolean property in a group of properties. `extern SDL_DECLSPEC bool SDLCALL SDL_SetBooleanProperty ( SDL_PropertiesID props , const char * name , bool value )` |
| [`seq\SDL_SetFloatProperty`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L324) | Set a floating point property in a group of properties. `extern SDL_DECLSPEC bool SDLCALL SDL_SetFloatProperty ( SDL_PropertiesID props , const char * name , float value )` |
| [`seq\SDL_SetNumberProperty`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L307) | Set an integer property in a group of properties. `extern SDL_DECLSPEC bool SDLCALL SDL_SetNumberProperty ( SDL_PropertiesID props , const char * name , Sint64 value )` |
| [`seq\SDL_SetPointerProperty`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L270) | Set a pointer property in a group of properties. `extern SDL_DECLSPEC bool SDLCALL SDL_SetPointerProperty ( SDL_PropertiesID props , const char * name , void * value )` |
| [`seq\SDL_SetPointerPropertyWithCleanup`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L247) | Set a pointer property in a group of properties with a cleanup function that is called when the property is deleted. `extern SDL_DECLSPEC bool SDLCALL SDL_SetPointerPropertyWithCleanup ( SDL_PropertiesID props , const char * name , void * value , SDL_CleanupPropertyCallback cleanup , void * userdata )` |
| [`seq\SDL_SetStringProperty`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L290) | Set a string property in a group of properties. `extern SDL_DECLSPEC bool SDLCALL SDL_SetStringProperty ( SDL_PropertiesID props , const char * name , const char * value )` |
| [`seq\SDL_UnlockProperties`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L192) | Unlock a group of properties. `extern SDL_DECLSPEC void SDLCALL SDL_UnlockProperties ( SDL_PropertiesID props )` |

#### `SDL3/SDL_stdinc.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`seq\SDL_bsearch`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1981) | Perform a binary search on a previously sorted array. `extern SDL_DECLSPEC void * SDLCALL SDL_bsearch ( const void * key , const void * base , size_t nmemb , size_t size , SDL_CompareCallback compare )` |
| [`seq\SDL_bsearch_r`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2109) | Perform a binary search on a previously sorted array, passing a userdata pointer to the compare function. `extern SDL_DECLSPEC void * SDLCALL SDL_bsearch_r ( const void * key , const void * base , size_t nmemb , size_t size , SDL_CompareCallback_r compare , void * userdata )` |
| [`seq\SDL_qsort`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1931) | `extern SDL_DECLSPEC void SDLCALL SDL_qsort ( void * base , size_t nmemb , size_t size , SDL_CompareCallback compare )` |
| [`seq\SDL_qsort_r`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2051) | Sort an array, passing a userdata pointer to the compare function. `extern SDL_DECLSPEC void SDLCALL SDL_qsort_r ( void * base , size_t nmemb , size_t size , SDL_CompareCallback_r compare , void * userdata )` |

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)
