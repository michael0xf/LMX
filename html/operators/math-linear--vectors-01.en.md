# Vectors — 1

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

- [`math\linear\cross`](../../docs/core_catalog/bindings/math.lm2#L15045)
- [`math\linear\dot`](../../docs/core_catalog/bindings/math.lm2#L14363)
- [`math\linear\normalize`](../../docs/core_catalog/bindings/math.lm2#L20403) — normalize vec3 and store result in same vec
- [`math\linear\normalize_to`](../../docs/core_catalog/bindings/math.lm2#L20825) — normalize vec3 to dest
- [`math\linear\perlin_vec3`](../../docs/core_catalog/bindings/math.lm2#L18912)
- [`math\linear\vec3`](../../docs/core_catalog/bindings/math.lm2#L20669) — init vec3 using vec4
- [`math\linear\vec3_abs`](../../docs/core_catalog/bindings/math.lm2#L20865) — absolute value of each vector item
- [`math\linear\vec3_add`](../../docs/core_catalog/bindings/math.lm2#L16247) — add a vector to b vector store result in dest
- [`math\linear\vec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L16252) — add two vectors and add result to sum
- [`math\linear\vec3_adds`](../../docs/core_catalog/bindings/math.lm2#L11489) — add scalar to v vector store result in dest (d = v + s)
- [`math\linear\vec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L16257) — add two vectors and sub result to dest
- [`math\linear\vec3_angle`](../../docs/core_catalog/bindings/math.lm2#L14973) — angle between two vector
- [`math\linear\vec3_applesimd`](../../docs/core_catalog/bindings/math.lm2#L20463) — converts vec3 to Apple's simd type simd_float3
- [`math\linear\vec3_broadcast`](../../docs/core_catalog/bindings/math.lm2#L9373) — fill a vector with specified value
- [`math\linear\vec3_center`](../../docs/core_catalog/bindings/math.lm2#L16262) — find center point of two vector
- [`math\linear\vec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L10858) — clamp vector's individual members between min and max values
- [`math\linear\vec3_copy`](../../docs/core_catalog/bindings/math.lm2#L16493) — copy all members of [a] to [dest]
- [`math\linear\vec3_cross`](../../docs/core_catalog/bindings/math.lm2#L16267) — cross product of two vector (RH)
- [`math\linear\vec3_crossn`](../../docs/core_catalog/bindings/math.lm2#L16272) — cross product of two vector (RH) and normalize the result
- [`math\linear\vec3_distance`](../../docs/core_catalog/bindings/math.lm2#L14978) — distance between two vectors
- [`math\linear\vec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L14983) — squared distance between two vectors
- [`math\linear\vec3_div`](../../docs/core_catalog/bindings/math.lm2#L16277) — div vector with another component-wise division: d = a / b
- [`math\linear\vec3_divs`](../../docs/core_catalog/bindings/math.lm2#L11494) — div vector with scalar: d = v / s
- [`math\linear\vec3_dot`](../../docs/core_catalog/bindings/math.lm2#L14988)
- [`math\linear\vec3_eq`](../../docs/core_catalog/bindings/math.lm2#L10795) — check if vector is equal to value (without epsilon)
- [`math\linear\vec3_eq_all`](../../docs/core_catalog/bindings/math.lm2#L20468) — check if vector members are equal (without epsilon)
- [`math\linear\vec3_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L10800) — check if vector is equal to value (with epsilon)
- [`math\linear\vec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L14993) — check if vector is equal to another (without epsilon)
- [`math\linear\vec3_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L14998) — check if vector is equal to another (with epsilon)
- [`math\linear\vec3_faceforward`](../../docs/core_catalog/bindings/math.lm2#L18774) — a vector pointing in the same direction as another
- [`math\linear\vec3_fill`](../../docs/core_catalog/bindings/math.lm2#L10805) — fill a vector with specified value
- [`math\linear\vec3_floor`](../../docs/core_catalog/bindings/math.lm2#L20870) — floor of each vector item
- [`math\linear\vec3_fract`](../../docs/core_catalog/bindings/math.lm2#L20875) — fractional part of each vector item
- [`math\linear\vec3_hadd`](../../docs/core_catalog/bindings/math.lm2#L20473) — vector reduction by summation
- [`math\linear\vec3_isinf`](../../docs/core_catalog/bindings/math.lm2#L20478) — check if one of items is INFINITY you should only use this in DEBUG mode or very critical asserts
- [`math\linear\vec3_isnan`](../../docs/core_catalog/bindings/math.lm2#L20483) — check if one of items is NaN (not a number) you should only use this in DEBUG mode or very critical asserts
- [`math\linear\vec3_isvalid`](../../docs/core_catalog/bindings/math.lm2#L20488) — check if all items are valid number you should only use this in DEBUG mode or very critical asserts
- [`math\linear\vec3_lerp`](../../docs/core_catalog/bindings/math.lm2#L12538) — linear interpolation between two vectors
- [`math\linear\vec3_lerpc`](../../docs/core_catalog/bindings/math.lm2#L12543) — linear interpolation between two vectors (clamped)
- [`math\linear\vec3_make`](../../docs/core_catalog/bindings/math.lm2#L13722) — Create three dimensional vector from pointer
- [`math\linear\vec3_max`](../../docs/core_catalog/bindings/math.lm2#L20493) — max value of vector
- [`math\linear\vec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L16282) — add max of two vectors to result/dest
- [`math\linear\vec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L16287) — sub max of two vectors to result/dest
- [`math\linear\vec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L16292) — max values of vectors
- [`math\linear\vec3_min`](../../docs/core_catalog/bindings/math.lm2#L20498) — min value of vector
- [`math\linear\vec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L16297) — add min of two vectors to result/dest
- [`math\linear\vec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L16302) — sub min of two vectors to result/dest
- [`math\linear\vec3_minv`](../../docs/core_catalog/bindings/math.lm2#L16307) — min values of vectors
- [`math\linear\vec3_mix`](../../docs/core_catalog/bindings/math.lm2#L12548) — linear interpolation between two vectors
- [`math\linear\vec3_mixc`](../../docs/core_catalog/bindings/math.lm2#L12553) — linear interpolation between two vectors (clamped)
- [`math\linear\vec3_mods`](../../docs/core_catalog/bindings/math.lm2#L11499) — mod of each vector item, result is written to dest (dest = v % s)
- [`math\linear\vec3_mul`](../../docs/core_catalog/bindings/math.lm2#L16312) — multiply two vectors (component-wise multiplication)
- [`math\linear\vec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L16317) — mul two vectors and add result to dest
- [`math\linear\vec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L11007) — mul vector with scalar and add result to sum
- [`math\linear\vec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L16322) — mul two vectors and sub result to dest
- [`math\linear\vec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L11012) — mul vector with scalar and sub result to dest
- [`math\linear\vec3_negate`](../../docs/core_catalog/bindings/math.lm2#L20503)
- [`math\linear\vec3_negate_to`](../../docs/core_catalog/bindings/math.lm2#L20880) — negate vector components and store result in dest
- [`math\linear\vec3_norm`](../../docs/core_catalog/bindings/math.lm2#L20508) — euclidean norm (magnitude), also called L2 norm this will give magnitude of vector in euclidean space
- [`math\linear\vec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L20513) — norm * norm (magnitude) of vec
- [`math\linear\vec3_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L20518) — infinity norm of vec3 Also known as Maximum norm.
- [`math\linear\vec3_norm_one`](../../docs/core_catalog/bindings/math.lm2#L20523) — L1 norm of vec3 Also known as Manhattan Distance or Taxicab norm.
- [`math\linear\vec3_normalize`](../../docs/core_catalog/bindings/math.lm2#L20528) — normalize vec3 and store result in same vec
- [`math\linear\vec3_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L20885) — normalize vec3 to dest
- [`math\linear\vec3_one`](../../docs/core_catalog/bindings/math.lm2#L20533)
- [`math\linear\vec3_ortho`](../../docs/core_catalog/bindings/math.lm2#L20890) — possible orthogonal/perpendicular vector
- [`math\linear\vec3_print`](../../docs/core_catalog/bindings/math.lm2#L13220)
- [`math\linear\vec3_proj`](../../docs/core_catalog/bindings/math.lm2#L16327) — project a vector onto b vector
- [`math\linear\vec3_reflect`](../../docs/core_catalog/bindings/math.lm2#L21034) — reflection vector using an incident ray and a surface normal
- [`math\linear\vec3_refract`](../../docs/core_catalog/bindings/math.lm2#L12733) — computes refraction vector for an incident vector and a surface normal.
- [`math\linear\vec3_rotate`](../../docs/core_catalog/bindings/math.lm2#L11345) — rotate vec3 around axis by angle using Rodrigues' rotation formula
- [`math\linear\vec3_rotate_m3`](../../docs/core_catalog/bindings/math.lm2#L18466) — apply rotation matrix to vector
- [`math\linear\vec3_rotate_m4`](../../docs/core_catalog/bindings/math.lm2#L18471) — apply rotation matrix to vector
- [`math\linear\vec3_scale`](../../docs/core_catalog/bindings/math.lm2#L11504) — multiply/scale vec3 vector with scalar: result = v * s
- [`math\linear\vec3_scale_as`](../../docs/core_catalog/bindings/math.lm2#L11509) — make vec3 vector scale as specified: result = unit(v) * s
- [`math\linear\vec3_sign`](../../docs/core_catalog/bindings/math.lm2#L20895) — get sign of 32 bit float as +1, -1, 0
- [`math\linear\vec3_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L12558) — smooth Hermite interpolation between two vectors
- [`math\linear\vec3_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L12563) — smooth Hermite interpolation between two vectors (clamped)
- [`math\linear\vec3_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L17052) — threshold function with a smooth transition
- [`math\linear\vec3_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L9121) — threshold function with a smooth transition (unidimensional)
- [`math\linear\vec3_sqrt`](../../docs/core_catalog/bindings/math.lm2#L20900) — square root of each vector item
- [`math\linear\vec3_step`](../../docs/core_catalog/bindings/math.lm2#L17110)
- [`math\linear\vec3_stepr`](../../docs/core_catalog/bindings/math.lm2#L11054) — threshold a value with *vector* as the threshold condition is: (x < edge[i]) ? 0.0 : 1.0
- [`math\linear\vec3_steps`](../../docs/core_catalog/bindings/math.lm2#L9411) — threshold each vector item with scalar condition is: (x[i] < edge) ? 0.0 : 1.0
- [`math\linear\vec3_sub`](../../docs/core_catalog/bindings/math.lm2#L16332) — subtract b vector from a vector store result in dest
- [`math\linear\vec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L16337) — sub two vectors and add result to dest
- [`math\linear\vec3_subs`](../../docs/core_catalog/bindings/math.lm2#L11514) — subtract scalar from v vector store result in dest (d = v - s)
- [`math\linear\vec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L16342) — sub two vectors and sub result to dest
- [`math\linear\vec3_swap`](../../docs/core_catalog/bindings/math.lm2#L15003)
- [`math\linear\vec3_swizzle`](../../docs/core_catalog/bindings/math.lm2#L12173)
- [`math\linear\vec3_zero`](../../docs/core_catalog/bindings/math.lm2#L20538)


<a id="family-iv2"></a>
### Two-component integer vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v` | Input vectors of 2 integer components (`ivec2`); array `clamp` modifies it in place, while `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |

- [`math\linear\ivec2`](../../docs/core_catalog/bindings/math.lm2#L13748) — init ivec2 using vec3 or vec4
- [`math\linear\ivec2_abs`](../../docs/core_catalog/bindings/math.lm2#L20810) — absolute value of v
- [`math\linear\ivec2_add`](../../docs/core_catalog/bindings/math.lm2#L15902) — add vector [a] to vector [b] and store result in [dest]
- [`math\linear\ivec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L15907) — add vector [a] with vector [b] and add result to vector [dest]
- [`math\linear\ivec2_addadds`](../../docs/core_catalog/bindings/math.lm2#L12039) — add scalar [s] onto vector [a] and add result to vector [dest]
- [`math\linear\ivec2_adds`](../../docs/core_catalog/bindings/math.lm2#L12245) — add scalar s to vector [v] and store result in [dest]
- [`math\linear\ivec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L15912) — add vector [a] to vector [b] and subtract the result from [dest]
- [`math\linear\ivec2_addsubs`](../../docs/core_catalog/bindings/math.lm2#L12044) — add scalar [s] to vector [a] and subtract the result from [dest]
- [`math\linear\ivec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L11836) — clamp each member of [v] between minVal and maxVal (inclusive)
- [`math\linear\ivec2_copy`](../../docs/core_catalog/bindings/math.lm2#L16468) — copy all members of [a] to [dest]
- [`math\linear\ivec2_cross`](../../docs/core_catalog/bindings/math.lm2#L14883)
- [`math\linear\ivec2_distance`](../../docs/core_catalog/bindings/math.lm2#L14888) — distance between two vectors
- [`math\linear\ivec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L14893) — squared distance between two vectors
- [`math\linear\ivec2_div`](../../docs/core_catalog/bindings/math.lm2#L15917) — div vector with another component-wise division: d = a / b
- [`math\linear\ivec2_divs`](../../docs/core_catalog/bindings/math.lm2#L12250) — div vector with scalar: d = v / s
- [`math\linear\ivec2_dot`](../../docs/core_catalog/bindings/math.lm2#L14898)
- [`math\linear\ivec2_eq`](../../docs/core_catalog/bindings/math.lm2#L11674) — check if vector is equal to value
- [`math\linear\ivec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L14903) — check if vector is equal to another
- [`math\linear\ivec2_fill`](../../docs/core_catalog/bindings/math.lm2#L11679) — fill a vector with specified value
- [`math\linear\ivec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L15922) — add maximum of vector [a] and vector [b] to vector [dest]
- [`math\linear\ivec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L15927) — subtract maximum of vector [a] and vector [b] from vector [dest]
- [`math\linear\ivec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L15932) — set each member of dest to greater of vector a and b
- [`math\linear\ivec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L15937) — add minimum of vector [a] and vector [b] to vector [dest]
- [`math\linear\ivec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L15942) — subtract minimum of vector [a] and vector [b] from vector [dest]
- [`math\linear\ivec2_minv`](../../docs/core_catalog/bindings/math.lm2#L15947) — set each member of dest to lesser of vector a and b
- [`math\linear\ivec2_mod`](../../docs/core_catalog/bindings/math.lm2#L15952) — mod vector with another component-wise modulo: d = a % b
- [`math\linear\ivec2_mul`](../../docs/core_catalog/bindings/math.lm2#L15957) — multiply vector [a] with vector [b] and store result in [dest]
- [`math\linear\ivec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L15962) — multiply vector [a] with vector [b] and add result to [dest]
- [`math\linear\ivec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L12049) — multiply vector [a] with scalar [s] and add result to [dest]
- [`math\linear\ivec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L15967) — multiply vector [a] and vector [b] and subtract the result from [dest]
- [`math\linear\ivec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L12054) — multiply vector [a] with scalar [s] and subtract the result from [dest]
- [`math\linear\ivec2_one`](../../docs/core_catalog/bindings/math.lm2#L20363) — set all members of [v] to one
- [`math\linear\ivec2_print`](../../docs/core_catalog/bindings/math.lm2#L13200)
- [`math\linear\ivec2_scale`](../../docs/core_catalog/bindings/math.lm2#L12255) — multiply vector [a] with scalar s and store result in [dest]
- [`math\linear\ivec2_sub`](../../docs/core_catalog/bindings/math.lm2#L15972) — subtract vector [b] from vector [a] and store result in [dest]
- [`math\linear\ivec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L15977) — subtract vector [a] from vector [b] and add result to [dest]
- [`math\linear\ivec2_subadds`](../../docs/core_catalog/bindings/math.lm2#L12059) — subtract scalar [s] from vector [a] and add result to [dest]
- [`math\linear\ivec2_subs`](../../docs/core_catalog/bindings/math.lm2#L12260) — subtract scalar s from vector [v] and store result in [dest]
- [`math\linear\ivec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L15982) — subtract vector [a] from vector [b] and subtract result from [dest]
- [`math\linear\ivec2_subsubs`](../../docs/core_catalog/bindings/math.lm2#L12064) — subtract scalar [s] from vector [a] and subtract result from [dest]
- [`math\linear\ivec2_zero`](../../docs/core_catalog/bindings/math.lm2#L20368) — set all members of [v] to zero


<a id="family-iv3"></a>
### Three-component integer vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v` | Input vectors of 3 integer components (`ivec3`); array `clamp` modifies it in place, while `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |

- [`math\linear\ivec3`](../../docs/core_catalog/bindings/math.lm2#L20664) — init ivec3 using ivec4
- [`math\linear\ivec3_abs`](../../docs/core_catalog/bindings/math.lm2#L20815) — absolute value of v
- [`math\linear\ivec3_add`](../../docs/core_catalog/bindings/math.lm2#L15987) — add vector [a] to vector [b] and store result in [dest]
- [`math\linear\ivec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L15992) — add vector [a] with vector [b] and add result to vector [dest]
- [`math\linear\ivec3_addadds`](../../docs/core_catalog/bindings/math.lm2#L12069) — add scalar [s] onto vector [a] and add result to vector [dest]
- [`math\linear\ivec3_adds`](../../docs/core_catalog/bindings/math.lm2#L12265) — add scalar s to vector [v] and store result in [dest]
- [`math\linear\ivec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L15997) — add vector [a] to vector [b] and subtract the result from [dest]
- [`math\linear\ivec3_addsubs`](../../docs/core_catalog/bindings/math.lm2#L12074) — add scalar [s] to vector [a] and subtract the result from [dest]
- [`math\linear\ivec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L11841) — clamp each member of [v] between minVal and maxVal (inclusive)
- [`math\linear\ivec3_copy`](../../docs/core_catalog/bindings/math.lm2#L16473) — copy all members of [a] to [dest]
- [`math\linear\ivec3_distance`](../../docs/core_catalog/bindings/math.lm2#L14908) — distance between two vectors
- [`math\linear\ivec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L14913) — squared distance between two vectors
- [`math\linear\ivec3_div`](../../docs/core_catalog/bindings/math.lm2#L16002) — div vector with another component-wise division: d = a / b
- [`math\linear\ivec3_divs`](../../docs/core_catalog/bindings/math.lm2#L12270) — div vector with scalar: d = v / s
- [`math\linear\ivec3_dot`](../../docs/core_catalog/bindings/math.lm2#L14918)
- [`math\linear\ivec3_eq`](../../docs/core_catalog/bindings/math.lm2#L11684) — check if vector is equal to value
- [`math\linear\ivec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L14923) — check if vector is equal to another
- [`math\linear\ivec3_fill`](../../docs/core_catalog/bindings/math.lm2#L11689) — fill a vector with specified value
- [`math\linear\ivec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L16007) — add maximum of vector [a] and vector [b] to vector [dest]
- [`math\linear\ivec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L16012) — subtract maximum of vector [a] and vector [b] from vector [dest]
- [`math\linear\ivec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L16017) — set each member of dest to greater of vector a and b
- [`math\linear\ivec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L16022) — add minimum of vector [a] and vector [b] to vector [dest]
- [`math\linear\ivec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L16027) — subtract minimum of vector [a] and vector [b] from vector [dest]
- [`math\linear\ivec3_minv`](../../docs/core_catalog/bindings/math.lm2#L16032) — set each member of dest to lesser of vector a and b
- [`math\linear\ivec3_mod`](../../docs/core_catalog/bindings/math.lm2#L16037) — Element-wise modulo operation on ivec3 vectors: dest = a % b
- [`math\linear\ivec3_mul`](../../docs/core_catalog/bindings/math.lm2#L16042) — multiply vector [a] with vector [b] and store result in [dest]
- [`math\linear\ivec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L16047) — multiply vector [a] with vector [b] and add result to [dest]
- [`math\linear\ivec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L12079) — multiply vector [a] with scalar [s] and add result to [dest]
- [`math\linear\ivec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L16052) — multiply vector [a] and vector [b] and subtract the result from [dest]
- [`math\linear\ivec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L12084) — multiply vector [a] with scalar [s] and subtract the result from [dest]
- [`math\linear\ivec3_norm`](../../docs/core_catalog/bindings/math.lm2#L20373) — euclidean norm (magnitude), also called L2 norm this will give magnitude of vector in euclidean space
- [`math\linear\ivec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L20378) — norm * norm (magnitude) of vec
- [`math\linear\ivec3_one`](../../docs/core_catalog/bindings/math.lm2#L20383) — set all members of [v] to one
- [`math\linear\ivec3_print`](../../docs/core_catalog/bindings/math.lm2#L13205)
- [`math\linear\ivec3_scale`](../../docs/core_catalog/bindings/math.lm2#L12275) — multiply vector [a] with scalar s and store result in [dest]
- [`math\linear\ivec3_sub`](../../docs/core_catalog/bindings/math.lm2#L16057) — subtract vector [b] from vector [a] and store result in [dest]
- [`math\linear\ivec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L16062) — subtract vector [a] from vector [b] and add result to [dest]
- [`math\linear\ivec3_subadds`](../../docs/core_catalog/bindings/math.lm2#L12089) — subtract scalar [s] from vector [a] and add result to [dest]
- [`math\linear\ivec3_subs`](../../docs/core_catalog/bindings/math.lm2#L12280) — subtract scalar s from vector [v] and store result in [dest]
- [`math\linear\ivec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L16067) — subtract vector [a] from vector [b] and subtract result from [dest]
- [`math\linear\ivec3_subsubs`](../../docs/core_catalog/bindings/math.lm2#L12094) — subtract scalar [s] from vector [a] and subtract result from [dest]
- [`math\linear\ivec3_zero`](../../docs/core_catalog/bindings/math.lm2#L20388) — set all members of [v] to zero


<a id="family-iv4"></a>
### Four-component integer vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v` | Input vectors of 4 integer components (`ivec4`); array `clamp` modifies it in place, while `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |

- [`math\linear\ivec4`](../../docs/core_catalog/bindings/math.lm2#L12141) — init ivec4 using ivec3
- [`math\linear\ivec4_abs`](../../docs/core_catalog/bindings/math.lm2#L20820) — absolute value of v
- [`math\linear\ivec4_add`](../../docs/core_catalog/bindings/math.lm2#L16072) — add vector [a] to vector [b] and store result in [dest]
- [`math\linear\ivec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L16077) — add vector [a] with vector [b] and add result to vector [dest]
- [`math\linear\ivec4_addadds`](../../docs/core_catalog/bindings/math.lm2#L12099) — add scalar [s] onto vector [a] and add result to vector [dest]
- [`math\linear\ivec4_adds`](../../docs/core_catalog/bindings/math.lm2#L12285) — add scalar s to vector [v] and store result in [dest]
- [`math\linear\ivec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L16082) — add vector [a] to vector [b] and subtract the result from [dest]
- [`math\linear\ivec4_addsubs`](../../docs/core_catalog/bindings/math.lm2#L12104) — add scalar [s] to vector [a] and subtract the result from [dest]
- [`math\linear\ivec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L11846) — clamp each member of [v] between minVal and maxVal (inclusive)
- [`math\linear\ivec4_copy`](../../docs/core_catalog/bindings/math.lm2#L16478) — copy all members of [a] to [dest]
- [`math\linear\ivec4_distance`](../../docs/core_catalog/bindings/math.lm2#L14928) — distance between two vectors
- [`math\linear\ivec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L14933) — squared distance between two vectors
- [`math\linear\ivec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L16087) — add maximum of vector [a] and vector [b] to vector [dest]
- [`math\linear\ivec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L16092) — subtract maximum of vector [a] and vector [b] from vector [dest]
- [`math\linear\ivec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L16097) — set each member of dest to greater of vector a and b
- [`math\linear\ivec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L16102) — add minimum of vector [a] and vector [b] to vector [dest]
- [`math\linear\ivec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L16107) — subtract minimum of vector [a] and vector [b] from vector [dest]
- [`math\linear\ivec4_minv`](../../docs/core_catalog/bindings/math.lm2#L16112) — set each member of dest to lesser of vector a and b
- [`math\linear\ivec4_mul`](../../docs/core_catalog/bindings/math.lm2#L16117) — multiply vector [a] with vector [b] and store result in [dest]
- [`math\linear\ivec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L16122) — multiply vector [a] with vector [b] and add result to [dest]
- [`math\linear\ivec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L12109) — multiply vector [a] with scalar [s] and add result to [dest]
- [`math\linear\ivec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L16127) — multiply vector [a] and vector [b] and subtract the result from [dest]
- [`math\linear\ivec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L12114) — multiply vector [a] with scalar [s] and subtract the result from [dest]
- [`math\linear\ivec4_one`](../../docs/core_catalog/bindings/math.lm2#L20393) — set all members of [v] to one
- [`math\linear\ivec4_print`](../../docs/core_catalog/bindings/math.lm2#L13210)
- [`math\linear\ivec4_scale`](../../docs/core_catalog/bindings/math.lm2#L12290) — multiply vector [a] with scalar s and store result in [dest]
- [`math\linear\ivec4_sub`](../../docs/core_catalog/bindings/math.lm2#L16132) — subtract vector [b] from vector [a] and store result in [dest]
- [`math\linear\ivec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L16137) — subtract vector [a] from vector [b] and add result to [dest]
- [`math\linear\ivec4_subadds`](../../docs/core_catalog/bindings/math.lm2#L12119) — subtract scalar [s] from vector [a] and add result to [dest]
- [`math\linear\ivec4_subs`](../../docs/core_catalog/bindings/math.lm2#L12295) — subtract scalar s from vector [v] and store result in [dest]
- [`math\linear\ivec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L16142) — subtract vector [a] from vector [b] and subtract result from [dest]
- [`math\linear\ivec4_subsubs`](../../docs/core_catalog/bindings/math.lm2#L12124) — subtract scalar [s] from vector [a] and subtract result from [dest]
- [`math\linear\ivec4_zero`](../../docs/core_catalog/bindings/math.lm2#L20398) — set all members of [v] to zero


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

- [`math\linear\perlin_vec2`](../../docs/core_catalog/bindings/math.lm2#L18907)
- [`math\linear\vec2`](../../docs/core_catalog/bindings/math.lm2#L13753) — init vec2 using another vector
- [`math\linear\vec2_abs`](../../docs/core_catalog/bindings/math.lm2#L20830) — absolute value of v
- [`math\linear\vec2_add`](../../docs/core_catalog/bindings/math.lm2#L16152) — add a vector to b vector store result in dest
- [`math\linear\vec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L16157) — add two vectors and add result to sum
- [`math\linear\vec2_adds`](../../docs/core_catalog/bindings/math.lm2#L11459) — add scalar to v vector store result in dest (d = v + s)
- [`math\linear\vec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L16162) — add two vectors and sub result to dest
- [`math\linear\vec2_center`](../../docs/core_catalog/bindings/math.lm2#L16167) — find center point of two vector
- [`math\linear\vec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L10880) — clamp vector's individual members between min and max values
- [`math\linear\vec2_complex_conjugate`](../../docs/core_catalog/bindings/math.lm2#L16483) — treat the vector as a complex number and conjugate it as such.
- [`math\linear\vec2_complex_div`](../../docs/core_catalog/bindings/math.lm2#L16172) — treat vectors as complex numbers and divide them as such.
- [`math\linear\vec2_complex_mul`](../../docs/core_catalog/bindings/math.lm2#L16177) — treat vectors as complex numbers and multiply them as such.
- [`math\linear\vec2_copy`](../../docs/core_catalog/bindings/math.lm2#L16488) — copy all members of [a] to [dest]
- [`math\linear\vec2_cross`](../../docs/core_catalog/bindings/math.lm2#L14938)
- [`math\linear\vec2_distance`](../../docs/core_catalog/bindings/math.lm2#L14943) — distance between two vectors
- [`math\linear\vec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L14948) — squared distance between two vectors
- [`math\linear\vec2_div`](../../docs/core_catalog/bindings/math.lm2#L16182) — div vector with another component-wise division: d = a / b
- [`math\linear\vec2_divs`](../../docs/core_catalog/bindings/math.lm2#L11464) — div vector with scalar: d = v / s
- [`math\linear\vec2_dot`](../../docs/core_catalog/bindings/math.lm2#L14953)
- [`math\linear\vec2_eq`](../../docs/core_catalog/bindings/math.lm2#L10780) — check if vector is equal to value (without epsilon)
- [`math\linear\vec2_eq_all`](../../docs/core_catalog/bindings/math.lm2#L20408) — check if vector members are equal (without epsilon)
- [`math\linear\vec2_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L10785) — check if vector is equal to value (with epsilon)
- [`math\linear\vec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L14958) — check if vector is equal to another (without epsilon)
- [`math\linear\vec2_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L14963) — check if vector is equal to another (with epsilon)
- [`math\linear\vec2_fill`](../../docs/core_catalog/bindings/math.lm2#L10790) — fill a vector with specified value
- [`math\linear\vec2_floor`](../../docs/core_catalog/bindings/math.lm2#L20835) — floor of each vector item
- [`math\linear\vec2_fract`](../../docs/core_catalog/bindings/math.lm2#L20840) — fractional part of each vector item
- [`math\linear\vec2_isinf`](../../docs/core_catalog/bindings/math.lm2#L20413) — check if one of items is INFINITY you should only use this in DEBUG mode or very critical asserts
- [`math\linear\vec2_isnan`](../../docs/core_catalog/bindings/math.lm2#L20418) — check if one of items is NaN (not a number) you should only use this in DEBUG mode or very critical asserts
- [`math\linear\vec2_isvalid`](../../docs/core_catalog/bindings/math.lm2#L20423) — check if all items are valid number you should only use this in DEBUG mode or very critical asserts
- [`math\linear\vec2_lerp`](../../docs/core_catalog/bindings/math.lm2#L12533) — linear interpolation between two vector
- [`math\linear\vec2_make`](../../docs/core_catalog/bindings/math.lm2#L13717) — Create two dimensional vector from pointer
- [`math\linear\vec2_max`](../../docs/core_catalog/bindings/math.lm2#L20428) — max value of vector
- [`math\linear\vec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L16187) — add max of two vectors to result/dest
- [`math\linear\vec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L16192) — sub max of two vectors to result/dest
- [`math\linear\vec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L16197) — max values of vectors
- [`math\linear\vec2_min`](../../docs/core_catalog/bindings/math.lm2#L20433) — min value of vector
- [`math\linear\vec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L16202) — add min of two vectors to result/dest
- [`math\linear\vec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L16207) — sub min of two vectors to result/dest
- [`math\linear\vec2_minv`](../../docs/core_catalog/bindings/math.lm2#L16212) — min values of vectors
- [`math\linear\vec2_mods`](../../docs/core_catalog/bindings/math.lm2#L11469) — mod of each vector item, result is written to dest (dest = v % s)
- [`math\linear\vec2_mul`](../../docs/core_catalog/bindings/math.lm2#L16217) — multiply two vectors (component-wise multiplication)
- [`math\linear\vec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L16222) — mul two vectors and add result to dest
- [`math\linear\vec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L10997) — mul vector with scalar and add result to sum
- [`math\linear\vec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L16227) — mul two vectors and sub result to dest
- [`math\linear\vec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L11002) — mul vector with scalar and sub result to sum
- [`math\linear\vec2_negate`](../../docs/core_catalog/bindings/math.lm2#L20438)
- [`math\linear\vec2_negate_to`](../../docs/core_catalog/bindings/math.lm2#L20845) — negate vector components and store result in dest
- [`math\linear\vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L21049) — norm (magnitude) of vec2
- [`math\linear\vec2_norm2`](../../docs/core_catalog/bindings/math.lm2#L20443) — norm * norm (magnitude) of vec
- [`math\linear\vec2_normalize`](../../docs/core_catalog/bindings/math.lm2#L20448) — normalize vector and store result in same vec
- [`math\linear\vec2_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L20850) — normalize vector to dest
- [`math\linear\vec2_one`](../../docs/core_catalog/bindings/math.lm2#L20453)
- [`math\linear\vec2_print`](../../docs/core_catalog/bindings/math.lm2#L13215)
- [`math\linear\vec2_reflect`](../../docs/core_catalog/bindings/math.lm2#L21029) — reflection vector using an incident ray and a surface normal
- [`math\linear\vec2_refract`](../../docs/core_catalog/bindings/math.lm2#L12728) — computes refraction vector for an incident vector and a surface normal.
- [`math\linear\vec2_rotate`](../../docs/core_catalog/bindings/math.lm2#L11362) — rotate vec2 around origin by angle (CCW: counterclockwise)
- [`math\linear\vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L11474) — multiply/scale vector with scalar: result = v * s
- [`math\linear\vec2_scale_as`](../../docs/core_catalog/bindings/math.lm2#L11479) — scale as vector specified: result = unit(v) * s
- [`math\linear\vec2_sign`](../../docs/core_catalog/bindings/math.lm2#L20855) — get sign of 32 bit float as +1, -1, 0
- [`math\linear\vec2_sqrt`](../../docs/core_catalog/bindings/math.lm2#L20860) — square root of each vector item
- [`math\linear\vec2_step`](../../docs/core_catalog/bindings/math.lm2#L17105)
- [`math\linear\vec2_stepr`](../../docs/core_catalog/bindings/math.lm2#L11049) — threshold a value with *vector* as the threshold condition is: (x < edge[i]) ? 0.0 : 1.0
- [`math\linear\vec2_steps`](../../docs/core_catalog/bindings/math.lm2#L9406) — threshold each vector item with scalar condition is: (x[i] < edge) ? 0.0 : 1.0
- [`math\linear\vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L16232) — subtract b vector from a vector store result in dest
- [`math\linear\vec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L16237) — sub two vectors and add result to dest
- [`math\linear\vec2_subs`](../../docs/core_catalog/bindings/math.lm2#L11484) — subtract scalar from v vector store result in dest (d = v - s)
- [`math\linear\vec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L16242) — sub two vectors and sub result to dest
- [`math\linear\vec2_swap`](../../docs/core_catalog/bindings/math.lm2#L14968)
- [`math\linear\vec2_swizzle`](../../docs/core_catalog/bindings/math.lm2#L12168)
- [`math\linear\vec2_zero`](../../docs/core_catalog/bindings/math.lm2#L20458)


<a id="family-v4"></a>
### Four-component vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v` | Input 4-component vectors (`vec4`). Array forms of `normalize` and `clamp` modify the vector in place; `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |

- [`math\linear\perlin_vec4`](../../docs/core_catalog/bindings/math.lm2#L18917)
- [`math\linear\plane_normalize`](../../docs/core_catalog/bindings/math.lm2#L18867)
- [`math\linear\vec4`](../../docs/core_catalog/bindings/math.lm2#L11323) — init vec4 using vec3
- [`math\linear\vec4_abs`](../../docs/core_catalog/bindings/math.lm2#L20905) — absolute value of each vector item
- [`math\linear\vec4_add`](../../docs/core_catalog/bindings/math.lm2#L16347) — add b vector to a vector store result in dest
- [`math\linear\vec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L16352) — add two vectors and add result to sum
- [`math\linear\vec4_adds`](../../docs/core_catalog/bindings/math.lm2#L11519) — add scalar to v vector store result in dest (d = v + vec(s))
- [`math\linear\vec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L16357) — add two vectors and sub result to dest
- [`math\linear\vec4_applesimd`](../../docs/core_catalog/bindings/math.lm2#L20543) — converts vec4 to Apple's simd type simd_float4
- [`math\linear\vec4_broadcast`](../../docs/core_catalog/bindings/math.lm2#L9378) — fill a vector with specified value
- [`math\linear\vec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L10863) — clamp vector's individual members between min and max values
- [`math\linear\vec4_copy`](../../docs/core_catalog/bindings/math.lm2#L20910) — copy all members of [a] to [dest]
- [`math\linear\vec4_copy3`](../../docs/core_catalog/bindings/math.lm2#L16498) — copy first 3 members of [a] to [dest]
- [`math\linear\vec4_cubic`](../../docs/core_catalog/bindings/math.lm2#L9352) — helper to fill vec4 as [S^3, S^2, S, 1]
- [`math\linear\vec4_distance`](../../docs/core_catalog/bindings/math.lm2#L15008) — distance between two vectors
- [`math\linear\vec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L15013) — squared distance between two vectors
- [`math\linear\vec4_div`](../../docs/core_catalog/bindings/math.lm2#L16362) — div vector with another component-wise division: d = a / b
- [`math\linear\vec4_divs`](../../docs/core_catalog/bindings/math.lm2#L11524) — div vec4 vector with scalar: d = v / s
- [`math\linear\vec4_dot`](../../docs/core_catalog/bindings/math.lm2#L15018)
- [`math\linear\vec4_eq`](../../docs/core_catalog/bindings/math.lm2#L10810) — check if vector is equal to value (without epsilon)
- [`math\linear\vec4_eq_all`](../../docs/core_catalog/bindings/math.lm2#L20548) — check if vector members are equal (without epsilon)
- [`math\linear\vec4_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L10815) — check if vector is equal to value (with epsilon)


[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
