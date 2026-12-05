# Vectors — 4

Vectors — the cglm, libfixmatrix and linmath.h libraries.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Group: `math\linear`.

Vector operations are grouped by component count. `dot` returns a scalar; three-dimensional `cross` returns a cross product, while its two-dimensional form returns `a₀b₁ − a₁b₀`. The `glm_`, `glmc_` and `glms_` variants provide different forms of the same interface families.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| linmath.h | [Help](../../docs/core_catalog/bindings/base_linmath.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_linmath.lm3) | Small float vector, matrix and quaternion operations. |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Adapters](../../docs/core_catalog/bindings/extras_cglm.lm3) | Vectors, matrices, quaternions and graphics transforms. |
| libfixmatrix | [Help](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lmx) | [Adapters](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3) | Small matrices, vectors and quaternions built on libfixmath Q16.16 values. |

<a id="purpose-vectors"></a>
## Vectors

Vector components, arithmetic, norms, directions and products.


<a id="family-v3"></a>
### Three-component vectors

- `math\linear\glms_vec3_add`
- `math\linear\glms_vec3_addadd`
- `math\linear\glms_vec3_adds`
- `math\linear\glms_vec3_addsub`
- `math\linear\glms_vec3_angle`
- `math\linear\glms_vec3_broadcast`
- `math\linear\glms_vec3_center`
- `math\linear\glms_vec3_clamp`
- `math\linear\glms_vec3_cross`
- `math\linear\glms_vec3_crossn`
- `math\linear\glms_vec3_distance`
- `math\linear\glms_vec3_distance2`
- `math\linear\glms_vec3_div`
- `math\linear\glms_vec3_divs`
- `math\linear\glms_vec3_dot`
- `math\linear\glms_vec3_eq`
- `math\linear\glms_vec3_eq_all`
- `math\linear\glms_vec3_eq_eps`
- `math\linear\glms_vec3_eqv`
- `math\linear\glms_vec3_eqv_eps`
- `math\linear\glms_vec3_faceforward`
- `math\linear\glms_vec3_fill`
- `math\linear\glms_vec3_flipsign`
- `math\linear\glms_vec3_floor`
- `math\linear\glms_vec3_fract`
- `math\linear\glms_vec3_hadd`
- `math\linear\glms_vec3_isinf`
- `math\linear\glms_vec3_isnan`
- `math\linear\glms_vec3_isvalid`
- `math\linear\glms_vec3_lerp`
- `math\linear\glms_vec3_lerpc`
- `math\linear\glms_vec3_make`
- `math\linear\glms_vec3_max`
- `math\linear\glms_vec3_maxadd`
- `math\linear\glms_vec3_maxsub`
- `math\linear\glms_vec3_maxv`
- `math\linear\glms_vec3_min`
- `math\linear\glms_vec3_minadd`
- `math\linear\glms_vec3_minsub`
- `math\linear\glms_vec3_minv`
- `math\linear\glms_vec3_mix`
- `math\linear\glms_vec3_mixc`
- `math\linear\glms_vec3_mods`
- `math\linear\glms_vec3_mul`
- `math\linear\glms_vec3_muladd`
- `math\linear\glms_vec3_muladds`
- `math\linear\glms_vec3_mulsub`
- `math\linear\glms_vec3_mulsubs`
- `math\linear\glms_vec3_negate`
- `math\linear\glms_vec3_norm`
- `math\linear\glms_vec3_norm2`
- `math\linear\glms_vec3_norm_inf`
- `math\linear\glms_vec3_norm_one`
- `math\linear\glms_vec3_normalize`
- `math\linear\glms_vec3_one`
- `math\linear\glms_vec3_ortho`
- `math\linear\glms_vec3_pack`
- `math\linear\glms_vec3_print`
- `math\linear\glms_vec3_proj`
- `math\linear\glms_vec3_reflect`
- `math\linear\glms_vec3_refract`
- `math\linear\glms_vec3_rotate`
- `math\linear\glms_vec3_rotate_m3`
- `math\linear\glms_vec3_rotate_m4`
- `math\linear\glms_vec3_scale`
- `math\linear\glms_vec3_scale_as`
- `math\linear\glms_vec3_sign`
- `math\linear\glms_vec3_smoothinterp`
- `math\linear\glms_vec3_smoothinterpc`
- `math\linear\glms_vec3_smoothstep`
- `math\linear\glms_vec3_smoothstep_uni`
- `math\linear\glms_vec3_sqrt`
- `math\linear\glms_vec3_step`
- `math\linear\glms_vec3_stepr`
- `math\linear\glms_vec3_steps`
- `math\linear\glms_vec3_sub`
- `math\linear\glms_vec3_subadd`
- `math\linear\glms_vec3_subs`
- `math\linear\glms_vec3_subsub`
- `math\linear\glms_vec3_swizzle`
- `math\linear\glms_vec3_unpack`
- `math\linear\glms_vec3_zero`
- `math\linear\vec3_add`
- `math\linear\vec3_dup`
- `math\linear\vec3_len`
- `math\linear\vec3_max`
- `math\linear\vec3_min`
- `math\linear\vec3_mul_cross`
- `math\linear\vec3_mul_inner`
- `math\linear\vec3_norm`
- `math\linear\vec3_reflect`
- `math\linear\vec3_scale`
- `math\linear\vec3_sub`


<a id="family-v4"></a>
### Four-component vectors

- `math\linear\glms_vec4` — init vec4 using vec3
- `math\linear\glms_vec4_`
- `math\linear\glms_vec4_abs`
- `math\linear\glms_vec4_add`
- `math\linear\glms_vec4_addadd`
- `math\linear\glms_vec4_adds`
- `math\linear\glms_vec4_addsub`
- `math\linear\glms_vec4_broadcast`
- `math\linear\glms_vec4_clamp`
- `math\linear\glms_vec4_copy`
- `math\linear\glms_vec4_copy3`
- `math\linear\glms_vec4_cubic`
- `math\linear\glms_vec4_distance`
- `math\linear\glms_vec4_distance2`
- `math\linear\glms_vec4_div`
- `math\linear\glms_vec4_divs`
- `math\linear\glms_vec4_dot`
- `math\linear\glms_vec4_eq`
- `math\linear\glms_vec4_eq_all`
- `math\linear\glms_vec4_eq_eps`
- `math\linear\glms_vec4_eqv`
- `math\linear\glms_vec4_eqv_eps`
- `math\linear\glms_vec4_fill`
- `math\linear\glms_vec4_floor`
- `math\linear\glms_vec4_fract`
- `math\linear\glms_vec4_hadd`
- `math\linear\glms_vec4_isinf`
- `math\linear\glms_vec4_isnan`
- `math\linear\glms_vec4_isvalid`
- `math\linear\glms_vec4_lerp`
- `math\linear\glms_vec4_lerpc`
- `math\linear\glms_vec4_make`
- `math\linear\glms_vec4_max`
- `math\linear\glms_vec4_maxadd`
- `math\linear\glms_vec4_maxsub`
- `math\linear\glms_vec4_maxv`
- `math\linear\glms_vec4_min`
- `math\linear\glms_vec4_minadd`
- `math\linear\glms_vec4_minsub`
- `math\linear\glms_vec4_minv`
- `math\linear\glms_vec4_mix`
- `math\linear\glms_vec4_mixc`
- `math\linear\glms_vec4_mods`
- `math\linear\glms_vec4_mul`
- `math\linear\glms_vec4_muladd`
- `math\linear\glms_vec4_muladds`
- `math\linear\glms_vec4_mulsub`
- `math\linear\glms_vec4_mulsubs`
- `math\linear\glms_vec4_negate`
- `math\linear\glms_vec4_norm`
- `math\linear\glms_vec4_norm2`
- `math\linear\glms_vec4_norm_inf`
- `math\linear\glms_vec4_norm_one`
- `math\linear\glms_vec4_normalize`
- `math\linear\glms_vec4_one`
- `math\linear\glms_vec4_pack`
- `math\linear\glms_vec4_print`
- `math\linear\glms_vec4_reflect`
- `math\linear\glms_vec4_refract`
- `math\linear\glms_vec4_scale`
- `math\linear\glms_vec4_scale_as`
- `math\linear\glms_vec4_sign`
- `math\linear\glms_vec4_smoothinterp`
- `math\linear\glms_vec4_smoothinterpc`
- `math\linear\glms_vec4_smoothstep`
- `math\linear\glms_vec4_smoothstep_uni`
- `math\linear\glms_vec4_sqrt`
- `math\linear\glms_vec4_step`
- `math\linear\glms_vec4_stepr`
- `math\linear\glms_vec4_steps`
- `math\linear\glms_vec4_sub`
- `math\linear\glms_vec4_subadd`
- `math\linear\glms_vec4_subs`
- `math\linear\glms_vec4_subsub`
- `math\linear\glms_vec4_swizzle`
- `math\linear\glms_vec4_ucopy`
- `math\linear\glms_vec4_unpack`
- `math\linear\glms_vec4_zero`
- `math\linear\vec4_add`
- `math\linear\vec4_dup`
- `math\linear\vec4_len`
- `math\linear\vec4_max`
- `math\linear\vec4_min`
- `math\linear\vec4_mul_cross`
- `math\linear\vec4_mul_inner`
- `math\linear\vec4_norm`
- `math\linear\vec4_reflect`
- `math\linear\vec4_scale`
- `math\linear\vec4_sub`


<a id="family-fixed"></a>
### Q16.16 calculations

- `math\linear\v2d_add`
- `math\linear\v2d_div_s`
- `math\linear\v2d_dot`
- `math\linear\v2d_mul_s`
- `math\linear\v2d_norm`
- `math\linear\v2d_normalize`
- `math\linear\v2d_rotate`
- `math\linear\v2d_sub`
- `math\linear\v3d_add`
- `math\linear\v3d_cross`
- `math\linear\v3d_div_s`
- `math\linear\v3d_dot`
- `math\linear\v3d_mul_s`
- `math\linear\v3d_norm`
- `math\linear\v3d_normalize`
- `math\linear\v3d_sub`

<a id="example-capi_0200870c1a405c7c"></a>
#### Example: `math\linear\v2d_dot`

Take the dot product of vectors (1,2) and (3,4), obtaining 11 in Q16.16 encoding.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_numeric_extra_libfixmatrix\capi_0200870c1a405c7c(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_a` | A live v2d with x=65536 and y=131072 in raw fix16_t units. |
| `arg_b` | A live v2d with x=196608 and y=262144 in raw fix16_t units. |

Conditions of this example:

- Both vectors are borrowed and are unchanged by v2d_dot.

The example check expects: `720896`.

[LMX example](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lmx#L52) · [LMX test](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lmx#L74)


<a id="family-v2"></a>
### Two-component vectors

- `math\linear\vec2_add`
- `math\linear\vec2_dup`
- `math\linear\vec2_len`
- `math\linear\vec2_max`
- `math\linear\vec2_min`
- `math\linear\vec2_mul_inner`
- `math\linear\vec2_norm`
- `math\linear\vec2_scale`
- `math\linear\vec2_sub`

<a id="example-capi_5c0df10b87cda4a9"></a>
#### Example: `math\linear\vec2_len`

Compute the Euclidean length of the two-vector (3,4).

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_base_linmath\capi_5c0df10b87cda4a9(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `v` | A readable native vec2 with exactly two float elements [3.0, 4.0]. |

The example check expects: `5.0`.

[LMX example](../../docs/core_catalog/bindings/base_linmath.help.lmx#L43) · [LMX test](../../docs/core_catalog/bindings/base_linmath.help.lmx#L60)


[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
