# Vectors — 1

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

- [`math\linear\glm_cross`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21459)
- [`math\linear\glm_dot`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21543)
- [`math\linear\glm_normalize`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25943) — normalize vec3 and store result in same vec
- [`math\linear\glm_normalize_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25955) — normalize vec3 to dest
- [`math\linear\glm_perlin_vec3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26438)
- [`math\linear\glm_vec3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30101) — init vec3 using vec4
- [`math\linear\glm_vec3_abs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30114) — absolute value of each vector item
- [`math\linear\glm_vec3_add`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30127) — add a vector to b vector store result in dest
- [`math\linear\glm_vec3_addadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30141) — add two vectors and add result to sum
- [`math\linear\glm_vec3_adds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30155) — add scalar to v vector store result in dest (d = v + s)
- [`math\linear\glm_vec3_addsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30169) — add two vectors and sub result to dest
- [`math\linear\glm_vec3_angle`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30183) — angle between two vector
- [`math\linear\glm_vec3_applesimd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30196) — converts vec3 to Apple's simd type simd_float3
- [`math\linear\glm_vec3_broadcast`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30208) — fill a vector with specified value
- [`math\linear\glm_vec3_center`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30221) — find center point of two vector
- [`math\linear\glm_vec3_clamp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30235) — clamp vector's individual members between min and max values
- [`math\linear\glm_vec3_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30249) — copy all members of [a] to [dest]
- [`math\linear\glm_vec3_cross`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30262) — cross product of two vector (RH)
- [`math\linear\glm_vec3_crossn`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30276) — cross product of two vector (RH) and normalize the result
- [`math\linear\glm_vec3_distance`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30290) — distance between two vectors
- [`math\linear\glm_vec3_distance2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30303) — squared distance between two vectors
- [`math\linear\glm_vec3_div`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30316) — div vector with another component-wise division: d = a / b
- [`math\linear\glm_vec3_divs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30330) — div vector with scalar: d = v / s
- [`math\linear\glm_vec3_dot`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30344)
- [`math\linear\glm_vec3_eq`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30357) — check if vector is equal to value (without epsilon)
- [`math\linear\glm_vec3_eq_all`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30370) — check if vector members are equal (without epsilon)
- [`math\linear\glm_vec3_eq_eps`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30382) — check if vector is equal to value (with epsilon)
- [`math\linear\glm_vec3_eqv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30395) — check if vector is equal to another (without epsilon)
- [`math\linear\glm_vec3_eqv_eps`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30408) — check if vector is equal to another (with epsilon)
- [`math\linear\glm_vec3_faceforward`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30421) — a vector pointing in the same direction as another
- [`math\linear\glm_vec3_fill`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30436) — fill a vector with specified value
- [`math\linear\glm_vec3_floor`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30449) — floor of each vector item
- [`math\linear\glm_vec3_fract`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30462) — fractional part of each vector item
- [`math\linear\glm_vec3_hadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30475) — vector reduction by summation
- [`math\linear\glm_vec3_isinf`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30487) — check if one of items is INFINITY you should only use this in DEBUG mode or very critical asserts
- [`math\linear\glm_vec3_isnan`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30499) — check if one of items is NaN (not a number) you should only use this in DEBUG mode or very critical asserts
- [`math\linear\glm_vec3_isvalid`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30511) — check if all items are valid number you should only use this in DEBUG mode or very critical asserts
- [`math\linear\glm_vec3_lerp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30523) — linear interpolation between two vectors
- [`math\linear\glm_vec3_lerpc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30538) — linear interpolation between two vectors (clamped)
- [`math\linear\glm_vec3_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30553) — Create three dimensional vector from pointer
- [`math\linear\glm_vec3_max`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30566) — max value of vector
- [`math\linear\glm_vec3_maxadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30578) — add max of two vectors to result/dest
- [`math\linear\glm_vec3_maxsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30592) — sub max of two vectors to result/dest
- [`math\linear\glm_vec3_maxv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30606) — max values of vectors
- [`math\linear\glm_vec3_min`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30620) — min value of vector
- [`math\linear\glm_vec3_minadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30632) — add min of two vectors to result/dest
- [`math\linear\glm_vec3_minsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30646) — sub min of two vectors to result/dest
- [`math\linear\glm_vec3_minv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30660) — min values of vectors
- [`math\linear\glm_vec3_mix`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30674) — linear interpolation between two vectors
- [`math\linear\glm_vec3_mixc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30689) — linear interpolation between two vectors (clamped)
- [`math\linear\glm_vec3_mods`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30704) — mod of each vector item, result is written to dest (dest = v % s)
- [`math\linear\glm_vec3_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30718) — multiply two vectors (component-wise multiplication)
- [`math\linear\glm_vec3_muladd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30732) — mul two vectors and add result to dest
- [`math\linear\glm_vec3_muladds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30746) — mul vector with scalar and add result to sum
- [`math\linear\glm_vec3_mulsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30760) — mul two vectors and sub result to dest
- [`math\linear\glm_vec3_mulsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30774) — mul vector with scalar and sub result to dest
- [`math\linear\glm_vec3_negate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30788)
- [`math\linear\glm_vec3_negate_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30800) — negate vector components and store result in dest
- [`math\linear\glm_vec3_norm`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30813) — euclidean norm (magnitude), also called L2 norm this will give magnitude of vector in euclidean space
- [`math\linear\glm_vec3_norm2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30825) — norm * norm (magnitude) of vec
- [`math\linear\glm_vec3_norm_inf`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30837) — infinity norm of vec3 Also known as Maximum norm.
- [`math\linear\glm_vec3_norm_one`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30849) — L1 norm of vec3 Also known as Manhattan Distance or Taxicab norm.
- [`math\linear\glm_vec3_normalize`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30861) — normalize vec3 and store result in same vec
- [`math\linear\glm_vec3_normalize_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30873) — normalize vec3 to dest
- [`math\linear\glm_vec3_one`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30886)
- [`math\linear\glm_vec3_ortho`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30898) — possible orthogonal/perpendicular vector
- [`math\linear\glm_vec3_print`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30911)
- [`math\linear\glm_vec3_proj`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30924) — project a vector onto b vector
- [`math\linear\glm_vec3_reflect`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30938) — reflection vector using an incident ray and a surface normal
- [`math\linear\glm_vec3_refract`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30952) — computes refraction vector for an incident vector and a surface normal.
- [`math\linear\glm_vec3_rotate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30967) — rotate vec3 around axis by angle using Rodrigues' rotation formula
- [`math\linear\glm_vec3_rotate_m3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30981) — apply rotation matrix to vector
- [`math\linear\glm_vec3_rotate_m4`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30995) — apply rotation matrix to vector
- [`math\linear\glm_vec3_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31009) — multiply/scale vec3 vector with scalar: result = v * s
- [`math\linear\glm_vec3_scale_as`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31023) — make vec3 vector scale as specified: result = unit(v) * s
- [`math\linear\glm_vec3_sign`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31037) — get sign of 32 bit float as +1, -1, 0
- [`math\linear\glm_vec3_smoothinterp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31050) — smooth Hermite interpolation between two vectors
- [`math\linear\glm_vec3_smoothinterpc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31065) — smooth Hermite interpolation between two vectors (clamped)
- [`math\linear\glm_vec3_smoothstep`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31080) — threshold function with a smooth transition
- [`math\linear\glm_vec3_smoothstep_uni`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31095) — threshold function with a smooth transition (unidimensional)
- [`math\linear\glm_vec3_sqrt`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31110) — square root of each vector item
- [`math\linear\glm_vec3_step`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31123)
- [`math\linear\glm_vec3_stepr`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31137) — threshold a value with *vector* as the threshold condition is: (x < edge[i]) ? 0.0 : 1.0
- [`math\linear\glm_vec3_steps`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31151) — threshold each vector item with scalar condition is: (x[i] < edge) ? 0.0 : 1.0
- [`math\linear\glm_vec3_sub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31165) — subtract b vector from a vector store result in dest
- [`math\linear\glm_vec3_subadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31179) — sub two vectors and add result to dest
- [`math\linear\glm_vec3_subs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31193) — subtract scalar from v vector store result in dest (d = v - s)
- [`math\linear\glm_vec3_subsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31207) — sub two vectors and sub result to dest
- [`math\linear\glm_vec3_swap`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31221)
- [`math\linear\glm_vec3_swizzle`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31234)
- [`math\linear\glm_vec3_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31248)


<a id="family-iv2"></a>
### Two-component integer vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v` | Input vectors of 2 integer components (`ivec2`); array `clamp` modifies it in place, while `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |

- [`math\linear\glm_ivec2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22517) — init ivec2 using vec3 or vec4
- [`math\linear\glm_ivec2_abs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22530) — absolute value of v
- [`math\linear\glm_ivec2_add`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22543) — add vector [a] to vector [b] and store result in [dest]
- [`math\linear\glm_ivec2_addadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22557) — add vector [a] with vector [b] and add result to vector [dest]
- [`math\linear\glm_ivec2_addadds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22571) — add scalar [s] onto vector [a] and add result to vector [dest]
- [`math\linear\glm_ivec2_adds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22585) — add scalar s to vector [v] and store result in [dest]
- [`math\linear\glm_ivec2_addsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22599) — add vector [a] to vector [b] and subtract the result from [dest]
- [`math\linear\glm_ivec2_addsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22613) — add scalar [s] to vector [a] and subtract the result from [dest]
- [`math\linear\glm_ivec2_clamp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22627) — clamp each member of [v] between minVal and maxVal (inclusive)
- [`math\linear\glm_ivec2_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22641) — copy all members of [a] to [dest]
- [`math\linear\glm_ivec2_cross`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22654)
- [`math\linear\glm_ivec2_distance`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22667) — distance between two vectors
- [`math\linear\glm_ivec2_distance2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22680) — squared distance between two vectors
- [`math\linear\glm_ivec2_div`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22693) — div vector with another component-wise division: d = a / b
- [`math\linear\glm_ivec2_divs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22707) — div vector with scalar: d = v / s
- [`math\linear\glm_ivec2_dot`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22721)
- [`math\linear\glm_ivec2_eq`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22734) — check if vector is equal to value
- [`math\linear\glm_ivec2_eqv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22747) — check if vector is equal to another
- [`math\linear\glm_ivec2_fill`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22760) — fill a vector with specified value
- [`math\linear\glm_ivec2_maxadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22773) — add maximum of vector [a] and vector [b] to vector [dest]
- [`math\linear\glm_ivec2_maxsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22787) — subtract maximum of vector [a] and vector [b] from vector [dest]
- [`math\linear\glm_ivec2_maxv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22801) — set each member of dest to greater of vector a and b
- [`math\linear\glm_ivec2_minadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22815) — add minimum of vector [a] and vector [b] to vector [dest]
- [`math\linear\glm_ivec2_minsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22829) — subtract minimum of vector [a] and vector [b] from vector [dest]
- [`math\linear\glm_ivec2_minv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22843) — set each member of dest to lesser of vector a and b
- [`math\linear\glm_ivec2_mod`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22857) — mod vector with another component-wise modulo: d = a % b
- [`math\linear\glm_ivec2_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22871) — multiply vector [a] with vector [b] and store result in [dest]
- [`math\linear\glm_ivec2_muladd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22885) — multiply vector [a] with vector [b] and add result to [dest]
- [`math\linear\glm_ivec2_muladds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22899) — multiply vector [a] with scalar [s] and add result to [dest]
- [`math\linear\glm_ivec2_mulsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22913) — multiply vector [a] and vector [b] and subtract the result from [dest]
- [`math\linear\glm_ivec2_mulsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22927) — multiply vector [a] with scalar [s] and subtract the result from [dest]
- [`math\linear\glm_ivec2_one`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22941) — set all members of [v] to one
- [`math\linear\glm_ivec2_print`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22953)
- [`math\linear\glm_ivec2_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22966) — multiply vector [a] with scalar s and store result in [dest]
- [`math\linear\glm_ivec2_sub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22980) — subtract vector [b] from vector [a] and store result in [dest]
- [`math\linear\glm_ivec2_subadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22994) — subtract vector [a] from vector [b] and add result to [dest]
- [`math\linear\glm_ivec2_subadds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23008) — subtract scalar [s] from vector [a] and add result to [dest]
- [`math\linear\glm_ivec2_subs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23022) — subtract scalar s from vector [v] and store result in [dest]
- [`math\linear\glm_ivec2_subsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23036) — subtract vector [a] from vector [b] and subtract result from [dest]
- [`math\linear\glm_ivec2_subsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23050) — subtract scalar [s] from vector [a] and subtract result from [dest]
- [`math\linear\glm_ivec2_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23064) — set all members of [v] to zero


<a id="family-iv3"></a>
### Three-component integer vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v` | Input vectors of 3 integer components (`ivec3`); array `clamp` modifies it in place, while `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |

- [`math\linear\glm_ivec3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23076) — init ivec3 using ivec4
- [`math\linear\glm_ivec3_abs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23089) — absolute value of v
- [`math\linear\glm_ivec3_add`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23102) — add vector [a] to vector [b] and store result in [dest]
- [`math\linear\glm_ivec3_addadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23116) — add vector [a] with vector [b] and add result to vector [dest]
- [`math\linear\glm_ivec3_addadds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23130) — add scalar [s] onto vector [a] and add result to vector [dest]
- [`math\linear\glm_ivec3_adds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23144) — add scalar s to vector [v] and store result in [dest]
- [`math\linear\glm_ivec3_addsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23158) — add vector [a] to vector [b] and subtract the result from [dest]
- [`math\linear\glm_ivec3_addsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23172) — add scalar [s] to vector [a] and subtract the result from [dest]
- [`math\linear\glm_ivec3_clamp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23186) — clamp each member of [v] between minVal and maxVal (inclusive)
- [`math\linear\glm_ivec3_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23200) — copy all members of [a] to [dest]
- [`math\linear\glm_ivec3_distance`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23213) — distance between two vectors
- [`math\linear\glm_ivec3_distance2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23226) — squared distance between two vectors
- [`math\linear\glm_ivec3_div`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23239) — div vector with another component-wise division: d = a / b
- [`math\linear\glm_ivec3_divs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23253) — div vector with scalar: d = v / s
- [`math\linear\glm_ivec3_dot`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23267)
- [`math\linear\glm_ivec3_eq`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23280) — check if vector is equal to value
- [`math\linear\glm_ivec3_eqv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23293) — check if vector is equal to another
- [`math\linear\glm_ivec3_fill`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23306) — fill a vector with specified value
- [`math\linear\glm_ivec3_maxadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23319) — add maximum of vector [a] and vector [b] to vector [dest]
- [`math\linear\glm_ivec3_maxsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23333) — subtract maximum of vector [a] and vector [b] from vector [dest]
- [`math\linear\glm_ivec3_maxv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23347) — set each member of dest to greater of vector a and b
- [`math\linear\glm_ivec3_minadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23361) — add minimum of vector [a] and vector [b] to vector [dest]
- [`math\linear\glm_ivec3_minsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23375) — subtract minimum of vector [a] and vector [b] from vector [dest]
- [`math\linear\glm_ivec3_minv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23389) — set each member of dest to lesser of vector a and b
- [`math\linear\glm_ivec3_mod`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23403) — Element-wise modulo operation on ivec3 vectors: dest = a % b
- [`math\linear\glm_ivec3_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23417) — multiply vector [a] with vector [b] and store result in [dest]
- [`math\linear\glm_ivec3_muladd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23431) — multiply vector [a] with vector [b] and add result to [dest]
- [`math\linear\glm_ivec3_muladds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23445) — multiply vector [a] with scalar [s] and add result to [dest]
- [`math\linear\glm_ivec3_mulsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23459) — multiply vector [a] and vector [b] and subtract the result from [dest]
- [`math\linear\glm_ivec3_mulsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23473) — multiply vector [a] with scalar [s] and subtract the result from [dest]
- [`math\linear\glm_ivec3_norm`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23487) — euclidean norm (magnitude), also called L2 norm this will give magnitude of vector in euclidean space
- [`math\linear\glm_ivec3_norm2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23499) — norm * norm (magnitude) of vec
- [`math\linear\glm_ivec3_one`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23511) — set all members of [v] to one
- [`math\linear\glm_ivec3_print`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23523)
- [`math\linear\glm_ivec3_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23536) — multiply vector [a] with scalar s and store result in [dest]
- [`math\linear\glm_ivec3_sub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23550) — subtract vector [b] from vector [a] and store result in [dest]
- [`math\linear\glm_ivec3_subadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23564) — subtract vector [a] from vector [b] and add result to [dest]
- [`math\linear\glm_ivec3_subadds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23578) — subtract scalar [s] from vector [a] and add result to [dest]
- [`math\linear\glm_ivec3_subs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23592) — subtract scalar s from vector [v] and store result in [dest]
- [`math\linear\glm_ivec3_subsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23606) — subtract vector [a] from vector [b] and subtract result from [dest]
- [`math\linear\glm_ivec3_subsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23620) — subtract scalar [s] from vector [a] and subtract result from [dest]
- [`math\linear\glm_ivec3_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23634) — set all members of [v] to zero


<a id="family-iv4"></a>
### Four-component integer vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v` | Input vectors of 4 integer components (`ivec4`); array `clamp` modifies it in place, while `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |

- [`math\linear\glm_ivec4`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23646) — init ivec4 using ivec3
- [`math\linear\glm_ivec4_abs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23660) — absolute value of v
- [`math\linear\glm_ivec4_add`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23673) — add vector [a] to vector [b] and store result in [dest]
- [`math\linear\glm_ivec4_addadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23687) — add vector [a] with vector [b] and add result to vector [dest]
- [`math\linear\glm_ivec4_addadds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23701) — add scalar [s] onto vector [a] and add result to vector [dest]
- [`math\linear\glm_ivec4_adds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23715) — add scalar s to vector [v] and store result in [dest]
- [`math\linear\glm_ivec4_addsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23729) — add vector [a] to vector [b] and subtract the result from [dest]
- [`math\linear\glm_ivec4_addsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23743) — add scalar [s] to vector [a] and subtract the result from [dest]
- [`math\linear\glm_ivec4_clamp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23757) — clamp each member of [v] between minVal and maxVal (inclusive)
- [`math\linear\glm_ivec4_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23771) — copy all members of [a] to [dest]
- [`math\linear\glm_ivec4_distance`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23784) — distance between two vectors
- [`math\linear\glm_ivec4_distance2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23797) — squared distance between two vectors
- [`math\linear\glm_ivec4_maxadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23810) — add maximum of vector [a] and vector [b] to vector [dest]
- [`math\linear\glm_ivec4_maxsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23824) — subtract maximum of vector [a] and vector [b] from vector [dest]
- [`math\linear\glm_ivec4_maxv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23838) — set each member of dest to greater of vector a and b
- [`math\linear\glm_ivec4_minadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23852) — add minimum of vector [a] and vector [b] to vector [dest]
- [`math\linear\glm_ivec4_minsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23866) — subtract minimum of vector [a] and vector [b] from vector [dest]
- [`math\linear\glm_ivec4_minv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23880) — set each member of dest to lesser of vector a and b
- [`math\linear\glm_ivec4_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23894) — multiply vector [a] with vector [b] and store result in [dest]
- [`math\linear\glm_ivec4_muladd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23908) — multiply vector [a] with vector [b] and add result to [dest]
- [`math\linear\glm_ivec4_muladds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23922) — multiply vector [a] with scalar [s] and add result to [dest]
- [`math\linear\glm_ivec4_mulsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23936) — multiply vector [a] and vector [b] and subtract the result from [dest]
- [`math\linear\glm_ivec4_mulsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23950) — multiply vector [a] with scalar [s] and subtract the result from [dest]
- [`math\linear\glm_ivec4_one`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23964) — set all members of [v] to one
- [`math\linear\glm_ivec4_print`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23976)
- [`math\linear\glm_ivec4_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23989) — multiply vector [a] with scalar s and store result in [dest]
- [`math\linear\glm_ivec4_sub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24003) — subtract vector [b] from vector [a] and store result in [dest]
- [`math\linear\glm_ivec4_subadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24017) — subtract vector [a] from vector [b] and add result to [dest]
- [`math\linear\glm_ivec4_subadds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24031) — subtract scalar [s] from vector [a] and add result to [dest]
- [`math\linear\glm_ivec4_subs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24045) — subtract scalar s from vector [v] and store result in [dest]
- [`math\linear\glm_ivec4_subsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24059) — subtract vector [a] from vector [b] and subtract result from [dest]
- [`math\linear\glm_ivec4_subsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24073) — subtract scalar [s] from vector [a] and subtract result from [dest]
- [`math\linear\glm_ivec4_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24087) — set all members of [v] to zero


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

- [`math\linear\glm_perlin_vec2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26426)
- [`math\linear\glm_vec2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29165) — init vec2 using another vector
- [`math\linear\glm_vec2_abs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29178) — absolute value of v
- [`math\linear\glm_vec2_add`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29191) — add a vector to b vector store result in dest
- [`math\linear\glm_vec2_addadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29205) — add two vectors and add result to sum
- [`math\linear\glm_vec2_adds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29219) — add scalar to v vector store result in dest (d = v + s)
- [`math\linear\glm_vec2_addsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29233) — add two vectors and sub result to dest
- [`math\linear\glm_vec2_center`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29247) — find center point of two vector
- [`math\linear\glm_vec2_clamp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29261) — clamp vector's individual members between min and max values
- [`math\linear\glm_vec2_complex_conjugate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29275) — treat the vector as a complex number and conjugate it as such.
- [`math\linear\glm_vec2_complex_div`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29288) — treat vectors as complex numbers and divide them as such.
- [`math\linear\glm_vec2_complex_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29302) — treat vectors as complex numbers and multiply them as such.
- [`math\linear\glm_vec2_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29316) — copy all members of [a] to [dest]
- [`math\linear\glm_vec2_cross`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29329)
- [`math\linear\glm_vec2_distance`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29342) — distance between two vectors
- [`math\linear\glm_vec2_distance2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29355) — squared distance between two vectors
- [`math\linear\glm_vec2_div`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29368) — div vector with another component-wise division: d = a / b
- [`math\linear\glm_vec2_divs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29382) — div vector with scalar: d = v / s
- [`math\linear\glm_vec2_dot`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29396)
- [`math\linear\glm_vec2_eq`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29409) — check if vector is equal to value (without epsilon)
- [`math\linear\glm_vec2_eq_all`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29422) — check if vector members are equal (without epsilon)
- [`math\linear\glm_vec2_eq_eps`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29434) — check if vector is equal to value (with epsilon)
- [`math\linear\glm_vec2_eqv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29447) — check if vector is equal to another (without epsilon)
- [`math\linear\glm_vec2_eqv_eps`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29460) — check if vector is equal to another (with epsilon)
- [`math\linear\glm_vec2_fill`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29473) — fill a vector with specified value
- [`math\linear\glm_vec2_floor`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29486) — floor of each vector item
- [`math\linear\glm_vec2_fract`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29499) — fractional part of each vector item
- [`math\linear\glm_vec2_isinf`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29512) — check if one of items is INFINITY you should only use this in DEBUG mode or very critical asserts
- [`math\linear\glm_vec2_isnan`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29524) — check if one of items is NaN (not a number) you should only use this in DEBUG mode or very critical asserts
- [`math\linear\glm_vec2_isvalid`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29536) — check if all items are valid number you should only use this in DEBUG mode or very critical asserts
- [`math\linear\glm_vec2_lerp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29548) — linear interpolation between two vector
- [`math\linear\glm_vec2_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29563) — Create two dimensional vector from pointer
- [`math\linear\glm_vec2_max`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29576) — max value of vector
- [`math\linear\glm_vec2_maxadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29588) — add max of two vectors to result/dest
- [`math\linear\glm_vec2_maxsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29602) — sub max of two vectors to result/dest
- [`math\linear\glm_vec2_maxv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29616) — max values of vectors
- [`math\linear\glm_vec2_min`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29630) — min value of vector
- [`math\linear\glm_vec2_minadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29642) — add min of two vectors to result/dest
- [`math\linear\glm_vec2_minsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29656) — sub min of two vectors to result/dest
- [`math\linear\glm_vec2_minv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29670) — min values of vectors
- [`math\linear\glm_vec2_mods`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29684) — mod of each vector item, result is written to dest (dest = v % s)
- [`math\linear\glm_vec2_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29698) — multiply two vectors (component-wise multiplication)
- [`math\linear\glm_vec2_muladd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29712) — mul two vectors and add result to dest
- [`math\linear\glm_vec2_muladds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29726) — mul vector with scalar and add result to sum
- [`math\linear\glm_vec2_mulsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29740) — mul two vectors and sub result to dest
- [`math\linear\glm_vec2_mulsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29754) — mul vector with scalar and sub result to sum
- [`math\linear\glm_vec2_negate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29768)
- [`math\linear\glm_vec2_negate_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29780) — negate vector components and store result in dest
- [`math\linear\glm_vec2_norm`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29793) — norm (magnitude) of vec2
- [`math\linear\glm_vec2_norm2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29805) — norm * norm (magnitude) of vec
- [`math\linear\glm_vec2_normalize`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29817) — normalize vector and store result in same vec
- [`math\linear\glm_vec2_normalize_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29829) — normalize vector to dest
- [`math\linear\glm_vec2_one`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29842)
- [`math\linear\glm_vec2_print`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29854)
- [`math\linear\glm_vec2_reflect`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29867) — reflection vector using an incident ray and a surface normal
- [`math\linear\glm_vec2_refract`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29881) — computes refraction vector for an incident vector and a surface normal.
- [`math\linear\glm_vec2_rotate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29896) — rotate vec2 around origin by angle (CCW: counterclockwise)
- [`math\linear\glm_vec2_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29910) — multiply/scale vector with scalar: result = v * s
- [`math\linear\glm_vec2_scale_as`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29924) — scale as vector specified: result = unit(v) * s
- [`math\linear\glm_vec2_sign`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29938) — get sign of 32 bit float as +1, -1, 0
- [`math\linear\glm_vec2_sqrt`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29951) — square root of each vector item
- [`math\linear\glm_vec2_step`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29964)
- [`math\linear\glm_vec2_stepr`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29978) — threshold a value with *vector* as the threshold condition is: (x < edge[i]) ? 0.0 : 1.0
- [`math\linear\glm_vec2_steps`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29992) — threshold each vector item with scalar condition is: (x[i] < edge) ? 0.0 : 1.0
- [`math\linear\glm_vec2_sub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30006) — subtract b vector from a vector store result in dest
- [`math\linear\glm_vec2_subadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30020) — sub two vectors and add result to dest
- [`math\linear\glm_vec2_subs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30034) — subtract scalar from v vector store result in dest (d = v - s)
- [`math\linear\glm_vec2_subsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30048) — sub two vectors and sub result to dest
- [`math\linear\glm_vec2_swap`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30062)
- [`math\linear\glm_vec2_swizzle`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30075)
- [`math\linear\glm_vec2_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30089)


<a id="family-v4"></a>
### Four-component vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v` | Input 4-component vectors (`vec4`). Array forms of `normalize` and `clamp` modify the vector in place; `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |

- [`math\linear\glm_perlin_vec4`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26450)
- [`math\linear\glm_plane_normalize`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27577)
- [`math\linear\glm_vec4`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31260) — init vec4 using vec3
- [`math\linear\glm_vec4_abs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31274) — absolute value of each vector item
- [`math\linear\glm_vec4_add`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31287) — add b vector to a vector store result in dest
- [`math\linear\glm_vec4_addadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31301) — add two vectors and add result to sum
- [`math\linear\glm_vec4_adds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31315) — add scalar to v vector store result in dest (d = v + vec(s))
- [`math\linear\glm_vec4_addsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31329) — add two vectors and sub result to dest
- [`math\linear\glm_vec4_applesimd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31343) — converts vec4 to Apple's simd type simd_float4
- [`math\linear\glm_vec4_broadcast`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31355) — fill a vector with specified value
- [`math\linear\glm_vec4_clamp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31368) — clamp vector's individual members between min and max values
- [`math\linear\glm_vec4_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31382) — copy all members of [a] to [dest]
- [`math\linear\glm_vec4_copy3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31395) — copy first 3 members of [a] to [dest]
- [`math\linear\glm_vec4_cubic`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31408) — helper to fill vec4 as [S^3, S^2, S, 1]
- [`math\linear\glm_vec4_distance`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31421) — distance between two vectors
- [`math\linear\glm_vec4_distance2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31434) — squared distance between two vectors
- [`math\linear\glm_vec4_div`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31447) — div vector with another component-wise division: d = a / b
- [`math\linear\glm_vec4_divs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31461) — div vec4 vector with scalar: d = v / s
- [`math\linear\glm_vec4_dot`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31475)
- [`math\linear\glm_vec4_eq`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31488) — check if vector is equal to value (without epsilon)
- [`math\linear\glm_vec4_eq_all`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31501) — check if vector members are equal (without epsilon)
- [`math\linear\glm_vec4_eq_eps`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31513) — check if vector is equal to value (with epsilon)


[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
