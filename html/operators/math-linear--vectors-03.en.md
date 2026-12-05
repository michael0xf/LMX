# Vectors — 3

Vectors — the cglm library.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Group: `math\linear`.

Vector operations are grouped by component count. `dot` returns a scalar; three-dimensional `cross` returns a cross product, while its two-dimensional form returns `a₀b₁ − a₁b₀`. The `glm_`, `glmc_` and `glms_` variants provide different forms of the same interface families.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Adapters](../../docs/core_catalog/bindings/extras_cglm.lm3) | Vectors, matrices, quaternions and graphics transforms. |

<a id="purpose-vectors"></a>
## Vectors

Vector components, arithmetic, norms, directions and products.


<a id="family-v3"></a>
### Three-component vectors

- `math\linear\glmc_vec3_rotate`
- `math\linear\glmc_vec3_rotate_m3`
- `math\linear\glmc_vec3_rotate_m4`
- `math\linear\glmc_vec3_scale`
- `math\linear\glmc_vec3_scale_as`
- `math\linear\glmc_vec3_sign`
- `math\linear\glmc_vec3_smoothinterp`
- `math\linear\glmc_vec3_smoothinterpc`
- `math\linear\glmc_vec3_smoothstep`
- `math\linear\glmc_vec3_smoothstep_uni`
- `math\linear\glmc_vec3_sqrt`
- `math\linear\glmc_vec3_step`
- `math\linear\glmc_vec3_stepr`
- `math\linear\glmc_vec3_steps`
- `math\linear\glmc_vec3_sub`
- `math\linear\glmc_vec3_subadd`
- `math\linear\glmc_vec3_subs`
- `math\linear\glmc_vec3_subsub`
- `math\linear\glmc_vec3_swap`
- `math\linear\glmc_vec3_swizzle`
- `math\linear\glmc_vec3_zero`
- `math\linear\glms_cross`
- `math\linear\glms_dot`
- `math\linear\glms_normalize` — normalize vec3 and store result in same vec
- `math\linear\glms_perlin_vec3`
- `math\linear\glms_vec3` — init vec3 using vec4
- `math\linear\glms_vec3_`
- `math\linear\glms_vec3_abs`


<a id="family-v4"></a>
### Four-component vectors

- `math\linear\glmc_vec4`
- `math\linear\glmc_vec4_abs`
- `math\linear\glmc_vec4_add`
- `math\linear\glmc_vec4_addadd`
- `math\linear\glmc_vec4_adds`
- `math\linear\glmc_vec4_addsub`
- `math\linear\glmc_vec4_broadcast`
- `math\linear\glmc_vec4_clamp`
- `math\linear\glmc_vec4_copy`
- `math\linear\glmc_vec4_copy3`
- `math\linear\glmc_vec4_cubic`
- `math\linear\glmc_vec4_distance`
- `math\linear\glmc_vec4_distance2`
- `math\linear\glmc_vec4_div`
- `math\linear\glmc_vec4_divs`
- `math\linear\glmc_vec4_dot`
- `math\linear\glmc_vec4_eq`
- `math\linear\glmc_vec4_eq_all`
- `math\linear\glmc_vec4_eq_eps`
- `math\linear\glmc_vec4_eqv`
- `math\linear\glmc_vec4_eqv_eps`
- `math\linear\glmc_vec4_fill`
- `math\linear\glmc_vec4_floor`
- `math\linear\glmc_vec4_fract`
- `math\linear\glmc_vec4_hadd`
- `math\linear\glmc_vec4_isinf`
- `math\linear\glmc_vec4_isnan`
- `math\linear\glmc_vec4_isvalid`
- `math\linear\glmc_vec4_lerp`
- `math\linear\glmc_vec4_lerpc`
- `math\linear\glmc_vec4_make`
- `math\linear\glmc_vec4_max`
- `math\linear\glmc_vec4_maxadd`
- `math\linear\glmc_vec4_maxsub`
- `math\linear\glmc_vec4_maxv`
- `math\linear\glmc_vec4_min`
- `math\linear\glmc_vec4_minadd`
- `math\linear\glmc_vec4_minsub`
- `math\linear\glmc_vec4_minv`
- `math\linear\glmc_vec4_mix`
- `math\linear\glmc_vec4_mixc`
- `math\linear\glmc_vec4_mods`
- `math\linear\glmc_vec4_mul`
- `math\linear\glmc_vec4_muladd`
- `math\linear\glmc_vec4_muladds`
- `math\linear\glmc_vec4_mulsub`
- `math\linear\glmc_vec4_mulsubs`
- `math\linear\glmc_vec4_mulv`
- `math\linear\glmc_vec4_negate`
- `math\linear\glmc_vec4_negate_to`
- `math\linear\glmc_vec4_norm`
- `math\linear\glmc_vec4_norm2`
- `math\linear\glmc_vec4_norm_inf`
- `math\linear\glmc_vec4_norm_one`
- `math\linear\glmc_vec4_normalize`
- `math\linear\glmc_vec4_normalize_to`
- `math\linear\glmc_vec4_one`
- `math\linear\glmc_vec4_print`
- `math\linear\glmc_vec4_reflect`
- `math\linear\glmc_vec4_refract`
- `math\linear\glmc_vec4_scale`
- `math\linear\glmc_vec4_scale_as`
- `math\linear\glmc_vec4_sign`
- `math\linear\glmc_vec4_smoothinterp`
- `math\linear\glmc_vec4_smoothinterpc`
- `math\linear\glmc_vec4_smoothstep`
- `math\linear\glmc_vec4_smoothstep_uni`
- `math\linear\glmc_vec4_sqrt`
- `math\linear\glmc_vec4_step`
- `math\linear\glmc_vec4_stepr`
- `math\linear\glmc_vec4_steps`
- `math\linear\glmc_vec4_sub`
- `math\linear\glmc_vec4_subadd`
- `math\linear\glmc_vec4_subs`
- `math\linear\glmc_vec4_subsub`
- `math\linear\glmc_vec4_swap`
- `math\linear\glmc_vec4_swizzle`
- `math\linear\glmc_vec4_ucopy`
- `math\linear\glmc_vec4_zero`
- `math\linear\glms_perlin_vec4`
- `math\linear\glms_plane_normalize`


<a id="family-iv2"></a>
### Two-component integer vectors

- `math\linear\glms_ivec2` — init ivec2 using ivec3 or ivec4
- `math\linear\glms_ivec2_`
- `math\linear\glms_ivec2_abs`
- `math\linear\glms_ivec2_add`
- `math\linear\glms_ivec2_addadd`
- `math\linear\glms_ivec2_addadds`
- `math\linear\glms_ivec2_adds`
- `math\linear\glms_ivec2_addsub`
- `math\linear\glms_ivec2_addsubs`
- `math\linear\glms_ivec2_clamp`
- `math\linear\glms_ivec2_cross`
- `math\linear\glms_ivec2_distance`
- `math\linear\glms_ivec2_distance2`
- `math\linear\glms_ivec2_div`
- `math\linear\glms_ivec2_divs`
- `math\linear\glms_ivec2_dot`
- `math\linear\glms_ivec2_eq`
- `math\linear\glms_ivec2_eqv`
- `math\linear\glms_ivec2_fill`
- `math\linear\glms_ivec2_maxadd`
- `math\linear\glms_ivec2_maxsub`
- `math\linear\glms_ivec2_maxv`
- `math\linear\glms_ivec2_minadd`
- `math\linear\glms_ivec2_minsub`
- `math\linear\glms_ivec2_minv`
- `math\linear\glms_ivec2_mod`
- `math\linear\glms_ivec2_mul`
- `math\linear\glms_ivec2_muladd`
- `math\linear\glms_ivec2_muladds`
- `math\linear\glms_ivec2_mulsub`
- `math\linear\glms_ivec2_mulsubs`
- `math\linear\glms_ivec2_one`
- `math\linear\glms_ivec2_pack`
- `math\linear\glms_ivec2_print`
- `math\linear\glms_ivec2_scale`
- `math\linear\glms_ivec2_sub`
- `math\linear\glms_ivec2_subadd`
- `math\linear\glms_ivec2_subadds`
- `math\linear\glms_ivec2_subs`
- `math\linear\glms_ivec2_subsub`
- `math\linear\glms_ivec2_subsubs`
- `math\linear\glms_ivec2_unpack`
- `math\linear\glms_ivec2_zero`


<a id="family-iv3"></a>
### Three-component integer vectors

- `math\linear\glms_ivec3` — init ivec3 using ivec4
- `math\linear\glms_ivec3_`
- `math\linear\glms_ivec3_abs`
- `math\linear\glms_ivec3_add`
- `math\linear\glms_ivec3_addadd`
- `math\linear\glms_ivec3_addadds`
- `math\linear\glms_ivec3_adds`
- `math\linear\glms_ivec3_addsub`
- `math\linear\glms_ivec3_addsubs`
- `math\linear\glms_ivec3_clamp`
- `math\linear\glms_ivec3_distance`
- `math\linear\glms_ivec3_distance2`
- `math\linear\glms_ivec3_div`
- `math\linear\glms_ivec3_divs`
- `math\linear\glms_ivec3_dot`
- `math\linear\glms_ivec3_eq`
- `math\linear\glms_ivec3_eqv`
- `math\linear\glms_ivec3_fill`
- `math\linear\glms_ivec3_maxadd`
- `math\linear\glms_ivec3_maxsub`
- `math\linear\glms_ivec3_maxv`
- `math\linear\glms_ivec3_minadd`
- `math\linear\glms_ivec3_minsub`
- `math\linear\glms_ivec3_minv`
- `math\linear\glms_ivec3_mod`
- `math\linear\glms_ivec3_mul`
- `math\linear\glms_ivec3_muladd`
- `math\linear\glms_ivec3_muladds`
- `math\linear\glms_ivec3_mulsub`
- `math\linear\glms_ivec3_mulsubs`
- `math\linear\glms_ivec3_norm`
- `math\linear\glms_ivec3_norm2`
- `math\linear\glms_ivec3_one`
- `math\linear\glms_ivec3_pack`
- `math\linear\glms_ivec3_print`
- `math\linear\glms_ivec3_scale`
- `math\linear\glms_ivec3_sub`
- `math\linear\glms_ivec3_subadd`
- `math\linear\glms_ivec3_subadds`
- `math\linear\glms_ivec3_subs`
- `math\linear\glms_ivec3_subsub`
- `math\linear\glms_ivec3_subsubs`
- `math\linear\glms_ivec3_unpack`
- `math\linear\glms_ivec3_zero`


<a id="family-iv4"></a>
### Four-component integer vectors

- `math\linear\glms_ivec4` — init ivec4 using ivec3
- `math\linear\glms_ivec4_`
- `math\linear\glms_ivec4_abs`
- `math\linear\glms_ivec4_add`
- `math\linear\glms_ivec4_addadd`
- `math\linear\glms_ivec4_addadds`
- `math\linear\glms_ivec4_adds`
- `math\linear\glms_ivec4_addsub`
- `math\linear\glms_ivec4_addsubs`
- `math\linear\glms_ivec4_clamp`
- `math\linear\glms_ivec4_distance`
- `math\linear\glms_ivec4_distance2`
- `math\linear\glms_ivec4_maxadd`
- `math\linear\glms_ivec4_maxsub`
- `math\linear\glms_ivec4_maxv`
- `math\linear\glms_ivec4_minadd`
- `math\linear\glms_ivec4_minsub`
- `math\linear\glms_ivec4_minv`
- `math\linear\glms_ivec4_mul`
- `math\linear\glms_ivec4_muladd`
- `math\linear\glms_ivec4_muladds`
- `math\linear\glms_ivec4_mulsub`
- `math\linear\glms_ivec4_mulsubs`
- `math\linear\glms_ivec4_one`
- `math\linear\glms_ivec4_pack`
- `math\linear\glms_ivec4_print`
- `math\linear\glms_ivec4_scale`
- `math\linear\glms_ivec4_sub`
- `math\linear\glms_ivec4_subadd`
- `math\linear\glms_ivec4_subadds`
- `math\linear\glms_ivec4_subs`
- `math\linear\glms_ivec4_subsub`
- `math\linear\glms_ivec4_subsubs`
- `math\linear\glms_ivec4_unpack`
- `math\linear\glms_ivec4_zero`


<a id="family-v2"></a>
### Two-component vectors

- `math\linear\glms_perlin_vec2`
- `math\linear\glms_vec2` — init vec2 using vec2
- `math\linear\glms_vec2_`
- `math\linear\glms_vec2_abs`
- `math\linear\glms_vec2_add`
- `math\linear\glms_vec2_addadd`
- `math\linear\glms_vec2_adds`
- `math\linear\glms_vec2_addsub`
- `math\linear\glms_vec2_center`
- `math\linear\glms_vec2_clamp`
- `math\linear\glms_vec2_complex_conjugate`
- `math\linear\glms_vec2_complex_div`
- `math\linear\glms_vec2_complex_mul`
- `math\linear\glms_vec2_cross`
- `math\linear\glms_vec2_distance`
- `math\linear\glms_vec2_distance2`
- `math\linear\glms_vec2_div`
- `math\linear\glms_vec2_divs`
- `math\linear\glms_vec2_dot`
- `math\linear\glms_vec2_eq`
- `math\linear\glms_vec2_eq_all`
- `math\linear\glms_vec2_eq_eps`
- `math\linear\glms_vec2_eqv`
- `math\linear\glms_vec2_eqv_eps`
- `math\linear\glms_vec2_fill`
- `math\linear\glms_vec2_floor`
- `math\linear\glms_vec2_fract`
- `math\linear\glms_vec2_isinf`
- `math\linear\glms_vec2_isnan`
- `math\linear\glms_vec2_isvalid` — check if all items are valid number you should only use this in DEBUG mode or very critical asserts
- `math\linear\glms_vec2_lerp`
- `math\linear\glms_vec2_make`
- `math\linear\glms_vec2_max`
- `math\linear\glms_vec2_maxadd`
- `math\linear\glms_vec2_maxsub`
- `math\linear\glms_vec2_maxv`
- `math\linear\glms_vec2_min` — min value of vector
- `math\linear\glms_vec2_minadd`
- `math\linear\glms_vec2_minsub`
- `math\linear\glms_vec2_minv`
- `math\linear\glms_vec2_mods`
- `math\linear\glms_vec2_mul`
- `math\linear\glms_vec2_muladd`
- `math\linear\glms_vec2_muladds`
- `math\linear\glms_vec2_mulsub`
- `math\linear\glms_vec2_mulsubs`
- `math\linear\glms_vec2_negate`
- `math\linear\glms_vec2_norm`
- `math\linear\glms_vec2_norm2`
- `math\linear\glms_vec2_normalize`
- `math\linear\glms_vec2_one`
- `math\linear\glms_vec2_pack`
- `math\linear\glms_vec2_print`
- `math\linear\glms_vec2_reflect`
- `math\linear\glms_vec2_refract`
- `math\linear\glms_vec2_rotate`
- `math\linear\glms_vec2_scale`
- `math\linear\glms_vec2_scale_as`
- `math\linear\glms_vec2_sign`
- `math\linear\glms_vec2_sqrt`
- `math\linear\glms_vec2_step`
- `math\linear\glms_vec2_stepr`
- `math\linear\glms_vec2_steps`
- `math\linear\glms_vec2_sub`
- `math\linear\glms_vec2_subadd`
- `math\linear\glms_vec2_subs`
- `math\linear\glms_vec2_subsub`
- `math\linear\glms_vec2_unpack`
- `math\linear\glms_vec2_zero`


[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
