# Vectors — 2

Vectors — the cglm library.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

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

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v`, `src` | Input 4-component vectors (`vec4`). Array forms of `normalize` and `clamp` modify the vector in place; `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |
| `from`, `to`, `t`, `edge`, `edge0`, `edge1` | Interpolation endpoints and parameter `t`; `edge`, `edge0`, `edge1` specify `step`/`smoothstep` thresholds. |
| `n`, `eta` | For reflection, `n` is the normal; for refraction, `eta` is the refractive-index ratio. `angle` is in radians and `axis` specifies the rotation axis. |
| `mask` | `pack`/`unpack` converts `len` vectors between array and structure representations into `dst`; `mask` selects components for `swizzle`. |

- [`math\linear\glm_vec4_eqv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31526) — check if vector is equal to another (without epsilon)
- [`math\linear\glm_vec4_eqv_eps`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31539) — check if vector is equal to another (with epsilon)
- [`math\linear\glm_vec4_fill`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31552) — fill a vector with specified value
- [`math\linear\glm_vec4_floor`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31565) — floor of each vector item
- [`math\linear\glm_vec4_fract`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31578) — fractional part of each vector item
- [`math\linear\glm_vec4_hadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31591) — vector reduction by summation
- [`math\linear\glm_vec4_isinf`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31603) — check if one of items is INFINITY you should only use this in DEBUG mode or very critical asserts
- [`math\linear\glm_vec4_isnan`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31615) — check if one of items is NaN (not a number) you should only use this in DEBUG mode or very critical asserts
- [`math\linear\glm_vec4_isvalid`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31627) — check if all items are valid number you should only use this in DEBUG mode or very critical asserts
- [`math\linear\glm_vec4_lerp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31639) — linear interpolation between two vectors
- [`math\linear\glm_vec4_lerpc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31654) — linear interpolation between two vectors (clamped)
- [`math\linear\glm_vec4_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31669) — Create four dimensional vector from pointer
- [`math\linear\glm_vec4_max`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31682) — max value of vector
- [`math\linear\glm_vec4_maxadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31694) — add max of two vectors to result/dest
- [`math\linear\glm_vec4_maxsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31708) — sub max of two vectors to dest
- [`math\linear\glm_vec4_maxv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31722) — max values of vectors
- [`math\linear\glm_vec4_min`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31736) — min value of vector
- [`math\linear\glm_vec4_minadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31748) — add min of two vectors to result/dest
- [`math\linear\glm_vec4_minsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31762) — sub min of two vectors to dest
- [`math\linear\glm_vec4_minv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31776) — min values of vectors
- [`math\linear\glm_vec4_mix`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31790) — linear interpolation between two vectors
- [`math\linear\glm_vec4_mixc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31805) — linear interpolation between two vectors (clamped)
- [`math\linear\glm_vec4_mods`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31820) — mod of each vector item, result is written to dest (dest = v % s)
- [`math\linear\glm_vec4_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31834) — multiply two vectors (component-wise multiplication)
- [`math\linear\glm_vec4_muladd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31848) — mul two vectors and add result to dest
- [`math\linear\glm_vec4_muladds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31862) — mul vector with scalar and add result to sum
- [`math\linear\glm_vec4_mulsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31876) — mul two vectors and sub result to dest
- [`math\linear\glm_vec4_mulsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31890) — mul vector with scalar and sub result to dest
- [`math\linear\glm_vec4_negate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31904) — flip sign of all vec4 members
- [`math\linear\glm_vec4_negate_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31916) — negate vector components and store result in dest
- [`math\linear\glm_vec4_norm`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31929) — euclidean norm (magnitude), also called L2 norm this will give magnitude of vector in euclidean space
- [`math\linear\glm_vec4_norm2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31941) — norm * norm (magnitude) of vec
- [`math\linear\glm_vec4_norm_inf`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31953) — infinity norm of vec4 Also known as Maximum norm.
- [`math\linear\glm_vec4_norm_one`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31965) — L1 norm of vec4 Also known as Manhattan Distance or Taxicab norm.
- [`math\linear\glm_vec4_normalize`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31977) — normalize vec4 and store result in same vec
- [`math\linear\glm_vec4_normalize_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31989) — normalize vec4 to dest
- [`math\linear\glm_vec4_one`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32002)
- [`math\linear\glm_vec4_print`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32014)
- [`math\linear\glm_vec4_reflect`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32027) — reflection vector using an incident ray and a surface normal
- [`math\linear\glm_vec4_refract`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32041) — computes refraction vector for an incident vector and a surface normal.
- [`math\linear\glm_vec4_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32056) — multiply/scale vec4 vector with scalar: result = v * s
- [`math\linear\glm_vec4_scale_as`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32070) — make vec4 vector scale as specified: result = unit(v) * s
- [`math\linear\glm_vec4_sign`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32084) — get sign of 32 bit float as +1, -1, 0
- [`math\linear\glm_vec4_smoothinterp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32097) — smooth Hermite interpolation between two vectors
- [`math\linear\glm_vec4_smoothinterpc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32112) — smooth Hermite interpolation between two vectors (clamped)
- [`math\linear\glm_vec4_smoothstep`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32127) — threshold function with a smooth transition
- [`math\linear\glm_vec4_smoothstep_uni`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32142) — threshold function with a smooth transition (unidimensional)
- [`math\linear\glm_vec4_sqrt`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32157) — square root of each vector item
- [`math\linear\glm_vec4_step`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32170)
- [`math\linear\glm_vec4_stepr`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32184) — threshold a value with *vector* as the threshold condition is: (x < edge[i]) ? 0.0 : 1.0
- [`math\linear\glm_vec4_steps`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32198) — threshold each vector item with scalar condition is: (x[i] < edge) ? 0.0 : 1.0
- [`math\linear\glm_vec4_sub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32212) — subtract b vector from a vector store result in dest (d = a - b)
- [`math\linear\glm_vec4_subadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32226) — sub two vectors and add result to dest
- [`math\linear\glm_vec4_subs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32240) — subtract scalar from v vector store result in dest (d = v - vec(s))
- [`math\linear\glm_vec4_subsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32254) — sub two vectors and sub result to dest
- [`math\linear\glm_vec4_swap`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32268)
- [`math\linear\glm_vec4_swizzle`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32281)
- [`math\linear\glm_vec4_ucopy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32295) — copy all members of [a] to [dest]
- [`math\linear\glm_vec4_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32308)
- [`math\linear\glmc_perlin_vec4`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36771)
- [`math\linear\glmc_plane_normalize`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37734)


<a id="family-iv2"></a>
### Two-component integer vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v` | Input vectors of 2 integer components (`ivec2`); array `clamp` modifies it in place, while `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |

- [`math\linear\glmc_ivec2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33132)
- [`math\linear\glmc_ivec2_abs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33145)
- [`math\linear\glmc_ivec2_add`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33158)
- [`math\linear\glmc_ivec2_addadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33172)
- [`math\linear\glmc_ivec2_addadds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33186)
- [`math\linear\glmc_ivec2_adds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33200)
- [`math\linear\glmc_ivec2_addsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33214)
- [`math\linear\glmc_ivec2_addsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33228)
- [`math\linear\glmc_ivec2_clamp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33242)
- [`math\linear\glmc_ivec2_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33256)
- [`math\linear\glmc_ivec2_cross`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33269)
- [`math\linear\glmc_ivec2_distance`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33282)
- [`math\linear\glmc_ivec2_distance2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33295)
- [`math\linear\glmc_ivec2_div`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33308)
- [`math\linear\glmc_ivec2_divs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33322)
- [`math\linear\glmc_ivec2_dot`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33336)
- [`math\linear\glmc_ivec2_eq`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33349)
- [`math\linear\glmc_ivec2_eqv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33362)
- [`math\linear\glmc_ivec2_fill`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33375)
- [`math\linear\glmc_ivec2_maxadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33388)
- [`math\linear\glmc_ivec2_maxsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33402)
- [`math\linear\glmc_ivec2_maxv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33416)
- [`math\linear\glmc_ivec2_minadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33430)
- [`math\linear\glmc_ivec2_minsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33444)
- [`math\linear\glmc_ivec2_minv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33458)
- [`math\linear\glmc_ivec2_mod`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33472)
- [`math\linear\glmc_ivec2_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33486)
- [`math\linear\glmc_ivec2_muladd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33500)
- [`math\linear\glmc_ivec2_muladds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33514)
- [`math\linear\glmc_ivec2_mulsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33528)
- [`math\linear\glmc_ivec2_mulsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33542)
- [`math\linear\glmc_ivec2_one`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33556)
- [`math\linear\glmc_ivec2_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33568)
- [`math\linear\glmc_ivec2_sub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33582)
- [`math\linear\glmc_ivec2_subadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33596)
- [`math\linear\glmc_ivec2_subadds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33610)
- [`math\linear\glmc_ivec2_subs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33624)
- [`math\linear\glmc_ivec2_subsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33638)
- [`math\linear\glmc_ivec2_subsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33652)
- [`math\linear\glmc_ivec2_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33666)


<a id="family-iv3"></a>
### Three-component integer vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v` | Input vectors of 3 integer components (`ivec3`); array `clamp` modifies it in place, while `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |

- [`math\linear\glmc_ivec3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33678)
- [`math\linear\glmc_ivec3_abs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33691)
- [`math\linear\glmc_ivec3_add`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33704)
- [`math\linear\glmc_ivec3_addadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33718)
- [`math\linear\glmc_ivec3_addadds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33732)
- [`math\linear\glmc_ivec3_adds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33746)
- [`math\linear\glmc_ivec3_addsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33760)
- [`math\linear\glmc_ivec3_addsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33774)
- [`math\linear\glmc_ivec3_clamp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33788)
- [`math\linear\glmc_ivec3_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33802)
- [`math\linear\glmc_ivec3_distance`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33815)
- [`math\linear\glmc_ivec3_distance2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33828)
- [`math\linear\glmc_ivec3_div`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33841)
- [`math\linear\glmc_ivec3_divs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33855)
- [`math\linear\glmc_ivec3_dot`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33869)
- [`math\linear\glmc_ivec3_eq`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33882)
- [`math\linear\glmc_ivec3_eqv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33895)
- [`math\linear\glmc_ivec3_fill`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33908)
- [`math\linear\glmc_ivec3_maxadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33921)
- [`math\linear\glmc_ivec3_maxsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33935)
- [`math\linear\glmc_ivec3_maxv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33949)
- [`math\linear\glmc_ivec3_minadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33963)
- [`math\linear\glmc_ivec3_minsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33977)
- [`math\linear\glmc_ivec3_minv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33991)
- [`math\linear\glmc_ivec3_mod`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34005)
- [`math\linear\glmc_ivec3_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34019)
- [`math\linear\glmc_ivec3_muladd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34033)
- [`math\linear\glmc_ivec3_muladds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34047)
- [`math\linear\glmc_ivec3_mulsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34061)
- [`math\linear\glmc_ivec3_mulsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34075)
- [`math\linear\glmc_ivec3_norm`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34089)
- [`math\linear\glmc_ivec3_norm2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34101)
- [`math\linear\glmc_ivec3_one`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34113)
- [`math\linear\glmc_ivec3_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34125)
- [`math\linear\glmc_ivec3_sub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34139)
- [`math\linear\glmc_ivec3_subadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34153)
- [`math\linear\glmc_ivec3_subadds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34167)
- [`math\linear\glmc_ivec3_subs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34181)
- [`math\linear\glmc_ivec3_subsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34195)
- [`math\linear\glmc_ivec3_subsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34209)
- [`math\linear\glmc_ivec3_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34223)


<a id="family-iv4"></a>
### Four-component integer vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v` | Input vectors of 4 integer components (`ivec4`); array `clamp` modifies it in place, while `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |

- [`math\linear\glmc_ivec4`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34235)
- [`math\linear\glmc_ivec4_abs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34249)
- [`math\linear\glmc_ivec4_add`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34262)
- [`math\linear\glmc_ivec4_addadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34276)
- [`math\linear\glmc_ivec4_addadds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34290)
- [`math\linear\glmc_ivec4_adds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34304)
- [`math\linear\glmc_ivec4_addsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34318)
- [`math\linear\glmc_ivec4_addsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34332)
- [`math\linear\glmc_ivec4_clamp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34346)
- [`math\linear\glmc_ivec4_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34360)
- [`math\linear\glmc_ivec4_distance`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34373)
- [`math\linear\glmc_ivec4_distance2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34386)
- [`math\linear\glmc_ivec4_maxadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34399)
- [`math\linear\glmc_ivec4_maxsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34413)
- [`math\linear\glmc_ivec4_maxv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34427)
- [`math\linear\glmc_ivec4_minadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34441)
- [`math\linear\glmc_ivec4_minsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34455)
- [`math\linear\glmc_ivec4_minv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34469)
- [`math\linear\glmc_ivec4_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34483)
- [`math\linear\glmc_ivec4_muladd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34497)
- [`math\linear\glmc_ivec4_muladds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34511)
- [`math\linear\glmc_ivec4_mulsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34525)
- [`math\linear\glmc_ivec4_mulsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34539)
- [`math\linear\glmc_ivec4_one`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34553)
- [`math\linear\glmc_ivec4_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34565)
- [`math\linear\glmc_ivec4_sub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34579)
- [`math\linear\glmc_ivec4_subadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34593)
- [`math\linear\glmc_ivec4_subadds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34607)
- [`math\linear\glmc_ivec4_subs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34621)
- [`math\linear\glmc_ivec4_subsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34635)
- [`math\linear\glmc_ivec4_subsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34649)
- [`math\linear\glmc_ivec4_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34663)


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

- [`math\linear\glmc_perlin_vec2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36747)
- [`math\linear\glmc_vec2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39116)
- [`math\linear\glmc_vec2_abs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39129)
- [`math\linear\glmc_vec2_add`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39142)
- [`math\linear\glmc_vec2_addadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39156)
- [`math\linear\glmc_vec2_adds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39170)
- [`math\linear\glmc_vec2_addsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39184)
- [`math\linear\glmc_vec2_center`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39198)
- [`math\linear\glmc_vec2_clamp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39212)
- [`math\linear\glmc_vec2_complex_conjugate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39226)
- [`math\linear\glmc_vec2_complex_div`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39239)
- [`math\linear\glmc_vec2_complex_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39253)
- [`math\linear\glmc_vec2_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39267)
- [`math\linear\glmc_vec2_cross`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39280)
- [`math\linear\glmc_vec2_distance`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39293)
- [`math\linear\glmc_vec2_distance2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39306)
- [`math\linear\glmc_vec2_div`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39319)
- [`math\linear\glmc_vec2_divs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39333)
- [`math\linear\glmc_vec2_dot`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39347)
- [`math\linear\glmc_vec2_eq`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39360)
- [`math\linear\glmc_vec2_eqv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39373)
- [`math\linear\glmc_vec2_fill`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39386)
- [`math\linear\glmc_vec2_floor`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39399)
- [`math\linear\glmc_vec2_fract`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39412)
- [`math\linear\glmc_vec2_lerp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39425)
- [`math\linear\glmc_vec2_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39440)
- [`math\linear\glmc_vec2_maxadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39453)
- [`math\linear\glmc_vec2_maxsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39467)
- [`math\linear\glmc_vec2_maxv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39481)
- [`math\linear\glmc_vec2_minadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39495)
- [`math\linear\glmc_vec2_minsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39509)
- [`math\linear\glmc_vec2_minv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39523)
- [`math\linear\glmc_vec2_mods`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39537)
- [`math\linear\glmc_vec2_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39551)
- [`math\linear\glmc_vec2_muladd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39565)
- [`math\linear\glmc_vec2_muladds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39579)
- [`math\linear\glmc_vec2_mulsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39593)
- [`math\linear\glmc_vec2_mulsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39607)
- [`math\linear\glmc_vec2_negate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39621)
- [`math\linear\glmc_vec2_negate_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39633)
- [`math\linear\glmc_vec2_norm`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39646)
- [`math\linear\glmc_vec2_norm2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39658)
- [`math\linear\glmc_vec2_normalize`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39670)
- [`math\linear\glmc_vec2_normalize_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39682)
- [`math\linear\glmc_vec2_one`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39695)
- [`math\linear\glmc_vec2_reflect`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39707)
- [`math\linear\glmc_vec2_refract`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39721)
- [`math\linear\glmc_vec2_rotate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39736)
- [`math\linear\glmc_vec2_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39750)
- [`math\linear\glmc_vec2_scale_as`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39764)
- [`math\linear\glmc_vec2_step`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39778)
- [`math\linear\glmc_vec2_stepr`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39792)
- [`math\linear\glmc_vec2_steps`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39806)
- [`math\linear\glmc_vec2_sub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39820)
- [`math\linear\glmc_vec2_subadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39834)
- [`math\linear\glmc_vec2_subs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39848)
- [`math\linear\glmc_vec2_subsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39862)
- [`math\linear\glmc_vec2_swap`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39876)
- [`math\linear\glmc_vec2_swizzle`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39889)
- [`math\linear\glmc_vec2_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39903)


<a id="family-v3"></a>
### Three-component vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v`, `src` | Input 3-component vectors (`vec3`). Array forms of `normalize` and `clamp` modify the vector in place; `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |
| `from`, `to`, `t` | Interpolation endpoints and parameter `t`; `edge`, `edge0`, `edge1` specify `step`/`smoothstep` thresholds. |
| `n`, `eta` | For reflection, `n` is the normal; for refraction, `eta` is the refractive-index ratio. `angle` is in radians and `axis` specifies the rotation axis. |

- [`math\linear\glmc_perlin_vec3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36759)
- [`math\linear\glmc_vec3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39915)
- [`math\linear\glmc_vec3_abs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39928)
- [`math\linear\glmc_vec3_add`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39941)
- [`math\linear\glmc_vec3_addadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39955)
- [`math\linear\glmc_vec3_adds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39969)
- [`math\linear\glmc_vec3_addsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39983)
- [`math\linear\glmc_vec3_angle`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39997)
- [`math\linear\glmc_vec3_broadcast`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40010)
- [`math\linear\glmc_vec3_center`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40023)
- [`math\linear\glmc_vec3_clamp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40037)
- [`math\linear\glmc_vec3_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40051)
- [`math\linear\glmc_vec3_cross`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40064)
- [`math\linear\glmc_vec3_crossn`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40078)
- [`math\linear\glmc_vec3_distance`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40092)
- [`math\linear\glmc_vec3_distance2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40105)
- [`math\linear\glmc_vec3_div`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40118)
- [`math\linear\glmc_vec3_divs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40132)
- [`math\linear\glmc_vec3_dot`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40146)
- [`math\linear\glmc_vec3_eq`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40159)
- [`math\linear\glmc_vec3_eq_all`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40172)
- [`math\linear\glmc_vec3_eq_eps`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40184)
- [`math\linear\glmc_vec3_eqv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40197)
- [`math\linear\glmc_vec3_eqv_eps`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40210)
- [`math\linear\glmc_vec3_faceforward`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40223)
- [`math\linear\glmc_vec3_fill`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40238)
- [`math\linear\glmc_vec3_floor`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40251)
- [`math\linear\glmc_vec3_fract`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40264)
- [`math\linear\glmc_vec3_hadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40277)
- [`math\linear\glmc_vec3_isinf`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40289)
- [`math\linear\glmc_vec3_isnan`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40301)
- [`math\linear\glmc_vec3_isvalid`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40313)
- [`math\linear\glmc_vec3_lerp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40325)
- [`math\linear\glmc_vec3_lerpc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40340)
- [`math\linear\glmc_vec3_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40355)
- [`math\linear\glmc_vec3_max`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40368)
- [`math\linear\glmc_vec3_maxadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40380)
- [`math\linear\glmc_vec3_maxsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40394)
- [`math\linear\glmc_vec3_maxv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40408)
- [`math\linear\glmc_vec3_min`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40422)
- [`math\linear\glmc_vec3_minadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40434)
- [`math\linear\glmc_vec3_minsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40448)
- [`math\linear\glmc_vec3_minv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40462)
- [`math\linear\glmc_vec3_mix`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40476)
- [`math\linear\glmc_vec3_mixc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40491)
- [`math\linear\glmc_vec3_mods`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40506)
- [`math\linear\glmc_vec3_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40520)
- [`math\linear\glmc_vec3_muladd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40534)
- [`math\linear\glmc_vec3_muladds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40548)
- [`math\linear\glmc_vec3_mulsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40562)
- [`math\linear\glmc_vec3_mulsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40576)
- [`math\linear\glmc_vec3_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40590)
- [`math\linear\glmc_vec3_negate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40604)
- [`math\linear\glmc_vec3_negate_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40616)
- [`math\linear\glmc_vec3_norm`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40629)
- [`math\linear\glmc_vec3_norm2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40641)
- [`math\linear\glmc_vec3_norm_inf`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40653)
- [`math\linear\glmc_vec3_norm_one`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40665)
- [`math\linear\glmc_vec3_normalize`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40677)
- [`math\linear\glmc_vec3_normalize_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40689)
- [`math\linear\glmc_vec3_one`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40702)
- [`math\linear\glmc_vec3_ortho`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40714)
- [`math\linear\glmc_vec3_print`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40727)
- [`math\linear\glmc_vec3_proj`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40740)
- [`math\linear\glmc_vec3_reflect`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40754)
- [`math\linear\glmc_vec3_refract`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40768)


[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
