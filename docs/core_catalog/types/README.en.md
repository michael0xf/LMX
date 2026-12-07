# Shared types and conversions at the L3/L2 boundary

Lingvamyxa (LMX) uses the ordinary type system for machine values, foreign
declarations and library-backed values. The canonical shared models are
[common_models.lmx](common_models.lmx), [converters.lmx](converters.lmx),
[backend_models.lmx](backend_models.lmx) and [abi_types.lmx](abi_types.lmx).
The [C ABI registry](abi_registry.lmx) records type plans; the
[native adapters](native_adapters/README.md) contain concrete conversion bodies.
A model description alone does not establish that a particular native call
has been implemented and checked. [Русский справочник](README.ru.md).

<a id="type-registry"></a>
## Types, conversions and implementation code

A complete TYPE has a canonical TypeRef. Its description, converter and numeric
context are ordinary reachable data and methods. A library name selects an
implementation of that contract. Equal sizes do not make native types
interchangeable. See the [TypeRef contract](../../spec/TYPE_REFERENCES.md),
[conversion context](../../spec/LMX_semantics.en.md#conversion-context) and
[L2 C boundary](../../spec/L2_spec_en.md#c-argument-types).

| LMX type or form | Value conveyed | Implementation and conversion |
| --- | --- | --- |
| `char`, `int`, `unsigned`, `size_t`, `float`, `double` | A corresponding C99 machine value for the selected target. | `SCALARS` and `type_requirement` in [native_bindings.py](../tools/native_bindings.py), with the selected C compiler. C `unsigned int` is emitted as `unsigned`. |
| `c.T`, `@c.T` and generated `c.lmx_…` | A foreign typedef, record, enum, pointer or compound declarator with its source qualifiers. | The library's actual header; `type_requirement`, `alias_declaration` and `emit_header` in [native_bindings.py](../tools/native_bindings.py) preserve the exact declaration in a generated native header. |
| Typed native callback | A function pointer with exact arguments, result and calling convention. | The source header's callback typedef or declaration macro; the same [generator](../tools/native_bindings.py) emits its native alias. [signature_adapters.lm2](../bridge/signature_adapters.lm2) describes its relationship to an LMX callable. |
| `[]lmx` for C `...` | One ordinary Array argument of lmx-links to typed Structures carrying additional values. | A native specialization reads the elements and forms C actuals; ordinary C-call emission is `Emitter.door` in [compiler.py](https://github.com/michael0xf/LMX/blob/main/lmx-dev/bootstrap/compiler.py). [Argument Array](#c-varargs). |
| `c.va_list` | Native variadic traversal state within a valid native activation. | The target ABI's `<stdarg.h>`, `va_start`/`va_copy`/`va_end`. An adapter retaining it at a high-level boundary uses the ordinary `BridgeAbi\VaList` model in [abi_types.lmx](abi_types.lmx), with an explicit owner and activation. |
| `bigint` | An integer of arbitrary supported precision. | `base:libtommath`, target `LMX::tommath`; `lmx_ref_bigint_parse/add/text` in [numeric_provider.c](../new_primitives/numeric_provider.c), with native `mp_int` from [LibTomMath](https://github.com/michael0xf/LMX/tree/main/third_party/lmx_c99_compact/vendor/libtommath). |
| `decimal` | A decimal value with explicit precision, rounding, exponent profile and quantum. | `base:mpdecimal`, target `LMX::mpdec`; `lmx_ref_decimal_parse/add/text` in [numeric_provider.c](../new_primitives/numeric_provider.c), with native `mpd_t` and [MPDecimal](https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c). |
| `real` | A binary number with selected precision, rounding and exponent limits. | `numeric_extra:libbf`, target `LMX::real`; `lmx_ref_real_parse/add/sqrt/text` in [real_provider.c](../new_primitives/real_provider.c), with native `bf_t` and [LibBF](https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/libbf/libbf.c). |

The [C ABI plans](abi_registry.lmx) also use machine-profile names such as
`schar`, `uchar`, `ushort`, `ulong`, `llong`, `ullong` and `flong`; for example,
`llong` describes `long long` and `flong` describes `long double`. `BASE_TYPES`
in [c_abi_types.py](c_abi_types.py) records those mappings. A particular adapter's
table takes its type from its own DATA: the native generator can preserve the
same C contract as `c.T` or an exact generated alias instead of using the
conversion plan's name.

[new_primitives/profiles.lmx](../new_primitives/profiles.lmx) records the numeric
bindings and contexts. `decimal` has explicit MPDecimal ↔ decNumber conversions;
LibBF `bfdec_t` requires its own compatible profile. `real` does not silently
narrow through `double`: `lmx_ref_real_to_binary64` performs a separate checked
narrowing. The provider reference code identifies concrete libraries and
operations. Integration with the current TypeRef ABI and the selected build is
checked separately, as described in the
[integration guide](../new_primitives/README.ru.md).

A capacity or direction annotation does not become a type. For example,
`SDL_OUT_Z_CAP(maxlen) char *` retains `char *`; `maxlen` and write access belong
to the argument contract. `LIBSSH2_ALLOC_FUNC((*callback))` expands to a concrete
function pointer according to
[libssh2.h](https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h).
Native facts retain source annotations, qualifiers, argument order and headers.

<a id="c-varargs"></a>
## One argument Array for C `...`

The adapter's DATA declares `[]lmx: varargs`: one ordinary Array argument of
lmx-links to typed Structures. The [type forms](../../spec/TYPE_DECLARATION_FORMS.md#2-composed-types-retain-their-order)
already define this Array; there is no separate variadic type. A native
specialization reads its elements in order and forms a finite C argument list
with default argument promotions. Ordinary `Emitter.door` in
[compiler.py](https://github.com/michael0xf/LMX/blob/main/lmx-dev/bootstrap/compiler.py)
emits the prepared call. The Array remains one LMX actual, preserving
[group boundaries](../../spec/LMX_semantics.en.md#whole-arguments).
The [classifier](c_abi_types.py) retains `REQUIRES_VARARGS_SPECIALIZATION`
until an executable specialization exists; the type description alone does
not establish a dynamic Array unpacker.

`c.va_list` is separate native `<stdarg.h>` state with its valid activation and
`va_start`/`va_copy`/`va_end` lifecycle. Casting the Array does not create it.
`BridgeAbi\VaList` in [abi_types.lmx](abi_types.lmx) retains explicit `state`
and `activation` under that native contract.

## Shared models and explicit conversion

The ordinary models in [common_models.lmx](common_models.lmx) describe buffers,
tensors, resources, callbacks, numeric contexts and structured application data.
An Array retains its declared element storage and its existing descriptor.
An admitted synchronous borrow can expose a correctly typed native pointer while
the owner and storage remain valid. A different representation requires an
explicit conversion with its actual bounds, layout and lifetime contract.

[converters.lmx](converters.lmx) describes those conversion interfaces, and
[backend_models.lmx](backend_models.lmx) connects them to concrete components.
The [C ABI guide](../../spec/C_ABI_TYPES_2026-11-29.md) distinguishes native
scalar conversions, pointers, records, callbacks and native state. The
[Russian model guide](README.ru.md) contains the complete per-model conditions
and examples of buffer, tensor, resource and callback ownership.
