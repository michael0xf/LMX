# Vectors — 1

Vectors — the cglm library.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\linear`.

Vector operations are grouped by component count. `dot` returns a scalar; three-dimensional `cross` returns a cross product, while its two-dimensional form returns `a₀b₁ − a₁b₀`. The `glm_`, `glmc_` and `glms_` variants provide different forms of the same interface families.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L9029) | Vectors, matrices, quaternions and graphics transforms. |

<a id="purpose-vectors"></a>
## Vectors

Vector components, arithmetic, norms, directions and products.


<a id="family-v3"></a>
### Three-component vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v`, `src` | Input 3-component vectors (`vec3`). Array forms of `normalize` and `clamp` modify the vector in place; `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |
| `from`, `to`, `t`, `edge`, `edge0`, `edge1` | Interpolation endpoints and parameter `t`; `edge`, `edge0`, `edge1` specify `step`/`smoothstep` thresholds. |
| `n`, `eta`, `angle`, `axis` | For reflection, `n` is the normal; for refraction, `eta` is the refractive-index ratio. `angle` is in radians and `axis` specifies the rotation axis. |
| `mask` | `pack`/`unpack` converts `len` vectors between array and structure representations into `dst`; `mask` selects components for `swizzle`. |

- [`math\linear\cross`](../../docs/core_catalog/bindings/math.lm2#L47807)
- [`math\linear\dot`](../../docs/core_catalog/bindings/math.lm2#L47813)
- [`math\linear\normalize`](../../docs/core_catalog/bindings/math.lm2#L49677) — normalize vec3 and store result in same vec
- [`math\linear\normalize_to`](../../docs/core_catalog/bindings/math.lm2#L49678) — normalize vec3 to dest
- [`math\linear\perlin_vec3`](../../docs/core_catalog/bindings/math.lm2#L49712)
- [`math\linear\vec3`](../../docs/core_catalog/bindings/math.lm2#L50024) — init vec3 using vec4
- [`math\linear\vec3_abs`](../../docs/core_catalog/bindings/math.lm2#L50025) — absolute value of each vector item
- [`math\linear\vec3_add`](../../docs/core_catalog/bindings/math.lm2#L50026) — add a vector to b vector store result in dest
- [`math\linear\vec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L50027) — add two vectors and add result to sum
- [`math\linear\vec3_adds`](../../docs/core_catalog/bindings/math.lm2#L50028) — add scalar to v vector store result in dest (d = v + s)
- [`math\linear\vec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L50029) — add two vectors and sub result to dest
- [`math\linear\vec3_angle`](../../docs/core_catalog/bindings/math.lm2#L50030) — angle between two vector
- [`math\linear\vec3_applesimd`](../../docs/core_catalog/bindings/math.lm2#L50031) — converts vec3 to Apple's simd type simd_float3
- [`math\linear\vec3_broadcast`](../../docs/core_catalog/bindings/math.lm2#L50032) — fill a vector with specified value
- [`math\linear\vec3_center`](../../docs/core_catalog/bindings/math.lm2#L50033) — find center point of two vector
- [`math\linear\vec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L50034) — clamp vector's individual members between min and max values
- [`math\linear\vec3_copy`](../../docs/core_catalog/bindings/math.lm2#L50035) — copy all members of [a] to [dest]
- [`math\linear\vec3_cross`](../../docs/core_catalog/bindings/math.lm2#L50036) — cross product of two vector (RH)
- [`math\linear\vec3_crossn`](../../docs/core_catalog/bindings/math.lm2#L50037) — cross product of two vector (RH) and normalize the result
- [`math\linear\vec3_distance`](../../docs/core_catalog/bindings/math.lm2#L50038) — distance between two vectors
- [`math\linear\vec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L50039) — squared distance between two vectors
- [`math\linear\vec3_div`](../../docs/core_catalog/bindings/math.lm2#L50040) — div vector with another component-wise division: d = a / b
- [`math\linear\vec3_divs`](../../docs/core_catalog/bindings/math.lm2#L50041) — div vector with scalar: d = v / s
- [`math\linear\vec3_dot`](../../docs/core_catalog/bindings/math.lm2#L50042)
- [`math\linear\vec3_eq`](../../docs/core_catalog/bindings/math.lm2#L50044) — check if vector is equal to value (without epsilon)
- [`math\linear\vec3_eq_all`](../../docs/core_catalog/bindings/math.lm2#L50045) — check if vector members are equal (without epsilon)
- [`math\linear\vec3_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L50046) — check if vector is equal to value (with epsilon)
- [`math\linear\vec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L50047) — check if vector is equal to another (without epsilon)
- [`math\linear\vec3_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L50048) — check if vector is equal to another (with epsilon)
- [`math\linear\vec3_faceforward`](../../docs/core_catalog/bindings/math.lm2#L50049) — a vector pointing in the same direction as another
- [`math\linear\vec3_fill`](../../docs/core_catalog/bindings/math.lm2#L50050) — fill a vector with specified value
- [`math\linear\vec3_floor`](../../docs/core_catalog/bindings/math.lm2#L50051) — floor of each vector item
- [`math\linear\vec3_fract`](../../docs/core_catalog/bindings/math.lm2#L50052) — fractional part of each vector item
- [`math\linear\vec3_hadd`](../../docs/core_catalog/bindings/math.lm2#L50053) — vector reduction by summation
- [`math\linear\vec3_isinf`](../../docs/core_catalog/bindings/math.lm2#L50054) — check if one of items is INFINITY you should only use this in DEBUG mode or very critical asserts
- [`math\linear\vec3_isnan`](../../docs/core_catalog/bindings/math.lm2#L50055) — check if one of items is NaN (not a number) you should only use this in DEBUG mode or very critical asserts
- [`math\linear\vec3_isvalid`](../../docs/core_catalog/bindings/math.lm2#L50056) — check if all items are valid number you should only use this in DEBUG mode or very critical asserts
- [`math\linear\vec3_lerp`](../../docs/core_catalog/bindings/math.lm2#L50058) — linear interpolation between two vectors
- [`math\linear\vec3_lerpc`](../../docs/core_catalog/bindings/math.lm2#L50059) — linear interpolation between two vectors (clamped)
- [`math\linear\vec3_make`](../../docs/core_catalog/bindings/math.lm2#L50060) — Create three dimensional vector from pointer
- [`math\linear\vec3_max`](../../docs/core_catalog/bindings/math.lm2#L50061) — max value of vector
- [`math\linear\vec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L50062) — add max of two vectors to result/dest
- [`math\linear\vec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L50063) — sub max of two vectors to result/dest
- [`math\linear\vec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L50064) — max values of vectors
- [`math\linear\vec3_min`](../../docs/core_catalog/bindings/math.lm2#L50065) — min value of vector
- [`math\linear\vec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L50066) — add min of two vectors to result/dest
- [`math\linear\vec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L50067) — sub min of two vectors to result/dest
- [`math\linear\vec3_minv`](../../docs/core_catalog/bindings/math.lm2#L50068) — min values of vectors
- [`math\linear\vec3_mix`](../../docs/core_catalog/bindings/math.lm2#L50069) — linear interpolation between two vectors
- [`math\linear\vec3_mixc`](../../docs/core_catalog/bindings/math.lm2#L50070) — linear interpolation between two vectors (clamped)
- [`math\linear\vec3_mods`](../../docs/core_catalog/bindings/math.lm2#L50071) — mod of each vector item, result is written to dest (dest = v % s)
- [`math\linear\vec3_mul`](../../docs/core_catalog/bindings/math.lm2#L50072) — multiply two vectors (component-wise multiplication)
- [`math\linear\vec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L50075) — mul two vectors and add result to dest
- [`math\linear\vec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L50076) — mul vector with scalar and add result to sum
- [`math\linear\vec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L50077) — mul two vectors and sub result to dest
- [`math\linear\vec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L50078) — mul vector with scalar and sub result to dest
- [`math\linear\vec3_negate`](../../docs/core_catalog/bindings/math.lm2#L50079)
- [`math\linear\vec3_negate_to`](../../docs/core_catalog/bindings/math.lm2#L50080) — negate vector components and store result in dest
- [`math\linear\vec3_norm`](../../docs/core_catalog/bindings/math.lm2#L50081) — euclidean norm (magnitude), also called L2 norm this will give magnitude of vector in euclidean space
- [`math\linear\vec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L50082) — norm * norm (magnitude) of vec
- [`math\linear\vec3_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L50083) — infinity norm of vec3 Also known as Maximum norm.
- [`math\linear\vec3_norm_one`](../../docs/core_catalog/bindings/math.lm2#L50084) — L1 norm of vec3 Also known as Manhattan Distance or Taxicab norm.
- [`math\linear\vec3_normalize`](../../docs/core_catalog/bindings/math.lm2#L50085) — normalize vec3 and store result in same vec
- [`math\linear\vec3_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L50086) — normalize vec3 to dest
- [`math\linear\vec3_one`](../../docs/core_catalog/bindings/math.lm2#L50087)
- [`math\linear\vec3_ortho`](../../docs/core_catalog/bindings/math.lm2#L50088) — possible orthogonal/perpendicular vector
- [`math\linear\vec3_print`](../../docs/core_catalog/bindings/math.lm2#L50089)
- [`math\linear\vec3_proj`](../../docs/core_catalog/bindings/math.lm2#L50090) — project a vector onto b vector
- [`math\linear\vec3_reflect`](../../docs/core_catalog/bindings/math.lm2#L50091) — reflection vector using an incident ray and a surface normal
- [`math\linear\vec3_refract`](../../docs/core_catalog/bindings/math.lm2#L50092) — computes refraction vector for an incident vector and a surface normal.
- [`math\linear\vec3_rotate`](../../docs/core_catalog/bindings/math.lm2#L50093) — rotate vec3 around axis by angle using Rodrigues' rotation formula
- [`math\linear\vec3_rotate_m3`](../../docs/core_catalog/bindings/math.lm2#L50094) — apply rotation matrix to vector
- [`math\linear\vec3_rotate_m4`](../../docs/core_catalog/bindings/math.lm2#L50095) — apply rotation matrix to vector
- [`math\linear\vec3_scale`](../../docs/core_catalog/bindings/math.lm2#L50096) — multiply/scale vec3 vector with scalar: result = v * s
- [`math\linear\vec3_scale_as`](../../docs/core_catalog/bindings/math.lm2#L50097) — make vec3 vector scale as specified: result = unit(v) * s
- [`math\linear\vec3_sign`](../../docs/core_catalog/bindings/math.lm2#L50098) — get sign of 32 bit float as +1, -1, 0
- [`math\linear\vec3_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L50099) — smooth Hermite interpolation between two vectors
- [`math\linear\vec3_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L50100) — smooth Hermite interpolation between two vectors (clamped)
- [`math\linear\vec3_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L50101) — threshold function with a smooth transition
- [`math\linear\vec3_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L50102) — threshold function with a smooth transition (unidimensional)
- [`math\linear\vec3_sqrt`](../../docs/core_catalog/bindings/math.lm2#L50103) — square root of each vector item
- [`math\linear\vec3_step`](../../docs/core_catalog/bindings/math.lm2#L50104)
- [`math\linear\vec3_stepr`](../../docs/core_catalog/bindings/math.lm2#L50105) — threshold a value with *vector* as the threshold condition is: (x < edge[i]) ? 0.0 : 1.0
- [`math\linear\vec3_steps`](../../docs/core_catalog/bindings/math.lm2#L50106) — threshold each vector item with scalar condition is: (x[i] < edge) ? 0.0 : 1.0
- [`math\linear\vec3_sub`](../../docs/core_catalog/bindings/math.lm2#L50107) — subtract b vector from a vector store result in dest
- [`math\linear\vec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L50108) — sub two vectors and add result to dest
- [`math\linear\vec3_subs`](../../docs/core_catalog/bindings/math.lm2#L50109) — subtract scalar from v vector store result in dest (d = v - s)
- [`math\linear\vec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L50110) — sub two vectors and sub result to dest
- [`math\linear\vec3_swap`](../../docs/core_catalog/bindings/math.lm2#L50111)
- [`math\linear\vec3_swizzle`](../../docs/core_catalog/bindings/math.lm2#L50112)
- [`math\linear\vec3_zero`](../../docs/core_catalog/bindings/math.lm2#L50113)


<a id="family-iv2"></a>
### Two-component integer vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v` | Input vectors of 2 integer components (`ivec2`); array `clamp` modifies it in place, while `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |

- [`math\linear\ivec2`](../../docs/core_catalog/bindings/math.lm2#L49382) — init ivec2 using vec3 or vec4
- [`math\linear\ivec2_abs`](../../docs/core_catalog/bindings/math.lm2#L49383) — absolute value of v
- [`math\linear\ivec2_add`](../../docs/core_catalog/bindings/math.lm2#L49384) — add vector [a] to vector [b] and store result in [dest]
- [`math\linear\ivec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L49385) — add vector [a] with vector [b] and add result to vector [dest]
- [`math\linear\ivec2_addadds`](../../docs/core_catalog/bindings/math.lm2#L49386) — add scalar [s] onto vector [a] and add result to vector [dest]
- [`math\linear\ivec2_adds`](../../docs/core_catalog/bindings/math.lm2#L49387) — add scalar s to vector [v] and store result in [dest]
- [`math\linear\ivec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L49388) — add vector [a] to vector [b] and subtract the result from [dest]
- [`math\linear\ivec2_addsubs`](../../docs/core_catalog/bindings/math.lm2#L49389) — add scalar [s] to vector [a] and subtract the result from [dest]
- [`math\linear\ivec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L49390) — clamp each member of [v] between minVal and maxVal (inclusive)
- [`math\linear\ivec2_copy`](../../docs/core_catalog/bindings/math.lm2#L49391) — copy all members of [a] to [dest]
- [`math\linear\ivec2_cross`](../../docs/core_catalog/bindings/math.lm2#L49392)
- [`math\linear\ivec2_distance`](../../docs/core_catalog/bindings/math.lm2#L49393) — distance between two vectors
- [`math\linear\ivec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L49394) — squared distance between two vectors
- [`math\linear\ivec2_div`](../../docs/core_catalog/bindings/math.lm2#L49395) — div vector with another component-wise division: d = a / b
- [`math\linear\ivec2_divs`](../../docs/core_catalog/bindings/math.lm2#L49396) — div vector with scalar: d = v / s
- [`math\linear\ivec2_dot`](../../docs/core_catalog/bindings/math.lm2#L49397)
- [`math\linear\ivec2_eq`](../../docs/core_catalog/bindings/math.lm2#L49398) — check if vector is equal to value
- [`math\linear\ivec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L49399) — check if vector is equal to another
- [`math\linear\ivec2_fill`](../../docs/core_catalog/bindings/math.lm2#L49400) — fill a vector with specified value
- [`math\linear\ivec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L49401) — add maximum of vector [a] and vector [b] to vector [dest]
- [`math\linear\ivec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L49402) — subtract maximum of vector [a] and vector [b] from vector [dest]
- [`math\linear\ivec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L49403) — set each member of dest to greater of vector a and b
- [`math\linear\ivec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L49404) — add minimum of vector [a] and vector [b] to vector [dest]
- [`math\linear\ivec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L49405) — subtract minimum of vector [a] and vector [b] from vector [dest]
- [`math\linear\ivec2_minv`](../../docs/core_catalog/bindings/math.lm2#L49406) — set each member of dest to lesser of vector a and b
- [`math\linear\ivec2_mod`](../../docs/core_catalog/bindings/math.lm2#L49407) — mod vector with another component-wise modulo: d = a % b
- [`math\linear\ivec2_mul`](../../docs/core_catalog/bindings/math.lm2#L49408) — multiply vector [a] with vector [b] and store result in [dest]
- [`math\linear\ivec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L49409) — multiply vector [a] with vector [b] and add result to [dest]
- [`math\linear\ivec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L49410) — multiply vector [a] with scalar [s] and add result to [dest]
- [`math\linear\ivec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L49411) — multiply vector [a] and vector [b] and subtract the result from [dest]
- [`math\linear\ivec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L49412) — multiply vector [a] with scalar [s] and subtract the result from [dest]
- [`math\linear\ivec2_one`](../../docs/core_catalog/bindings/math.lm2#L49413) — set all members of [v] to one
- [`math\linear\ivec2_print`](../../docs/core_catalog/bindings/math.lm2#L49414)
- [`math\linear\ivec2_scale`](../../docs/core_catalog/bindings/math.lm2#L49415) — multiply vector [a] with scalar s and store result in [dest]
- [`math\linear\ivec2_sub`](../../docs/core_catalog/bindings/math.lm2#L49416) — subtract vector [b] from vector [a] and store result in [dest]
- [`math\linear\ivec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L49417) — subtract vector [a] from vector [b] and add result to [dest]
- [`math\linear\ivec2_subadds`](../../docs/core_catalog/bindings/math.lm2#L49418) — subtract scalar [s] from vector [a] and add result to [dest]
- [`math\linear\ivec2_subs`](../../docs/core_catalog/bindings/math.lm2#L49419) — subtract scalar s from vector [v] and store result in [dest]
- [`math\linear\ivec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L49420) — subtract vector [a] from vector [b] and subtract result from [dest]
- [`math\linear\ivec2_subsubs`](../../docs/core_catalog/bindings/math.lm2#L49421) — subtract scalar [s] from vector [a] and subtract result from [dest]
- [`math\linear\ivec2_zero`](../../docs/core_catalog/bindings/math.lm2#L49422) — set all members of [v] to zero


<a id="family-iv3"></a>
### Three-component integer vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v` | Input vectors of 3 integer components (`ivec3`); array `clamp` modifies it in place, while `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |

- [`math\linear\ivec3`](../../docs/core_catalog/bindings/math.lm2#L49423) — init ivec3 using ivec4
- [`math\linear\ivec3_abs`](../../docs/core_catalog/bindings/math.lm2#L49424) — absolute value of v
- [`math\linear\ivec3_add`](../../docs/core_catalog/bindings/math.lm2#L49425) — add vector [a] to vector [b] and store result in [dest]
- [`math\linear\ivec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L49426) — add vector [a] with vector [b] and add result to vector [dest]
- [`math\linear\ivec3_addadds`](../../docs/core_catalog/bindings/math.lm2#L49427) — add scalar [s] onto vector [a] and add result to vector [dest]
- [`math\linear\ivec3_adds`](../../docs/core_catalog/bindings/math.lm2#L49428) — add scalar s to vector [v] and store result in [dest]
- [`math\linear\ivec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L49429) — add vector [a] to vector [b] and subtract the result from [dest]
- [`math\linear\ivec3_addsubs`](../../docs/core_catalog/bindings/math.lm2#L49430) — add scalar [s] to vector [a] and subtract the result from [dest]
- [`math\linear\ivec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L49431) — clamp each member of [v] between minVal and maxVal (inclusive)
- [`math\linear\ivec3_copy`](../../docs/core_catalog/bindings/math.lm2#L49432) — copy all members of [a] to [dest]
- [`math\linear\ivec3_distance`](../../docs/core_catalog/bindings/math.lm2#L49433) — distance between two vectors
- [`math\linear\ivec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L49434) — squared distance between two vectors
- [`math\linear\ivec3_div`](../../docs/core_catalog/bindings/math.lm2#L49435) — div vector with another component-wise division: d = a / b
- [`math\linear\ivec3_divs`](../../docs/core_catalog/bindings/math.lm2#L49436) — div vector with scalar: d = v / s
- [`math\linear\ivec3_dot`](../../docs/core_catalog/bindings/math.lm2#L49437)
- [`math\linear\ivec3_eq`](../../docs/core_catalog/bindings/math.lm2#L49438) — check if vector is equal to value
- [`math\linear\ivec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L49439) — check if vector is equal to another
- [`math\linear\ivec3_fill`](../../docs/core_catalog/bindings/math.lm2#L49440) — fill a vector with specified value
- [`math\linear\ivec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L49441) — add maximum of vector [a] and vector [b] to vector [dest]
- [`math\linear\ivec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L49442) — subtract maximum of vector [a] and vector [b] from vector [dest]
- [`math\linear\ivec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L49443) — set each member of dest to greater of vector a and b
- [`math\linear\ivec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L49444) — add minimum of vector [a] and vector [b] to vector [dest]
- [`math\linear\ivec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L49445) — subtract minimum of vector [a] and vector [b] from vector [dest]
- [`math\linear\ivec3_minv`](../../docs/core_catalog/bindings/math.lm2#L49446) — set each member of dest to lesser of vector a and b
- [`math\linear\ivec3_mod`](../../docs/core_catalog/bindings/math.lm2#L49447) — Element-wise modulo operation on ivec3 vectors: dest = a % b
- [`math\linear\ivec3_mul`](../../docs/core_catalog/bindings/math.lm2#L49448) — multiply vector [a] with vector [b] and store result in [dest]
- [`math\linear\ivec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L49449) — multiply vector [a] with vector [b] and add result to [dest]
- [`math\linear\ivec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L49450) — multiply vector [a] with scalar [s] and add result to [dest]
- [`math\linear\ivec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L49451) — multiply vector [a] and vector [b] and subtract the result from [dest]
- [`math\linear\ivec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L49452) — multiply vector [a] with scalar [s] and subtract the result from [dest]
- [`math\linear\ivec3_norm`](../../docs/core_catalog/bindings/math.lm2#L49453) — euclidean norm (magnitude), also called L2 norm this will give magnitude of vector in euclidean space
- [`math\linear\ivec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L49454) — norm * norm (magnitude) of vec
- [`math\linear\ivec3_one`](../../docs/core_catalog/bindings/math.lm2#L49455) — set all members of [v] to one
- [`math\linear\ivec3_print`](../../docs/core_catalog/bindings/math.lm2#L49456)
- [`math\linear\ivec3_scale`](../../docs/core_catalog/bindings/math.lm2#L49457) — multiply vector [a] with scalar s and store result in [dest]
- [`math\linear\ivec3_sub`](../../docs/core_catalog/bindings/math.lm2#L49458) — subtract vector [b] from vector [a] and store result in [dest]
- [`math\linear\ivec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L49459) — subtract vector [a] from vector [b] and add result to [dest]
- [`math\linear\ivec3_subadds`](../../docs/core_catalog/bindings/math.lm2#L49460) — subtract scalar [s] from vector [a] and add result to [dest]
- [`math\linear\ivec3_subs`](../../docs/core_catalog/bindings/math.lm2#L49461) — subtract scalar s from vector [v] and store result in [dest]
- [`math\linear\ivec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L49462) — subtract vector [a] from vector [b] and subtract result from [dest]
- [`math\linear\ivec3_subsubs`](../../docs/core_catalog/bindings/math.lm2#L49463) — subtract scalar [s] from vector [a] and subtract result from [dest]
- [`math\linear\ivec3_zero`](../../docs/core_catalog/bindings/math.lm2#L49464) — set all members of [v] to zero


<a id="family-iv4"></a>
### Four-component integer vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v` | Input vectors of 4 integer components (`ivec4`); array `clamp` modifies it in place, while `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |

- [`math\linear\ivec4`](../../docs/core_catalog/bindings/math.lm2#L49465) — init ivec4 using ivec3
- [`math\linear\ivec4_abs`](../../docs/core_catalog/bindings/math.lm2#L49466) — absolute value of v
- [`math\linear\ivec4_add`](../../docs/core_catalog/bindings/math.lm2#L49467) — add vector [a] to vector [b] and store result in [dest]
- [`math\linear\ivec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L49468) — add vector [a] with vector [b] and add result to vector [dest]
- [`math\linear\ivec4_addadds`](../../docs/core_catalog/bindings/math.lm2#L49469) — add scalar [s] onto vector [a] and add result to vector [dest]
- [`math\linear\ivec4_adds`](../../docs/core_catalog/bindings/math.lm2#L49470) — add scalar s to vector [v] and store result in [dest]
- [`math\linear\ivec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L49471) — add vector [a] to vector [b] and subtract the result from [dest]
- [`math\linear\ivec4_addsubs`](../../docs/core_catalog/bindings/math.lm2#L49472) — add scalar [s] to vector [a] and subtract the result from [dest]
- [`math\linear\ivec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L49473) — clamp each member of [v] between minVal and maxVal (inclusive)
- [`math\linear\ivec4_copy`](../../docs/core_catalog/bindings/math.lm2#L49474) — copy all members of [a] to [dest]
- [`math\linear\ivec4_distance`](../../docs/core_catalog/bindings/math.lm2#L49475) — distance between two vectors
- [`math\linear\ivec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L49476) — squared distance between two vectors
- [`math\linear\ivec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L49477) — add maximum of vector [a] and vector [b] to vector [dest]
- [`math\linear\ivec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L49478) — subtract maximum of vector [a] and vector [b] from vector [dest]
- [`math\linear\ivec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L49479) — set each member of dest to greater of vector a and b
- [`math\linear\ivec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L49480) — add minimum of vector [a] and vector [b] to vector [dest]
- [`math\linear\ivec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L49481) — subtract minimum of vector [a] and vector [b] from vector [dest]
- [`math\linear\ivec4_minv`](../../docs/core_catalog/bindings/math.lm2#L49482) — set each member of dest to lesser of vector a and b
- [`math\linear\ivec4_mul`](../../docs/core_catalog/bindings/math.lm2#L49483) — multiply vector [a] with vector [b] and store result in [dest]
- [`math\linear\ivec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L49484) — multiply vector [a] with vector [b] and add result to [dest]
- [`math\linear\ivec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L49485) — multiply vector [a] with scalar [s] and add result to [dest]
- [`math\linear\ivec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L49486) — multiply vector [a] and vector [b] and subtract the result from [dest]
- [`math\linear\ivec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L49487) — multiply vector [a] with scalar [s] and subtract the result from [dest]
- [`math\linear\ivec4_one`](../../docs/core_catalog/bindings/math.lm2#L49488) — set all members of [v] to one
- [`math\linear\ivec4_print`](../../docs/core_catalog/bindings/math.lm2#L49489)
- [`math\linear\ivec4_scale`](../../docs/core_catalog/bindings/math.lm2#L49490) — multiply vector [a] with scalar s and store result in [dest]
- [`math\linear\ivec4_sub`](../../docs/core_catalog/bindings/math.lm2#L49491) — subtract vector [b] from vector [a] and store result in [dest]
- [`math\linear\ivec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L49492) — subtract vector [a] from vector [b] and add result to [dest]
- [`math\linear\ivec4_subadds`](../../docs/core_catalog/bindings/math.lm2#L49493) — subtract scalar [s] from vector [a] and add result to [dest]
- [`math\linear\ivec4_subs`](../../docs/core_catalog/bindings/math.lm2#L49494) — subtract scalar s from vector [v] and store result in [dest]
- [`math\linear\ivec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L49495) — subtract vector [a] from vector [b] and subtract result from [dest]
- [`math\linear\ivec4_subsubs`](../../docs/core_catalog/bindings/math.lm2#L49496) — subtract scalar [s] from vector [a] and subtract result from [dest]
- [`math\linear\ivec4_zero`](../../docs/core_catalog/bindings/math.lm2#L49497) — set all members of [v] to zero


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

- [`math\linear\perlin_vec2`](../../docs/core_catalog/bindings/math.lm2#L49711)
- [`math\linear\vec2`](../../docs/core_catalog/bindings/math.lm2#L49951) — init vec2 using another vector
- [`math\linear\vec2_abs`](../../docs/core_catalog/bindings/math.lm2#L49952) — absolute value of v
- [`math\linear\vec2_add`](../../docs/core_catalog/bindings/math.lm2#L49953) — add a vector to b vector store result in dest
- [`math\linear\vec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L49954) — add two vectors and add result to sum
- [`math\linear\vec2_adds`](../../docs/core_catalog/bindings/math.lm2#L49955) — add scalar to v vector store result in dest (d = v + s)
- [`math\linear\vec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L49956) — add two vectors and sub result to dest
- [`math\linear\vec2_center`](../../docs/core_catalog/bindings/math.lm2#L49957) — find center point of two vector
- [`math\linear\vec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L49958) — clamp vector's individual members between min and max values
- [`math\linear\vec2_complex_conjugate`](../../docs/core_catalog/bindings/math.lm2#L49959) — treat the vector as a complex number and conjugate it as such.
- [`math\linear\vec2_complex_div`](../../docs/core_catalog/bindings/math.lm2#L49960) — treat vectors as complex numbers and divide them as such.
- [`math\linear\vec2_complex_mul`](../../docs/core_catalog/bindings/math.lm2#L49961) — treat vectors as complex numbers and multiply them as such.
- [`math\linear\vec2_copy`](../../docs/core_catalog/bindings/math.lm2#L49962) — copy all members of [a] to [dest]
- [`math\linear\vec2_cross`](../../docs/core_catalog/bindings/math.lm2#L49963)
- [`math\linear\vec2_distance`](../../docs/core_catalog/bindings/math.lm2#L49964) — distance between two vectors
- [`math\linear\vec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L49965) — squared distance between two vectors
- [`math\linear\vec2_div`](../../docs/core_catalog/bindings/math.lm2#L49966) — div vector with another component-wise division: d = a / b
- [`math\linear\vec2_divs`](../../docs/core_catalog/bindings/math.lm2#L49967) — div vector with scalar: d = v / s
- [`math\linear\vec2_dot`](../../docs/core_catalog/bindings/math.lm2#L49968)
- [`math\linear\vec2_eq`](../../docs/core_catalog/bindings/math.lm2#L49970) — check if vector is equal to value (without epsilon)
- [`math\linear\vec2_eq_all`](../../docs/core_catalog/bindings/math.lm2#L49971) — check if vector members are equal (without epsilon)
- [`math\linear\vec2_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L49972) — check if vector is equal to value (with epsilon)
- [`math\linear\vec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L49973) — check if vector is equal to another (without epsilon)
- [`math\linear\vec2_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L49974) — check if vector is equal to another (with epsilon)
- [`math\linear\vec2_fill`](../../docs/core_catalog/bindings/math.lm2#L49975) — fill a vector with specified value
- [`math\linear\vec2_floor`](../../docs/core_catalog/bindings/math.lm2#L49976) — floor of each vector item
- [`math\linear\vec2_fract`](../../docs/core_catalog/bindings/math.lm2#L49977) — fractional part of each vector item
- [`math\linear\vec2_isinf`](../../docs/core_catalog/bindings/math.lm2#L49978) — check if one of items is INFINITY you should only use this in DEBUG mode or very critical asserts
- [`math\linear\vec2_isnan`](../../docs/core_catalog/bindings/math.lm2#L49979) — check if one of items is NaN (not a number) you should only use this in DEBUG mode or very critical asserts
- [`math\linear\vec2_isvalid`](../../docs/core_catalog/bindings/math.lm2#L49980) — check if all items are valid number you should only use this in DEBUG mode or very critical asserts
- [`math\linear\vec2_lerp`](../../docs/core_catalog/bindings/math.lm2#L49982) — linear interpolation between two vector
- [`math\linear\vec2_make`](../../docs/core_catalog/bindings/math.lm2#L49983) — Create two dimensional vector from pointer
- [`math\linear\vec2_max`](../../docs/core_catalog/bindings/math.lm2#L49984) — max value of vector
- [`math\linear\vec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L49985) — add max of two vectors to result/dest
- [`math\linear\vec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L49986) — sub max of two vectors to result/dest
- [`math\linear\vec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L49987) — max values of vectors
- [`math\linear\vec2_min`](../../docs/core_catalog/bindings/math.lm2#L49988) — min value of vector
- [`math\linear\vec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L49989) — add min of two vectors to result/dest
- [`math\linear\vec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L49990) — sub min of two vectors to result/dest
- [`math\linear\vec2_minv`](../../docs/core_catalog/bindings/math.lm2#L49991) — min values of vectors
- [`math\linear\vec2_mods`](../../docs/core_catalog/bindings/math.lm2#L49992) — mod of each vector item, result is written to dest (dest = v % s)
- [`math\linear\vec2_mul`](../../docs/core_catalog/bindings/math.lm2#L49993) — multiply two vectors (component-wise multiplication)
- [`math\linear\vec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L49995) — mul two vectors and add result to dest
- [`math\linear\vec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L49996) — mul vector with scalar and add result to sum
- [`math\linear\vec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L49997) — mul two vectors and sub result to dest
- [`math\linear\vec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L49998) — mul vector with scalar and sub result to sum
- [`math\linear\vec2_negate`](../../docs/core_catalog/bindings/math.lm2#L49999)
- [`math\linear\vec2_negate_to`](../../docs/core_catalog/bindings/math.lm2#L50000) — negate vector components and store result in dest
- [`math\linear\vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L50001) — norm (magnitude) of vec2
- [`math\linear\vec2_norm2`](../../docs/core_catalog/bindings/math.lm2#L50002) — norm * norm (magnitude) of vec
- [`math\linear\vec2_normalize`](../../docs/core_catalog/bindings/math.lm2#L50003) — normalize vector and store result in same vec
- [`math\linear\vec2_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L50004) — normalize vector to dest
- [`math\linear\vec2_one`](../../docs/core_catalog/bindings/math.lm2#L50005)
- [`math\linear\vec2_print`](../../docs/core_catalog/bindings/math.lm2#L50006)
- [`math\linear\vec2_reflect`](../../docs/core_catalog/bindings/math.lm2#L50007) — reflection vector using an incident ray and a surface normal
- [`math\linear\vec2_refract`](../../docs/core_catalog/bindings/math.lm2#L50008) — computes refraction vector for an incident vector and a surface normal.
- [`math\linear\vec2_rotate`](../../docs/core_catalog/bindings/math.lm2#L50009) — rotate vec2 around origin by angle (CCW: counterclockwise)
- [`math\linear\vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L50010) — multiply/scale vector with scalar: result = v * s
- [`math\linear\vec2_scale_as`](../../docs/core_catalog/bindings/math.lm2#L50011) — scale as vector specified: result = unit(v) * s
- [`math\linear\vec2_sign`](../../docs/core_catalog/bindings/math.lm2#L50012) — get sign of 32 bit float as +1, -1, 0
- [`math\linear\vec2_sqrt`](../../docs/core_catalog/bindings/math.lm2#L50013) — square root of each vector item
- [`math\linear\vec2_step`](../../docs/core_catalog/bindings/math.lm2#L50014)
- [`math\linear\vec2_stepr`](../../docs/core_catalog/bindings/math.lm2#L50015) — threshold a value with *vector* as the threshold condition is: (x < edge[i]) ? 0.0 : 1.0
- [`math\linear\vec2_steps`](../../docs/core_catalog/bindings/math.lm2#L50016) — threshold each vector item with scalar condition is: (x[i] < edge) ? 0.0 : 1.0
- [`math\linear\vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L50017) — subtract b vector from a vector store result in dest
- [`math\linear\vec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L50018) — sub two vectors and add result to dest
- [`math\linear\vec2_subs`](../../docs/core_catalog/bindings/math.lm2#L50019) — subtract scalar from v vector store result in dest (d = v - s)
- [`math\linear\vec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L50020) — sub two vectors and sub result to dest
- [`math\linear\vec2_swap`](../../docs/core_catalog/bindings/math.lm2#L50021)
- [`math\linear\vec2_swizzle`](../../docs/core_catalog/bindings/math.lm2#L50022)
- [`math\linear\vec2_zero`](../../docs/core_catalog/bindings/math.lm2#L50023)


<a id="family-v4"></a>
### Four-component vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v` | Input 4-component vectors (`vec4`). Array forms of `normalize` and `clamp` modify the vector in place; `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |

- [`math\linear\perlin_vec4`](../../docs/core_catalog/bindings/math.lm2#L49713)
- [`math\linear\plane_normalize`](../../docs/core_catalog/bindings/math.lm2#L49795)
- [`math\linear\vec4`](../../docs/core_catalog/bindings/math.lm2#L50114) — init vec4 using vec3
- [`math\linear\vec4_abs`](../../docs/core_catalog/bindings/math.lm2#L50115) — absolute value of each vector item
- [`math\linear\vec4_add`](../../docs/core_catalog/bindings/math.lm2#L50116) — add b vector to a vector store result in dest
- [`math\linear\vec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L50117) — add two vectors and add result to sum
- [`math\linear\vec4_adds`](../../docs/core_catalog/bindings/math.lm2#L50118) — add scalar to v vector store result in dest (d = v + vec(s))
- [`math\linear\vec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L50119) — add two vectors and sub result to dest
- [`math\linear\vec4_applesimd`](../../docs/core_catalog/bindings/math.lm2#L50120) — converts vec4 to Apple's simd type simd_float4
- [`math\linear\vec4_broadcast`](../../docs/core_catalog/bindings/math.lm2#L50121) — fill a vector with specified value
- [`math\linear\vec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L50122) — clamp vector's individual members between min and max values
- [`math\linear\vec4_copy`](../../docs/core_catalog/bindings/math.lm2#L50123) — copy all members of [a] to [dest]
- [`math\linear\vec4_copy3`](../../docs/core_catalog/bindings/math.lm2#L50124) — copy first 3 members of [a] to [dest]
- [`math\linear\vec4_cubic`](../../docs/core_catalog/bindings/math.lm2#L50125) — helper to fill vec4 as [S^3, S^2, S, 1]
- [`math\linear\vec4_distance`](../../docs/core_catalog/bindings/math.lm2#L50126) — distance between two vectors
- [`math\linear\vec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L50127) — squared distance between two vectors
- [`math\linear\vec4_div`](../../docs/core_catalog/bindings/math.lm2#L50128) — div vector with another component-wise division: d = a / b
- [`math\linear\vec4_divs`](../../docs/core_catalog/bindings/math.lm2#L50129) — div vec4 vector with scalar: d = v / s
- [`math\linear\vec4_dot`](../../docs/core_catalog/bindings/math.lm2#L50130)
- [`math\linear\vec4_eq`](../../docs/core_catalog/bindings/math.lm2#L50132) — check if vector is equal to value (without epsilon)
- [`math\linear\vec4_eq_all`](../../docs/core_catalog/bindings/math.lm2#L50133) — check if vector members are equal (without epsilon)
- [`math\linear\vec4_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L50134) — check if vector is equal to value (with epsilon)


[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
