# Vectors — 2

Vectors — the cglm library.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\linear`.

Vector operations are grouped by component count. `dot` returns a scalar; three-dimensional `cross` returns a cross product, while its two-dimensional form returns `a₀b₁ − a₁b₀`. The `glm_`, `glmc_` and `glms_` variants provide different forms of the same interface families.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8117) | Vectors, matrices, quaternions and graphics transforms. |

<a id="purpose-vectors"></a>
## Vectors

Vector components, arithmetic, norms, directions and products.


<a id="family-v4"></a>
### Four-component vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v`, `src` | Input 4-component vectors (`vec4`). Array forms of `normalize` and `clamp` modify the vector in place; `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |
| `from`, `to`, `t`, `edge`, `edge0`, `edge1` | Interpolation endpoints and parameter `t`; `edge`, `edge0`, `edge1` specify `step`/`smoothstep` thresholds. |
| `n`, `eta` | For reflection, `n` is the normal; for refraction, `eta` is the refractive-index ratio. `angle` is in radians and `axis` specifies the rotation axis. |
| `mask` | `pack`/`unpack` converts `len` vectors between array and structure representations into `dst`; `mask` selects components for `swizzle`. |

- [`math\linear\vec4_eqv`](../../docs/core_catalog/bindings/math.lm2#L15023) — check if vector is equal to another (without epsilon)
- [`math\linear\vec4_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L15028) — check if vector is equal to another (with epsilon)
- [`math\linear\vec4_fill`](../../docs/core_catalog/bindings/math.lm2#L10820) — fill a vector with specified value
- [`math\linear\vec4_floor`](../../docs/core_catalog/bindings/math.lm2#L20915) — floor of each vector item
- [`math\linear\vec4_fract`](../../docs/core_catalog/bindings/math.lm2#L20920) — fractional part of each vector item
- [`math\linear\vec4_hadd`](../../docs/core_catalog/bindings/math.lm2#L20553) — vector reduction by summation
- [`math\linear\vec4_isinf`](../../docs/core_catalog/bindings/math.lm2#L20558) — check if one of items is INFINITY you should only use this in DEBUG mode or very critical asserts
- [`math\linear\vec4_isnan`](../../docs/core_catalog/bindings/math.lm2#L20563) — check if one of items is NaN (not a number) you should only use this in DEBUG mode or very critical asserts
- [`math\linear\vec4_isvalid`](../../docs/core_catalog/bindings/math.lm2#L20568) — check if all items are valid number you should only use this in DEBUG mode or very critical asserts
- [`math\linear\vec4_lerp`](../../docs/core_catalog/bindings/math.lm2#L12568) — linear interpolation between two vectors
- [`math\linear\vec4_lerpc`](../../docs/core_catalog/bindings/math.lm2#L12573) — linear interpolation between two vectors (clamped)
- [`math\linear\vec4_make`](../../docs/core_catalog/bindings/math.lm2#L13727) — Create four dimensional vector from pointer
- [`math\linear\vec4_max`](../../docs/core_catalog/bindings/math.lm2#L20573) — max value of vector
- [`math\linear\vec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L16367) — add max of two vectors to result/dest
- [`math\linear\vec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L16372) — sub max of two vectors to dest
- [`math\linear\vec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L16377) — max values of vectors
- [`math\linear\vec4_min`](../../docs/core_catalog/bindings/math.lm2#L20578) — min value of vector
- [`math\linear\vec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L16382) — add min of two vectors to result/dest
- [`math\linear\vec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L16387) — sub min of two vectors to dest
- [`math\linear\vec4_minv`](../../docs/core_catalog/bindings/math.lm2#L16392) — min values of vectors
- [`math\linear\vec4_mix`](../../docs/core_catalog/bindings/math.lm2#L12578) — linear interpolation between two vectors
- [`math\linear\vec4_mixc`](../../docs/core_catalog/bindings/math.lm2#L12583) — linear interpolation between two vectors (clamped)
- [`math\linear\vec4_mods`](../../docs/core_catalog/bindings/math.lm2#L11529) — mod of each vector item, result is written to dest (dest = v % s)
- [`math\linear\vec4_mul`](../../docs/core_catalog/bindings/math.lm2#L16397) — multiply two vectors (component-wise multiplication)
- [`math\linear\vec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L16402) — mul two vectors and add result to dest
- [`math\linear\vec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L11017) — mul vector with scalar and add result to sum
- [`math\linear\vec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L16407) — mul two vectors and sub result to dest
- [`math\linear\vec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L11022) — mul vector with scalar and sub result to dest
- [`math\linear\vec4_negate`](../../docs/core_catalog/bindings/math.lm2#L20583) — flip sign of all vec4 members
- [`math\linear\vec4_negate_to`](../../docs/core_catalog/bindings/math.lm2#L20925) — negate vector components and store result in dest
- [`math\linear\vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L20588) — euclidean norm (magnitude), also called L2 norm this will give magnitude of vector in euclidean space
- [`math\linear\vec4_norm2`](../../docs/core_catalog/bindings/math.lm2#L20593) — norm * norm (magnitude) of vec
- [`math\linear\vec4_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L20598) — infinity norm of vec4 Also known as Maximum norm.
- [`math\linear\vec4_norm_one`](../../docs/core_catalog/bindings/math.lm2#L20603) — L1 norm of vec4 Also known as Manhattan Distance or Taxicab norm.
- [`math\linear\vec4_normalize`](../../docs/core_catalog/bindings/math.lm2#L20608) — normalize vec4 and store result in same vec
- [`math\linear\vec4_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L20930) — normalize vec4 to dest
- [`math\linear\vec4_one`](../../docs/core_catalog/bindings/math.lm2#L20613)
- [`math\linear\vec4_print`](../../docs/core_catalog/bindings/math.lm2#L13225)
- [`math\linear\vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L21039) — reflection vector using an incident ray and a surface normal
- [`math\linear\vec4_refract`](../../docs/core_catalog/bindings/math.lm2#L12738) — computes refraction vector for an incident vector and a surface normal.
- [`math\linear\vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L11534) — multiply/scale vec4 vector with scalar: result = v * s
- [`math\linear\vec4_scale_as`](../../docs/core_catalog/bindings/math.lm2#L11539) — make vec4 vector scale as specified: result = unit(v) * s
- [`math\linear\vec4_sign`](../../docs/core_catalog/bindings/math.lm2#L20935) — get sign of 32 bit float as +1, -1, 0
- [`math\linear\vec4_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L12588) — smooth Hermite interpolation between two vectors
- [`math\linear\vec4_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L12593) — smooth Hermite interpolation between two vectors (clamped)
- [`math\linear\vec4_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L17057) — threshold function with a smooth transition
- [`math\linear\vec4_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L9126) — threshold function with a smooth transition (unidimensional)
- [`math\linear\vec4_sqrt`](../../docs/core_catalog/bindings/math.lm2#L20940) — square root of each vector item
- [`math\linear\vec4_step`](../../docs/core_catalog/bindings/math.lm2#L17115)
- [`math\linear\vec4_stepr`](../../docs/core_catalog/bindings/math.lm2#L11059) — threshold a value with *vector* as the threshold condition is: (x < edge[i]) ? 0.0 : 1.0
- [`math\linear\vec4_steps`](../../docs/core_catalog/bindings/math.lm2#L9416) — threshold each vector item with scalar condition is: (x[i] < edge) ? 0.0 : 1.0
- [`math\linear\vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L16412) — subtract b vector from a vector store result in dest (d = a - b)
- [`math\linear\vec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L16417) — sub two vectors and add result to dest
- [`math\linear\vec4_subs`](../../docs/core_catalog/bindings/math.lm2#L11544) — subtract scalar from v vector store result in dest (d = v - vec(s))
- [`math\linear\vec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L16422) — sub two vectors and sub result to dest
- [`math\linear\vec4_swap`](../../docs/core_catalog/bindings/math.lm2#L15033)
- [`math\linear\vec4_swizzle`](../../docs/core_catalog/bindings/math.lm2#L12178)
- [`math\linear\vec4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L20945) — copy all members of [a] to [dest]
- [`math\linear\vec4_zero`](../../docs/core_catalog/bindings/math.lm2#L20618)
- [`math\linear\glmc_perlin_vec4`](../../docs/core_catalog/bindings/math.lm2#L18887)
- [`math\linear\glmc_plane_normalize`](../../docs/core_catalog/bindings/math.lm2#L18857)


<a id="family-iv2"></a>
### Two-component integer vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v` | Input vectors of 2 integer components (`ivec2`); array `clamp` modifies it in place, while `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |

- [`math\linear\glmc_ivec2`](../../docs/core_catalog/bindings/math.lm2#L13738)
- [`math\linear\glmc_ivec2_abs`](../../docs/core_catalog/bindings/math.lm2#L20680)
- [`math\linear\glmc_ivec2_add`](../../docs/core_catalog/bindings/math.lm2#L15077)
- [`math\linear\glmc_ivec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L15082)
- [`math\linear\glmc_ivec2_addadds`](../../docs/core_catalog/bindings/math.lm2#L11859)
- [`math\linear\glmc_ivec2_adds`](../../docs/core_catalog/bindings/math.lm2#L12190)
- [`math\linear\glmc_ivec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L15087)
- [`math\linear\glmc_ivec2_addsubs`](../../docs/core_catalog/bindings/math.lm2#L11864)
- [`math\linear\glmc_ivec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L11806)
- [`math\linear\glmc_ivec2_copy`](../../docs/core_catalog/bindings/math.lm2#L16433)
- [`math\linear\glmc_ivec2_cross`](../../docs/core_catalog/bindings/math.lm2#L14368)
- [`math\linear\glmc_ivec2_distance`](../../docs/core_catalog/bindings/math.lm2#L14373)
- [`math\linear\glmc_ivec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L14378)
- [`math\linear\glmc_ivec2_div`](../../docs/core_catalog/bindings/math.lm2#L15092)
- [`math\linear\glmc_ivec2_divs`](../../docs/core_catalog/bindings/math.lm2#L12195)
- [`math\linear\glmc_ivec2_dot`](../../docs/core_catalog/bindings/math.lm2#L14383)
- [`math\linear\glmc_ivec2_eq`](../../docs/core_catalog/bindings/math.lm2#L11644)
- [`math\linear\glmc_ivec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L14388)
- [`math\linear\glmc_ivec2_fill`](../../docs/core_catalog/bindings/math.lm2#L11649)
- [`math\linear\glmc_ivec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L15097)
- [`math\linear\glmc_ivec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L15102)
- [`math\linear\glmc_ivec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L15107)
- [`math\linear\glmc_ivec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L15112)
- [`math\linear\glmc_ivec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L15117)
- [`math\linear\glmc_ivec2_minv`](../../docs/core_catalog/bindings/math.lm2#L15122)
- [`math\linear\glmc_ivec2_mod`](../../docs/core_catalog/bindings/math.lm2#L15127)
- [`math\linear\glmc_ivec2_mul`](../../docs/core_catalog/bindings/math.lm2#L15132)
- [`math\linear\glmc_ivec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L15137)
- [`math\linear\glmc_ivec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L11869)
- [`math\linear\glmc_ivec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L15142)
- [`math\linear\glmc_ivec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L11874)
- [`math\linear\glmc_ivec2_one`](../../docs/core_catalog/bindings/math.lm2#L19813)
- [`math\linear\glmc_ivec2_scale`](../../docs/core_catalog/bindings/math.lm2#L12200)
- [`math\linear\glmc_ivec2_sub`](../../docs/core_catalog/bindings/math.lm2#L15147)
- [`math\linear\glmc_ivec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L15152)
- [`math\linear\glmc_ivec2_subadds`](../../docs/core_catalog/bindings/math.lm2#L11879)
- [`math\linear\glmc_ivec2_subs`](../../docs/core_catalog/bindings/math.lm2#L12205)
- [`math\linear\glmc_ivec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L15157)
- [`math\linear\glmc_ivec2_subsubs`](../../docs/core_catalog/bindings/math.lm2#L11884)
- [`math\linear\glmc_ivec2_zero`](../../docs/core_catalog/bindings/math.lm2#L19818)


<a id="family-iv3"></a>
### Three-component integer vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v` | Input vectors of 3 integer components (`ivec3`); array `clamp` modifies it in place, while `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |

- [`math\linear\glmc_ivec3`](../../docs/core_catalog/bindings/math.lm2#L20654)
- [`math\linear\glmc_ivec3_abs`](../../docs/core_catalog/bindings/math.lm2#L20685)
- [`math\linear\glmc_ivec3_add`](../../docs/core_catalog/bindings/math.lm2#L15162)
- [`math\linear\glmc_ivec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L15167)
- [`math\linear\glmc_ivec3_addadds`](../../docs/core_catalog/bindings/math.lm2#L11889)
- [`math\linear\glmc_ivec3_adds`](../../docs/core_catalog/bindings/math.lm2#L12210)
- [`math\linear\glmc_ivec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L15172)
- [`math\linear\glmc_ivec3_addsubs`](../../docs/core_catalog/bindings/math.lm2#L11894)
- [`math\linear\glmc_ivec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L11811)
- [`math\linear\glmc_ivec3_copy`](../../docs/core_catalog/bindings/math.lm2#L16438)
- [`math\linear\glmc_ivec3_distance`](../../docs/core_catalog/bindings/math.lm2#L14393)
- [`math\linear\glmc_ivec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L14398)
- [`math\linear\glmc_ivec3_div`](../../docs/core_catalog/bindings/math.lm2#L15177)
- [`math\linear\glmc_ivec3_divs`](../../docs/core_catalog/bindings/math.lm2#L12215)
- [`math\linear\glmc_ivec3_dot`](../../docs/core_catalog/bindings/math.lm2#L14403)
- [`math\linear\glmc_ivec3_eq`](../../docs/core_catalog/bindings/math.lm2#L11654)
- [`math\linear\glmc_ivec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L14408)
- [`math\linear\glmc_ivec3_fill`](../../docs/core_catalog/bindings/math.lm2#L11659)
- [`math\linear\glmc_ivec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L15182)
- [`math\linear\glmc_ivec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L15187)
- [`math\linear\glmc_ivec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L15192)
- [`math\linear\glmc_ivec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L15197)
- [`math\linear\glmc_ivec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L15202)
- [`math\linear\glmc_ivec3_minv`](../../docs/core_catalog/bindings/math.lm2#L15207)
- [`math\linear\glmc_ivec3_mod`](../../docs/core_catalog/bindings/math.lm2#L15212)
- [`math\linear\glmc_ivec3_mul`](../../docs/core_catalog/bindings/math.lm2#L15217)
- [`math\linear\glmc_ivec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L15222)
- [`math\linear\glmc_ivec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L11899)
- [`math\linear\glmc_ivec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L15227)
- [`math\linear\glmc_ivec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L11904)
- [`math\linear\glmc_ivec3_norm`](../../docs/core_catalog/bindings/math.lm2#L19823)
- [`math\linear\glmc_ivec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L19828)
- [`math\linear\glmc_ivec3_one`](../../docs/core_catalog/bindings/math.lm2#L19833)
- [`math\linear\glmc_ivec3_scale`](../../docs/core_catalog/bindings/math.lm2#L12220)
- [`math\linear\glmc_ivec3_sub`](../../docs/core_catalog/bindings/math.lm2#L15232)
- [`math\linear\glmc_ivec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L15237)
- [`math\linear\glmc_ivec3_subadds`](../../docs/core_catalog/bindings/math.lm2#L11909)
- [`math\linear\glmc_ivec3_subs`](../../docs/core_catalog/bindings/math.lm2#L12225)
- [`math\linear\glmc_ivec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L15242)
- [`math\linear\glmc_ivec3_subsubs`](../../docs/core_catalog/bindings/math.lm2#L11914)
- [`math\linear\glmc_ivec3_zero`](../../docs/core_catalog/bindings/math.lm2#L19838)


<a id="family-iv4"></a>
### Four-component integer vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v` | Input vectors of 4 integer components (`ivec4`); array `clamp` modifies it in place, while `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |

- [`math\linear\glmc_ivec4`](../../docs/core_catalog/bindings/math.lm2#L12136)
- [`math\linear\glmc_ivec4_abs`](../../docs/core_catalog/bindings/math.lm2#L20690)
- [`math\linear\glmc_ivec4_add`](../../docs/core_catalog/bindings/math.lm2#L15247)
- [`math\linear\glmc_ivec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L15252)
- [`math\linear\glmc_ivec4_addadds`](../../docs/core_catalog/bindings/math.lm2#L11919)
- [`math\linear\glmc_ivec4_adds`](../../docs/core_catalog/bindings/math.lm2#L12230)
- [`math\linear\glmc_ivec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L15257)
- [`math\linear\glmc_ivec4_addsubs`](../../docs/core_catalog/bindings/math.lm2#L11924)
- [`math\linear\glmc_ivec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L11816)
- [`math\linear\glmc_ivec4_copy`](../../docs/core_catalog/bindings/math.lm2#L16443)
- [`math\linear\glmc_ivec4_distance`](../../docs/core_catalog/bindings/math.lm2#L14413)
- [`math\linear\glmc_ivec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L14418)
- [`math\linear\glmc_ivec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L15262)
- [`math\linear\glmc_ivec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L15267)
- [`math\linear\glmc_ivec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L15272)
- [`math\linear\glmc_ivec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L15277)
- [`math\linear\glmc_ivec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L15282)
- [`math\linear\glmc_ivec4_minv`](../../docs/core_catalog/bindings/math.lm2#L15287)
- [`math\linear\glmc_ivec4_mul`](../../docs/core_catalog/bindings/math.lm2#L15292)
- [`math\linear\glmc_ivec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L15297)
- [`math\linear\glmc_ivec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L11929)
- [`math\linear\glmc_ivec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L15302)
- [`math\linear\glmc_ivec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L11934)
- [`math\linear\glmc_ivec4_one`](../../docs/core_catalog/bindings/math.lm2#L19843)
- [`math\linear\glmc_ivec4_scale`](../../docs/core_catalog/bindings/math.lm2#L12235)
- [`math\linear\glmc_ivec4_sub`](../../docs/core_catalog/bindings/math.lm2#L15307)
- [`math\linear\glmc_ivec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L15312)
- [`math\linear\glmc_ivec4_subadds`](../../docs/core_catalog/bindings/math.lm2#L11939)
- [`math\linear\glmc_ivec4_subs`](../../docs/core_catalog/bindings/math.lm2#L12240)
- [`math\linear\glmc_ivec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L15317)
- [`math\linear\glmc_ivec4_subsubs`](../../docs/core_catalog/bindings/math.lm2#L11944)
- [`math\linear\glmc_ivec4_zero`](../../docs/core_catalog/bindings/math.lm2#L19848)


<a id="family-v2"></a>
### Two-component vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v`, `src` | Input 2-component vectors (`vec2`). Array forms of `normalize` and `clamp` modify the vector in place; `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minval`, `maxval` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |
| `from`, `to`, `t`, `edge` | Interpolation endpoints and parameter `t`; `edge`, `edge0`, `edge1` specify `step`/`smoothstep` thresholds. |
| `n`, `eta`, `angle` | For reflection, `n` is the normal; for refraction, `eta` is the refractive-index ratio. `angle` is in radians and `axis` specifies the rotation axis. |
| `mask` | `pack`/`unpack` converts `len` vectors between array and structure representations into `dst`; `mask` selects components for `swizzle`. |

- [`math\linear\glmc_perlin_vec2`](../../docs/core_catalog/bindings/math.lm2#L18877)
- [`math\linear\glmc_vec2`](../../docs/core_catalog/bindings/math.lm2#L13743)
- [`math\linear\glmc_vec2_abs`](../../docs/core_catalog/bindings/math.lm2#L20695)
- [`math\linear\glmc_vec2_add`](../../docs/core_catalog/bindings/math.lm2#L15327)
- [`math\linear\glmc_vec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L15332)
- [`math\linear\glmc_vec2_adds`](../../docs/core_catalog/bindings/math.lm2#L11374)
- [`math\linear\glmc_vec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L15337)
- [`math\linear\glmc_vec2_center`](../../docs/core_catalog/bindings/math.lm2#L15342)
- [`math\linear\glmc_vec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L10875)
- [`math\linear\glmc_vec2_complex_conjugate`](../../docs/core_catalog/bindings/math.lm2#L16448)
- [`math\linear\glmc_vec2_complex_div`](../../docs/core_catalog/bindings/math.lm2#L15347)
- [`math\linear\glmc_vec2_complex_mul`](../../docs/core_catalog/bindings/math.lm2#L15352)
- [`math\linear\glmc_vec2_copy`](../../docs/core_catalog/bindings/math.lm2#L16453)
- [`math\linear\glmc_vec2_cross`](../../docs/core_catalog/bindings/math.lm2#L14423)
- [`math\linear\glmc_vec2_distance`](../../docs/core_catalog/bindings/math.lm2#L14428)
- [`math\linear\glmc_vec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L14433)
- [`math\linear\glmc_vec2_div`](../../docs/core_catalog/bindings/math.lm2#L15357)
- [`math\linear\glmc_vec2_divs`](../../docs/core_catalog/bindings/math.lm2#L11379)
- [`math\linear\glmc_vec2_dot`](../../docs/core_catalog/bindings/math.lm2#L14438)
- [`math\linear\glmc_vec2_eq`](../../docs/core_catalog/bindings/math.lm2#L10710)
- [`math\linear\glmc_vec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L14443)
- [`math\linear\glmc_vec2_fill`](../../docs/core_catalog/bindings/math.lm2#L10715)
- [`math\linear\glmc_vec2_floor`](../../docs/core_catalog/bindings/math.lm2#L20700)
- [`math\linear\glmc_vec2_fract`](../../docs/core_catalog/bindings/math.lm2#L20705)
- [`math\linear\glmc_vec2_lerp`](../../docs/core_catalog/bindings/math.lm2#L12443)
- [`math\linear\glmc_vec2_make`](../../docs/core_catalog/bindings/math.lm2#L13652)
- [`math\linear\glmc_vec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L15362)
- [`math\linear\glmc_vec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L15367)
- [`math\linear\glmc_vec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L15372)
- [`math\linear\glmc_vec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L15377)
- [`math\linear\glmc_vec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L15382)
- [`math\linear\glmc_vec2_minv`](../../docs/core_catalog/bindings/math.lm2#L15387)
- [`math\linear\glmc_vec2_mods`](../../docs/core_catalog/bindings/math.lm2#L11384)
- [`math\linear\glmc_vec2_mul`](../../docs/core_catalog/bindings/math.lm2#L15392)
- [`math\linear\glmc_vec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L15397)
- [`math\linear\glmc_vec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L10932)
- [`math\linear\glmc_vec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L15402)
- [`math\linear\glmc_vec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L10937)
- [`math\linear\glmc_vec2_negate`](../../docs/core_catalog/bindings/math.lm2#L19853)
- [`math\linear\glmc_vec2_negate_to`](../../docs/core_catalog/bindings/math.lm2#L20710)
- [`math\linear\glmc_vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L19858)
- [`math\linear\glmc_vec2_norm2`](../../docs/core_catalog/bindings/math.lm2#L19863)
- [`math\linear\glmc_vec2_normalize`](../../docs/core_catalog/bindings/math.lm2#L19868)
- [`math\linear\glmc_vec2_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L20715)
- [`math\linear\glmc_vec2_one`](../../docs/core_catalog/bindings/math.lm2#L19873)
- [`math\linear\glmc_vec2_reflect`](../../docs/core_catalog/bindings/math.lm2#L21014)
- [`math\linear\glmc_vec2_refract`](../../docs/core_catalog/bindings/math.lm2#L12713)
- [`math\linear\glmc_vec2_rotate`](../../docs/core_catalog/bindings/math.lm2#L11357)
- [`math\linear\glmc_vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L11389)
- [`math\linear\glmc_vec2_scale_as`](../../docs/core_catalog/bindings/math.lm2#L11394)
- [`math\linear\glmc_vec2_step`](../../docs/core_catalog/bindings/math.lm2#L17090)
- [`math\linear\glmc_vec2_stepr`](../../docs/core_catalog/bindings/math.lm2#L11034)
- [`math\linear\glmc_vec2_steps`](../../docs/core_catalog/bindings/math.lm2#L9391)
- [`math\linear\glmc_vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L15407)
- [`math\linear\glmc_vec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L15412)
- [`math\linear\glmc_vec2_subs`](../../docs/core_catalog/bindings/math.lm2#L11399)
- [`math\linear\glmc_vec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L15417)
- [`math\linear\glmc_vec2_swap`](../../docs/core_catalog/bindings/math.lm2#L14448)
- [`math\linear\glmc_vec2_swizzle`](../../docs/core_catalog/bindings/math.lm2#L12153)
- [`math\linear\glmc_vec2_zero`](../../docs/core_catalog/bindings/math.lm2#L19878)


<a id="family-v3"></a>
### Three-component vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v`, `src` | Input 3-component vectors (`vec3`). Array forms of `normalize` and `clamp` modify the vector in place; `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |
| `from`, `to`, `t` | Interpolation endpoints and parameter `t`; `edge`, `edge0`, `edge1` specify `step`/`smoothstep` thresholds. |
| `n`, `eta` | For reflection, `n` is the normal; for refraction, `eta` is the refractive-index ratio. `angle` is in radians and `axis` specifies the rotation axis. |

- [`math\linear\glmc_perlin_vec3`](../../docs/core_catalog/bindings/math.lm2#L18882)
- [`math\linear\glmc_vec3`](../../docs/core_catalog/bindings/math.lm2#L20659)
- [`math\linear\glmc_vec3_abs`](../../docs/core_catalog/bindings/math.lm2#L20720)
- [`math\linear\glmc_vec3_add`](../../docs/core_catalog/bindings/math.lm2#L15422)
- [`math\linear\glmc_vec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L15427)
- [`math\linear\glmc_vec3_adds`](../../docs/core_catalog/bindings/math.lm2#L11404)
- [`math\linear\glmc_vec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L15432)
- [`math\linear\glmc_vec3_angle`](../../docs/core_catalog/bindings/math.lm2#L14453)
- [`math\linear\glmc_vec3_broadcast`](../../docs/core_catalog/bindings/math.lm2#L9363)
- [`math\linear\glmc_vec3_center`](../../docs/core_catalog/bindings/math.lm2#L15437)
- [`math\linear\glmc_vec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L10833)
- [`math\linear\glmc_vec3_copy`](../../docs/core_catalog/bindings/math.lm2#L16458)
- [`math\linear\glmc_vec3_cross`](../../docs/core_catalog/bindings/math.lm2#L15442)
- [`math\linear\glmc_vec3_crossn`](../../docs/core_catalog/bindings/math.lm2#L15447)
- [`math\linear\glmc_vec3_distance`](../../docs/core_catalog/bindings/math.lm2#L14458)
- [`math\linear\glmc_vec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L14463)
- [`math\linear\glmc_vec3_div`](../../docs/core_catalog/bindings/math.lm2#L15452)
- [`math\linear\glmc_vec3_divs`](../../docs/core_catalog/bindings/math.lm2#L10942)
- [`math\linear\glmc_vec3_dot`](../../docs/core_catalog/bindings/math.lm2#L14468)
- [`math\linear\glmc_vec3_eq`](../../docs/core_catalog/bindings/math.lm2#L10720)
- [`math\linear\glmc_vec3_eq_all`](../../docs/core_catalog/bindings/math.lm2#L19883)
- [`math\linear\glmc_vec3_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L10725)
- [`math\linear\glmc_vec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L14473)
- [`math\linear\glmc_vec3_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L14478)
- [`math\linear\glmc_vec3_faceforward`](../../docs/core_catalog/bindings/math.lm2#L18769)
- [`math\linear\glmc_vec3_fill`](../../docs/core_catalog/bindings/math.lm2#L10730)
- [`math\linear\glmc_vec3_floor`](../../docs/core_catalog/bindings/math.lm2#L20725)
- [`math\linear\glmc_vec3_fract`](../../docs/core_catalog/bindings/math.lm2#L20730)
- [`math\linear\glmc_vec3_hadd`](../../docs/core_catalog/bindings/math.lm2#L19888)
- [`math\linear\glmc_vec3_isinf`](../../docs/core_catalog/bindings/math.lm2#L19893)
- [`math\linear\glmc_vec3_isnan`](../../docs/core_catalog/bindings/math.lm2#L19898)
- [`math\linear\glmc_vec3_isvalid`](../../docs/core_catalog/bindings/math.lm2#L19903)
- [`math\linear\glmc_vec3_lerp`](../../docs/core_catalog/bindings/math.lm2#L12448)
- [`math\linear\glmc_vec3_lerpc`](../../docs/core_catalog/bindings/math.lm2#L12453)
- [`math\linear\glmc_vec3_make`](../../docs/core_catalog/bindings/math.lm2#L13657)
- [`math\linear\glmc_vec3_max`](../../docs/core_catalog/bindings/math.lm2#L19908)
- [`math\linear\glmc_vec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L15457)
- [`math\linear\glmc_vec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L15462)
- [`math\linear\glmc_vec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L15467)
- [`math\linear\glmc_vec3_min`](../../docs/core_catalog/bindings/math.lm2#L19913)
- [`math\linear\glmc_vec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L15472)
- [`math\linear\glmc_vec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L15477)
- [`math\linear\glmc_vec3_minv`](../../docs/core_catalog/bindings/math.lm2#L15482)
- [`math\linear\glmc_vec3_mix`](../../docs/core_catalog/bindings/math.lm2#L12458)
- [`math\linear\glmc_vec3_mixc`](../../docs/core_catalog/bindings/math.lm2#L12463)
- [`math\linear\glmc_vec3_mods`](../../docs/core_catalog/bindings/math.lm2#L11409)
- [`math\linear\glmc_vec3_mul`](../../docs/core_catalog/bindings/math.lm2#L15050)
- [`math\linear\glmc_vec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L15487)
- [`math\linear\glmc_vec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L10947)
- [`math\linear\glmc_vec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L15492)
- [`math\linear\glmc_vec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L10952)
- [`math\linear\glmc_vec3_mulv`](../../docs/core_catalog/bindings/math.lm2#L15055)
- [`math\linear\glmc_vec3_negate`](../../docs/core_catalog/bindings/math.lm2#L19918)
- [`math\linear\glmc_vec3_negate_to`](../../docs/core_catalog/bindings/math.lm2#L20735)
- [`math\linear\glmc_vec3_norm`](../../docs/core_catalog/bindings/math.lm2#L19923)
- [`math\linear\glmc_vec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L19928)
- [`math\linear\glmc_vec3_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L19933)
- [`math\linear\glmc_vec3_norm_one`](../../docs/core_catalog/bindings/math.lm2#L19938)
- [`math\linear\glmc_vec3_normalize`](../../docs/core_catalog/bindings/math.lm2#L19943)
- [`math\linear\glmc_vec3_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L20740)
- [`math\linear\glmc_vec3_one`](../../docs/core_catalog/bindings/math.lm2#L19948)
- [`math\linear\glmc_vec3_ortho`](../../docs/core_catalog/bindings/math.lm2#L20745)
- [`math\linear\glmc_vec3_print`](../../docs/core_catalog/bindings/math.lm2#L13150)
- [`math\linear\glmc_vec3_proj`](../../docs/core_catalog/bindings/math.lm2#L15497)
- [`math\linear\glmc_vec3_reflect`](../../docs/core_catalog/bindings/math.lm2#L21019)
- [`math\linear\glmc_vec3_refract`](../../docs/core_catalog/bindings/math.lm2#L12718)


[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
