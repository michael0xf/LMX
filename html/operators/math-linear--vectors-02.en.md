# Vectors — 2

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


<a id="family-v4"></a>
### Four-component vectors

- `math\linear\glm_vec4_eqv` — check if vector is equal to another (without epsilon)
- `math\linear\glm_vec4_eqv_eps` — check if vector is equal to another (with epsilon)
- `math\linear\glm_vec4_fill` — fill a vector with specified value
- `math\linear\glm_vec4_floor` — floor of each vector item
- `math\linear\glm_vec4_fract` — fractional part of each vector item
- `math\linear\glm_vec4_hadd` — vector reduction by summation
- `math\linear\glm_vec4_isinf` — check if one of items is INFINITY you should only use this in DEBUG mode or very critical asserts
- `math\linear\glm_vec4_isnan` — check if one of items is NaN (not a number) you should only use this in DEBUG mode or very critical asserts
- `math\linear\glm_vec4_isvalid` — check if all items are valid number you should only use this in DEBUG mode or very critical asserts
- `math\linear\glm_vec4_lerp` — linear interpolation between two vectors
- `math\linear\glm_vec4_lerpc` — linear interpolation between two vectors (clamped)
- `math\linear\glm_vec4_make` — Create four dimensional vector from pointer
- `math\linear\glm_vec4_max` — max value of vector
- `math\linear\glm_vec4_maxadd` — add max of two vectors to result/dest
- `math\linear\glm_vec4_maxsub` — sub max of two vectors to dest
- `math\linear\glm_vec4_maxv` — max values of vectors
- `math\linear\glm_vec4_min` — min value of vector
- `math\linear\glm_vec4_minadd` — add min of two vectors to result/dest
- `math\linear\glm_vec4_minsub` — sub min of two vectors to dest
- `math\linear\glm_vec4_minv` — min values of vectors
- `math\linear\glm_vec4_mix` — linear interpolation between two vectors
- `math\linear\glm_vec4_mixc` — linear interpolation between two vectors (clamped)
- `math\linear\glm_vec4_mods` — mod of each vector item, result is written to dest (dest = v % s)
- `math\linear\glm_vec4_mul` — multiply two vectors (component-wise multiplication)
- `math\linear\glm_vec4_muladd` — mul two vectors and add result to dest
- `math\linear\glm_vec4_muladds` — mul vector with scalar and add result to sum
- `math\linear\glm_vec4_mulsub` — mul two vectors and sub result to dest
- `math\linear\glm_vec4_mulsubs` — mul vector with scalar and sub result to dest
- `math\linear\glm_vec4_negate` — flip sign of all vec4 members
- `math\linear\glm_vec4_negate_to` — negate vector components and store result in dest
- `math\linear\glm_vec4_norm` — euclidean norm (magnitude), also called L2 norm this will give magnitude of vector in euclidean space
- `math\linear\glm_vec4_norm2` — norm * norm (magnitude) of vec
- `math\linear\glm_vec4_norm_inf` — infinity norm of vec4 Also known as Maximum norm.
- `math\linear\glm_vec4_norm_one` — L1 norm of vec4 Also known as Manhattan Distance or Taxicab norm.
- `math\linear\glm_vec4_normalize` — normalize vec4 and store result in same vec
- `math\linear\glm_vec4_normalize_to` — normalize vec4 to dest
- `math\linear\glm_vec4_one`
- `math\linear\glm_vec4_print`
- `math\linear\glm_vec4_reflect` — reflection vector using an incident ray and a surface normal
- `math\linear\glm_vec4_refract` — computes refraction vector for an incident vector and a surface normal.
- `math\linear\glm_vec4_scale` — multiply/scale vec4 vector with scalar: result = v * s
- `math\linear\glm_vec4_scale_as` — make vec4 vector scale as specified: result = unit(v) * s
- `math\linear\glm_vec4_sign` — get sign of 32 bit float as +1, -1, 0
- `math\linear\glm_vec4_smoothinterp` — smooth Hermite interpolation between two vectors
- `math\linear\glm_vec4_smoothinterpc` — smooth Hermite interpolation between two vectors (clamped)
- `math\linear\glm_vec4_smoothstep` — threshold function with a smooth transition
- `math\linear\glm_vec4_smoothstep_uni` — threshold function with a smooth transition (unidimensional)
- `math\linear\glm_vec4_sqrt` — square root of each vector item
- `math\linear\glm_vec4_step`
- `math\linear\glm_vec4_stepr` — threshold a value with *vector* as the threshold condition is: (x < edge[i]) ? 0.0 : 1.0
- `math\linear\glm_vec4_steps` — threshold each vector item with scalar condition is: (x[i] < edge) ? 0.0 : 1.0
- `math\linear\glm_vec4_sub` — subtract b vector from a vector store result in dest (d = a - b)
- `math\linear\glm_vec4_subadd` — sub two vectors and add result to dest
- `math\linear\glm_vec4_subs` — subtract scalar from v vector store result in dest (d = v - vec(s))
- `math\linear\glm_vec4_subsub` — sub two vectors and sub result to dest
- `math\linear\glm_vec4_swap`
- `math\linear\glm_vec4_swizzle`
- `math\linear\glm_vec4_ucopy` — copy all members of [a] to [dest]
- `math\linear\glm_vec4_zero`
- `math\linear\glmc_perlin_vec4`
- `math\linear\glmc_plane_normalize`


<a id="family-iv2"></a>
### Two-component integer vectors

- `math\linear\glmc_ivec2`
- `math\linear\glmc_ivec2_abs`
- `math\linear\glmc_ivec2_add`
- `math\linear\glmc_ivec2_addadd`
- `math\linear\glmc_ivec2_addadds`
- `math\linear\glmc_ivec2_adds`
- `math\linear\glmc_ivec2_addsub`
- `math\linear\glmc_ivec2_addsubs`
- `math\linear\glmc_ivec2_clamp`
- `math\linear\glmc_ivec2_copy`
- `math\linear\glmc_ivec2_cross`
- `math\linear\glmc_ivec2_distance`
- `math\linear\glmc_ivec2_distance2`
- `math\linear\glmc_ivec2_div`
- `math\linear\glmc_ivec2_divs`
- `math\linear\glmc_ivec2_dot`
- `math\linear\glmc_ivec2_eq`
- `math\linear\glmc_ivec2_eqv`
- `math\linear\glmc_ivec2_fill`
- `math\linear\glmc_ivec2_maxadd`
- `math\linear\glmc_ivec2_maxsub`
- `math\linear\glmc_ivec2_maxv`
- `math\linear\glmc_ivec2_minadd`
- `math\linear\glmc_ivec2_minsub`
- `math\linear\glmc_ivec2_minv`
- `math\linear\glmc_ivec2_mod`
- `math\linear\glmc_ivec2_mul`
- `math\linear\glmc_ivec2_muladd`
- `math\linear\glmc_ivec2_muladds`
- `math\linear\glmc_ivec2_mulsub`
- `math\linear\glmc_ivec2_mulsubs`
- `math\linear\glmc_ivec2_one`
- `math\linear\glmc_ivec2_scale`
- `math\linear\glmc_ivec2_sub`
- `math\linear\glmc_ivec2_subadd`
- `math\linear\glmc_ivec2_subadds`
- `math\linear\glmc_ivec2_subs`
- `math\linear\glmc_ivec2_subsub`
- `math\linear\glmc_ivec2_subsubs`
- `math\linear\glmc_ivec2_zero`


<a id="family-iv3"></a>
### Three-component integer vectors

- `math\linear\glmc_ivec3`
- `math\linear\glmc_ivec3_abs`
- `math\linear\glmc_ivec3_add`
- `math\linear\glmc_ivec3_addadd`
- `math\linear\glmc_ivec3_addadds`
- `math\linear\glmc_ivec3_adds`
- `math\linear\glmc_ivec3_addsub`
- `math\linear\glmc_ivec3_addsubs`
- `math\linear\glmc_ivec3_clamp`
- `math\linear\glmc_ivec3_copy`
- `math\linear\glmc_ivec3_distance`
- `math\linear\glmc_ivec3_distance2`
- `math\linear\glmc_ivec3_div`
- `math\linear\glmc_ivec3_divs`
- `math\linear\glmc_ivec3_dot`
- `math\linear\glmc_ivec3_eq`
- `math\linear\glmc_ivec3_eqv`
- `math\linear\glmc_ivec3_fill`
- `math\linear\glmc_ivec3_maxadd`
- `math\linear\glmc_ivec3_maxsub`
- `math\linear\glmc_ivec3_maxv`
- `math\linear\glmc_ivec3_minadd`
- `math\linear\glmc_ivec3_minsub`
- `math\linear\glmc_ivec3_minv`
- `math\linear\glmc_ivec3_mod`
- `math\linear\glmc_ivec3_mul`
- `math\linear\glmc_ivec3_muladd`
- `math\linear\glmc_ivec3_muladds`
- `math\linear\glmc_ivec3_mulsub`
- `math\linear\glmc_ivec3_mulsubs`
- `math\linear\glmc_ivec3_norm`
- `math\linear\glmc_ivec3_norm2`
- `math\linear\glmc_ivec3_one`
- `math\linear\glmc_ivec3_scale`
- `math\linear\glmc_ivec3_sub`
- `math\linear\glmc_ivec3_subadd`
- `math\linear\glmc_ivec3_subadds`
- `math\linear\glmc_ivec3_subs`
- `math\linear\glmc_ivec3_subsub`
- `math\linear\glmc_ivec3_subsubs`
- `math\linear\glmc_ivec3_zero`


<a id="family-iv4"></a>
### Four-component integer vectors

- `math\linear\glmc_ivec4`
- `math\linear\glmc_ivec4_abs`
- `math\linear\glmc_ivec4_add`
- `math\linear\glmc_ivec4_addadd`
- `math\linear\glmc_ivec4_addadds`
- `math\linear\glmc_ivec4_adds`
- `math\linear\glmc_ivec4_addsub`
- `math\linear\glmc_ivec4_addsubs`
- `math\linear\glmc_ivec4_clamp`
- `math\linear\glmc_ivec4_copy`
- `math\linear\glmc_ivec4_distance`
- `math\linear\glmc_ivec4_distance2`
- `math\linear\glmc_ivec4_maxadd`
- `math\linear\glmc_ivec4_maxsub`
- `math\linear\glmc_ivec4_maxv`
- `math\linear\glmc_ivec4_minadd`
- `math\linear\glmc_ivec4_minsub`
- `math\linear\glmc_ivec4_minv`
- `math\linear\glmc_ivec4_mul`
- `math\linear\glmc_ivec4_muladd`
- `math\linear\glmc_ivec4_muladds`
- `math\linear\glmc_ivec4_mulsub`
- `math\linear\glmc_ivec4_mulsubs`
- `math\linear\glmc_ivec4_one`
- `math\linear\glmc_ivec4_scale`
- `math\linear\glmc_ivec4_sub`
- `math\linear\glmc_ivec4_subadd`
- `math\linear\glmc_ivec4_subadds`
- `math\linear\glmc_ivec4_subs`
- `math\linear\glmc_ivec4_subsub`
- `math\linear\glmc_ivec4_subsubs`
- `math\linear\glmc_ivec4_zero`


<a id="family-v2"></a>
### Two-component vectors

- `math\linear\glmc_perlin_vec2`
- `math\linear\glmc_vec2`
- `math\linear\glmc_vec2_abs`
- `math\linear\glmc_vec2_add`
- `math\linear\glmc_vec2_addadd`
- `math\linear\glmc_vec2_adds`
- `math\linear\glmc_vec2_addsub`
- `math\linear\glmc_vec2_center`
- `math\linear\glmc_vec2_clamp`
- `math\linear\glmc_vec2_complex_conjugate`
- `math\linear\glmc_vec2_complex_div`
- `math\linear\glmc_vec2_complex_mul`
- `math\linear\glmc_vec2_copy`
- `math\linear\glmc_vec2_cross`
- `math\linear\glmc_vec2_distance`
- `math\linear\glmc_vec2_distance2`
- `math\linear\glmc_vec2_div`
- `math\linear\glmc_vec2_divs`
- `math\linear\glmc_vec2_dot`
- `math\linear\glmc_vec2_eq`
- `math\linear\glmc_vec2_eqv`
- `math\linear\glmc_vec2_fill`
- `math\linear\glmc_vec2_floor`
- `math\linear\glmc_vec2_fract`
- `math\linear\glmc_vec2_lerp`
- `math\linear\glmc_vec2_make`
- `math\linear\glmc_vec2_maxadd`
- `math\linear\glmc_vec2_maxsub`
- `math\linear\glmc_vec2_maxv`
- `math\linear\glmc_vec2_minadd`
- `math\linear\glmc_vec2_minsub`
- `math\linear\glmc_vec2_minv`
- `math\linear\glmc_vec2_mods`
- `math\linear\glmc_vec2_mul`
- `math\linear\glmc_vec2_muladd`
- `math\linear\glmc_vec2_muladds`
- `math\linear\glmc_vec2_mulsub`
- `math\linear\glmc_vec2_mulsubs`
- `math\linear\glmc_vec2_negate`
- `math\linear\glmc_vec2_negate_to`
- `math\linear\glmc_vec2_norm`
- `math\linear\glmc_vec2_norm2`
- `math\linear\glmc_vec2_normalize`
- `math\linear\glmc_vec2_normalize_to`
- `math\linear\glmc_vec2_one`
- `math\linear\glmc_vec2_reflect`
- `math\linear\glmc_vec2_refract`
- `math\linear\glmc_vec2_rotate`
- `math\linear\glmc_vec2_scale`
- `math\linear\glmc_vec2_scale_as`
- `math\linear\glmc_vec2_step`
- `math\linear\glmc_vec2_stepr`
- `math\linear\glmc_vec2_steps`
- `math\linear\glmc_vec2_sub`
- `math\linear\glmc_vec2_subadd`
- `math\linear\glmc_vec2_subs`
- `math\linear\glmc_vec2_subsub`
- `math\linear\glmc_vec2_swap`
- `math\linear\glmc_vec2_swizzle`
- `math\linear\glmc_vec2_zero`


<a id="family-v3"></a>
### Three-component vectors

- `math\linear\glmc_perlin_vec3`
- `math\linear\glmc_vec3`
- `math\linear\glmc_vec3_abs`
- `math\linear\glmc_vec3_add`
- `math\linear\glmc_vec3_addadd`
- `math\linear\glmc_vec3_adds`
- `math\linear\glmc_vec3_addsub`
- `math\linear\glmc_vec3_angle`
- `math\linear\glmc_vec3_broadcast`
- `math\linear\glmc_vec3_center`
- `math\linear\glmc_vec3_clamp`
- `math\linear\glmc_vec3_copy`
- `math\linear\glmc_vec3_cross`
- `math\linear\glmc_vec3_crossn`
- `math\linear\glmc_vec3_distance`
- `math\linear\glmc_vec3_distance2`
- `math\linear\glmc_vec3_div`
- `math\linear\glmc_vec3_divs`
- `math\linear\glmc_vec3_dot`
- `math\linear\glmc_vec3_eq`
- `math\linear\glmc_vec3_eq_all`
- `math\linear\glmc_vec3_eq_eps`
- `math\linear\glmc_vec3_eqv`
- `math\linear\glmc_vec3_eqv_eps`
- `math\linear\glmc_vec3_faceforward`
- `math\linear\glmc_vec3_fill`
- `math\linear\glmc_vec3_floor`
- `math\linear\glmc_vec3_fract`
- `math\linear\glmc_vec3_hadd`
- `math\linear\glmc_vec3_isinf`
- `math\linear\glmc_vec3_isnan`
- `math\linear\glmc_vec3_isvalid`
- `math\linear\glmc_vec3_lerp`
- `math\linear\glmc_vec3_lerpc`
- `math\linear\glmc_vec3_make`
- `math\linear\glmc_vec3_max`
- `math\linear\glmc_vec3_maxadd`
- `math\linear\glmc_vec3_maxsub`
- `math\linear\glmc_vec3_maxv`
- `math\linear\glmc_vec3_min`
- `math\linear\glmc_vec3_minadd`
- `math\linear\glmc_vec3_minsub`
- `math\linear\glmc_vec3_minv`
- `math\linear\glmc_vec3_mix`
- `math\linear\glmc_vec3_mixc`
- `math\linear\glmc_vec3_mods`
- `math\linear\glmc_vec3_mul`
- `math\linear\glmc_vec3_muladd`
- `math\linear\glmc_vec3_muladds`
- `math\linear\glmc_vec3_mulsub`
- `math\linear\glmc_vec3_mulsubs`
- `math\linear\glmc_vec3_mulv`
- `math\linear\glmc_vec3_negate`
- `math\linear\glmc_vec3_negate_to`
- `math\linear\glmc_vec3_norm`
- `math\linear\glmc_vec3_norm2`
- `math\linear\glmc_vec3_norm_inf`
- `math\linear\glmc_vec3_norm_one`
- `math\linear\glmc_vec3_normalize`
- `math\linear\glmc_vec3_normalize_to`
- `math\linear\glmc_vec3_one`
- `math\linear\glmc_vec3_ortho`
- `math\linear\glmc_vec3_print`
- `math\linear\glmc_vec3_proj`
- `math\linear\glmc_vec3_reflect`
- `math\linear\glmc_vec3_refract`


[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
