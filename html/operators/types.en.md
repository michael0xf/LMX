# Types and implementations

[Basic operators](basic.en.md) · [All operator groups](../operators.en.md) · [Document catalog](../catalog.en.md)

This reference connects the LMX types in adapter DATA with their native representation and implementation code. C99 machine values keep the target platform's representation. Foreign declarations retain their header's exact type, while library-backed numbers use the concrete providers listed below. The complete contracts are in the [type registry](../../docs/core_catalog/types/README.en.md#type-registry) and the [L2 C interface](../../docs/spec/L2_spec_en.md#c-argument-types).

`c.T` means the native name `T`. `c.lmx_…` below denotes a generated alias name: the actual DATA and method reference contain its complete component-specific name and hash. The alias preserves a C declaration; it does not introduce a new primitive.

<a id="machine-types"></a>
## C99 values and native names

| LMX type | Native representation or conversion | Purpose | Exact backend library and code |
| --- | --- | --- | --- |
| `int` | C `int`. | Machine integer with the target's range. | Target C99 compiler; `SCALARS` and `type_requirement` in [native_bindings.py][native-generator]. |
| `unsigned` | C `unsigned int`. | Unsigned machine integer. | Target C99 compiler; the same [native declaration generator][native-generator]. |
| `char` | C `char`, including the target's signedness. | Character or byte storage as required by the API. | Target C99 compiler; [native_bindings.py][native-generator]. |
| `float`, `double` | C `float`, `double`. | Machine floating-point values with the selected C representation. | Target C99 compiler; [native_bindings.py][native-generator]. |
| `size_t` | C `size_t` from the native headers. | Object sizes, element counts and buffer lengths. | Target C library's `<stddef.h>` and the selected API header; [native_bindings.py][native-generator]. |
| `c._Bool`, `c.short`, `c.long`, `c.ptrdiff_t`, `c.uint32_t`, `c.wchar_t` | The exact single-name C type or typedef; standard headers and target availability still apply. | Other machine values without guessing their size or substituting a different typedef. | Target C99 compiler and headers; `type_requirement` in [native_bindings.py][native-generator] retains the native name. |
| `c.lmx_…` for a multiword scalar | A generated C typedef preserves, for example, `signed char`, `unsigned long long` or `long double`. | Preserve the complete native scalar spelling. | Target C99 compiler; `alias_declaration` and `emit_header` in [native_bindings.py][native-generator]. |
| `c.T`, for example `c.LIBSSH2_SESSION` | The library's typedef, record or enum with its exact declaration. | A value belonging to a particular native API and build. | The defining library header; for this example, [libssh2/include/libssh2.h][libssh2-header]. The [generator][native-generator] includes the selected header. |

These are the spellings used by the native adapter generator. Ordinary L2 source can also use the machine names accepted by its compiler profile; those names and their C spellings are recorded in [model.py][bootstrap-model] and `SCALAR_C` in [compiler.py][bootstrap-compiler]. An adapter's actual DATA is the authority for the spelling used by that adapter.

<a id="compound-types"></a>
## Pointers, arrays and callbacks

| LMX type | Native representation or conversion | Purpose | Exact backend library and code |
| --- | --- | --- | --- |
| `@`, `@int`, `@c.T`, `@@char` | Respectively `void *`, `int *`, `T *`, `char **` for these unqualified pointer forms. | Native addresses with the API's direction, bounds and lifetime contract. | Target C ABI; `type_requirement` in [native_bindings.py][native-generator]. |
| `c.lmx_…` for a qualified pointer | An exact typedef retains `const`, `volatile`, `restrict` and each pointer level, for example `const char *` or `char * const *`. | Preserve read access, pointer qualification and native aliasing requirements. | `type_source`, `alias_declaration` and `emit_header` in [native_bindings.py][native-generator], with the source header. |
| `c.lmx_…` for a native array parameter | C parameter adjustment changes only the outermost array dimension to a pointer; inner dimensions and qualifiers remain. | Pass native array storage with the declared shape. | `alias_declaration` in [native_bindings.py][native-generator]. A language `[]T` or `[N]T` retains its own Array descriptor; [raw-storage conversion](../../docs/spec/L2_spec_en.md#lowlevel-array) must account for shape and lifetime. |
| `c.SDL_CompareCallback` | The existing typedef `int (SDLCALL *)(const void *, const void *)` already contains the pointer. | A native comparison callback with SDL's calling convention. | [SDL3/SDL_stdinc.h][sdl-stdinc] defines the typedef; [SDL3/SDL_begin_code.h][sdl-begin] defines `SDLCALL`. |
| `@c.T` for a function typedef; `c.lmx_…` for an explicit function pointer | The exact result, arguments, pointer declarator and calling convention. A function typedef used as a C parameter receives its required pointer adjustment. | Native callbacks whose signature must be retained in full. | The source header and `type_requirement` / `alias_declaration` in [native_bindings.py][native-generator]. |

C qualifiers in a native typedef retain their C meaning. The language's own `const` and `immutable` rules are described under [qualification](../LMX_semantics.en.md#qualification).

### Concrete library declarations

| LMX type | Native representation or conversion | Purpose | Exact backend library and code |
| --- | --- | --- | --- |
| `@char`, or the exact qualified `c.lmx_…` for an annotated SDL buffer | For example, `SDL_OUT_Z_CAP(maxlen) char *` resolves to `char *`; capacity and write access remain in the argument contract. | SDL input/output buffers. An analysis annotation supplies contract information. | Annotation definitions and function declarations in [sdl3/include/SDL3/SDL_stdinc.h][sdl-stdinc]; `resolve_parameter` in [native_type_resolution.py][native-resolver]; typedef emission in [native_bindings.py][native-generator]. |
| `c.lmx_systems_libssh2_…` | Callback macros expand to typed function pointers. For example, `LIBSSH2_ALLOC_FUNC((*callback))` becomes `void *(*callback)(size_t, void **)`. | Allocation, reallocation, freeing, public-key signing, keyboard-interactive replies, security-key signing and password-change callbacks. | The seven macro declarations in [libssh2/include/libssh2.h][libssh2-header]; allocation callbacks are retained and invoked in [libssh2/src/session.c][libssh2-session], authentication callbacks in [libssh2/src/userauth.c][libssh2-userauth]. The [source resolver][native-resolver] expands the macros; the [native generator][native-generator] emits exact aliases. |
| `c.lmx_base_mbedtls_unsigned_readonly_char_32_a9d92676e9` | `unsigned const char (*)[32]`: a pointer to an array of 32 constant unsigned characters. | The session-id buffer returned by `mbedtls_ssl_session_get_id`. Its declared array extent and pointer nesting are preserved. | Declaration and inline implementation in [mbedtls/include/mbedtls/ssl.h][mbedtls-ssl]; `scan_decl` in [extract_inventory.py][declaration-parser] retains the nested result; [native_bindings.py][native-generator] emits its alias. |

<a id="numeric-types"></a>
## Library-backed numbers

These rows name the concrete reference providers and their payloads. Numeric context, ownership and explicit conversion are part of the type's contract; the selected build must integrate the provider with the current TypeRef ABI.

| LMX type | Native representation or conversion | Purpose | Exact backend library and code |
| --- | --- | --- | --- |
| `bigint` | `LmxRefBigint` owns a LibTomMath `mp_int *`. Text conversion and arithmetic preserve arbitrary supported integer precision. | Integers beyond the machine range. | `base:libtommath`, target `LMX::tommath`; [libtommath/tommath.h][tommath-header] and [bn_mp_add.c][tommath-add]. LMX binding: `lmx_ref_bigint_parse`, `lmx_ref_bigint_add`, `lmx_ref_bigint_text` in [numeric_provider.c][numeric-provider], with [payload declarations][numeric-header]. |
| `decimal` | `LmxRefDecimal` owns an MPDecimal `mpd_t *`; `LmxRefDecimalContext` carries precision, rounding, exponent limits and exactness policy. | Decimal arithmetic with an explicit quantum and numeric status. | `base:mpdecimal`, target `LMX::mpdec`; [mpdecimal/libmpdec/mpdecimal.c][mpdecimal-source]. LMX binding: `lmx_ref_decimal_parse`, `lmx_ref_decimal_add`, `lmx_ref_decimal_text` in [numeric_provider.c][numeric-provider], with [payload and context][numeric-header]. |
| `decimal` converted to/from `decNumber` | Explicit conversion creates separately owned native storage and applies the decimal context. | Interoperation with decNumber's decimal representation. | [decnumber/decNumber.c][decnumber-source]; `lmx_ref_decimal_to_decnumber` and `lmx_ref_decimal_from_decnumber` in [numeric_provider.c][numeric-provider]. |
| `real` | `LmxRefReal` contains LibBF `bf_t` and its owner; `LmxRefRealContext` supplies precision in bits, rounding and exponent limits. | Binary arithmetic at selected precision, including values beyond `double`. | `numeric_extra:libbf`, target `LMX::real`; [libbf/libbf.c][libbf-source] and [libbf.h][libbf-header]. LMX binding: `lmx_ref_real_parse`, `lmx_ref_real_add`, `lmx_ref_real_sqrt`, `lmx_ref_real_text` in [real_provider.c][real-provider], with [owner and context][real-header]. |
| `real` converted to `double` | Explicit checked narrowing through `lmx_ref_real_to_binary64`, with context and status. | Supply a native binary64 interface when its loss policy is accepted. | [real_provider.c][real-provider] calls LibBF's `bf_get_float64`; ordinary `real` operations keep the LibBF representation. |

The [backend model registry](../../docs/core_catalog/types/backend_models.lmx) records the selected components. The [conversion registry](../../docs/core_catalog/types/converters.lmx) identifies conversions and their implementation status; another library's similarly named C type requires its own conversion.

<a id="c-varargs"></a>
## Additional C arguments and native `va_list`

| LMX type | Native representation or conversion | Purpose | Exact backend library and code |
| --- | --- | --- | --- |
| `[]lmx` for a C `...` tail | One ordinary Array argument containing `lmx` links to typed Structures. The concrete adapter supplies the native arguments with C default argument promotions. | Extra arguments governed by the API's format, count or sentinel contract. | Ordinary finite C-call emission: `Emitter.door` in [compiler.py][bootstrap-compiler]. Native declarations: [native_bindings.py][native-generator]; the mapping is recorded by the [type classifier](../../docs/core_catalog/types/c_abi_types.py). |
| `c.va_list` | The target ABI's native variadic traversal state in a valid native activation. Initialization, copying and cleanup use `va_start`, `va_copy` and `va_end`. | Pass or traverse an already valid native argument list. | The target C library's `<stdarg.h>`. [native_bindings.py][native-generator] retains the native type; the high-level [BridgeAbi\VaList model](../../docs/core_catalog/types/abi_types.lmx) records owner state and activation. |

The DATA form is `[]lmx: varargs`: a single ordinary Array argument. Its conversion to C `...` belongs to the concrete adapter; the existing finite-call emitter does not implement generic dynamic Array unpacking. `c.va_list` keeps its native activation lifecycle. See [the array argument and its C conversion](../../docs/core_catalog/types/README.en.md#c-varargs).

[native-generator]: ../../docs/core_catalog/tools/native_bindings.py
[native-resolver]: ../../docs/core_catalog/tools/native_type_resolution.py
[declaration-parser]: ../../docs/core_catalog/tools/extract_inventory.py
[bootstrap-compiler]: https://github.com/michael0xf/LMX/blob/main/lmx-dev/bootstrap/compiler.py
[bootstrap-model]: https://github.com/michael0xf/LMX/blob/main/lmx-dev/bootstrap/model.py
[numeric-provider]: ../../docs/core_catalog/new_primitives/numeric_provider.c
[numeric-header]: ../../docs/core_catalog/new_primitives/numeric_provider.h
[real-provider]: ../../docs/core_catalog/new_primitives/real_provider.c
[real-header]: ../../docs/core_catalog/new_primitives/real_provider.h
[tommath-header]: https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/libtommath/tommath.h
[tommath-add]: https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_add.c
[mpdecimal-source]: https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c
[decnumber-source]: https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c
[libbf-source]: https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/libbf/libbf.c
[libbf-header]: https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/libbf/libbf.h
[sdl-stdinc]: https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h
[sdl-begin]: https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_begin_code.h
[libssh2-header]: https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h
[libssh2-session]: https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/libssh2/src/session.c
[libssh2-userauth]: https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/libssh2/src/userauth.c
[mbedtls-ssl]: https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h
