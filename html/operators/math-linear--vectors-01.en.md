# Vectors — 1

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

- `math\linear\glm_cross`
- `math\linear\glm_dot`
- `math\linear\glm_normalize` — normalize vec3 and store result in same vec
- `math\linear\glm_normalize_to` — normalize vec3 to dest
- `math\linear\glm_perlin_vec3`
- `math\linear\glm_vec3` — init vec3 using vec4
- `math\linear\glm_vec3_abs` — absolute value of each vector item
- `math\linear\glm_vec3_add` — add a vector to b vector store result in dest
- `math\linear\glm_vec3_addadd` — add two vectors and add result to sum
- `math\linear\glm_vec3_adds` — add scalar to v vector store result in dest (d = v + s)
- `math\linear\glm_vec3_addsub` — add two vectors and sub result to dest
- `math\linear\glm_vec3_angle` — angle between two vector
- `math\linear\glm_vec3_applesimd` — converts vec3 to Apple's simd type simd_float3
- `math\linear\glm_vec3_broadcast` — fill a vector with specified value
- `math\linear\glm_vec3_center` — find center point of two vector
- `math\linear\glm_vec3_clamp` — clamp vector's individual members between min and max values
- `math\linear\glm_vec3_copy` — copy all members of [a] to [dest]
- `math\linear\glm_vec3_cross` — cross product of two vector (RH)
- `math\linear\glm_vec3_crossn` — cross product of two vector (RH) and normalize the result
- `math\linear\glm_vec3_distance` — distance between two vectors
- `math\linear\glm_vec3_distance2` — squared distance between two vectors
- `math\linear\glm_vec3_div` — div vector with another component-wise division: d = a / b
- `math\linear\glm_vec3_divs` — div vector with scalar: d = v / s
- `math\linear\glm_vec3_dot`
- `math\linear\glm_vec3_eq` — check if vector is equal to value (without epsilon)
- `math\linear\glm_vec3_eq_all` — check if vector members are equal (without epsilon)
- `math\linear\glm_vec3_eq_eps` — check if vector is equal to value (with epsilon)
- `math\linear\glm_vec3_eqv` — check if vector is equal to another (without epsilon)
- `math\linear\glm_vec3_eqv_eps` — check if vector is equal to another (with epsilon)
- `math\linear\glm_vec3_faceforward` — a vector pointing in the same direction as another
- `math\linear\glm_vec3_fill` — fill a vector with specified value
- `math\linear\glm_vec3_floor` — floor of each vector item
- `math\linear\glm_vec3_fract` — fractional part of each vector item
- `math\linear\glm_vec3_hadd` — vector reduction by summation
- `math\linear\glm_vec3_isinf` — check if one of items is INFINITY you should only use this in DEBUG mode or very critical asserts
- `math\linear\glm_vec3_isnan` — check if one of items is NaN (not a number) you should only use this in DEBUG mode or very critical asserts
- `math\linear\glm_vec3_isvalid` — check if all items are valid number you should only use this in DEBUG mode or very critical asserts
- `math\linear\glm_vec3_lerp` — linear interpolation between two vectors
- `math\linear\glm_vec3_lerpc` — linear interpolation between two vectors (clamped)
- `math\linear\glm_vec3_make` — Create three dimensional vector from pointer
- `math\linear\glm_vec3_max` — max value of vector
- `math\linear\glm_vec3_maxadd` — add max of two vectors to result/dest
- `math\linear\glm_vec3_maxsub` — sub max of two vectors to result/dest
- `math\linear\glm_vec3_maxv` — max values of vectors
- `math\linear\glm_vec3_min` — min value of vector
- `math\linear\glm_vec3_minadd` — add min of two vectors to result/dest
- `math\linear\glm_vec3_minsub` — sub min of two vectors to result/dest
- `math\linear\glm_vec3_minv` — min values of vectors
- `math\linear\glm_vec3_mix` — linear interpolation between two vectors
- `math\linear\glm_vec3_mixc` — linear interpolation between two vectors (clamped)
- `math\linear\glm_vec3_mods` — mod of each vector item, result is written to dest (dest = v % s)
- `math\linear\glm_vec3_mul` — multiply two vectors (component-wise multiplication)
- `math\linear\glm_vec3_muladd` — mul two vectors and add result to dest
- `math\linear\glm_vec3_muladds` — mul vector with scalar and add result to sum
- `math\linear\glm_vec3_mulsub` — mul two vectors and sub result to dest
- `math\linear\glm_vec3_mulsubs` — mul vector with scalar and sub result to dest
- `math\linear\glm_vec3_negate`
- `math\linear\glm_vec3_negate_to` — negate vector components and store result in dest
- `math\linear\glm_vec3_norm` — euclidean norm (magnitude), also called L2 norm this will give magnitude of vector in euclidean space
- `math\linear\glm_vec3_norm2` — norm * norm (magnitude) of vec
- `math\linear\glm_vec3_norm_inf` — infinity norm of vec3 Also known as Maximum norm.
- `math\linear\glm_vec3_norm_one` — L1 norm of vec3 Also known as Manhattan Distance or Taxicab norm.
- `math\linear\glm_vec3_normalize` — normalize vec3 and store result in same vec
- `math\linear\glm_vec3_normalize_to` — normalize vec3 to dest
- `math\linear\glm_vec3_one`
- `math\linear\glm_vec3_ortho` — possible orthogonal/perpendicular vector
- `math\linear\glm_vec3_print`
- `math\linear\glm_vec3_proj` — project a vector onto b vector
- `math\linear\glm_vec3_reflect` — reflection vector using an incident ray and a surface normal
- `math\linear\glm_vec3_refract` — computes refraction vector for an incident vector and a surface normal.
- `math\linear\glm_vec3_rotate` — rotate vec3 around axis by angle using Rodrigues' rotation formula
- `math\linear\glm_vec3_rotate_m3` — apply rotation matrix to vector
- `math\linear\glm_vec3_rotate_m4` — apply rotation matrix to vector
- `math\linear\glm_vec3_scale` — multiply/scale vec3 vector with scalar: result = v * s
- `math\linear\glm_vec3_scale_as` — make vec3 vector scale as specified: result = unit(v) * s
- `math\linear\glm_vec3_sign` — get sign of 32 bit float as +1, -1, 0
- `math\linear\glm_vec3_smoothinterp` — smooth Hermite interpolation between two vectors
- `math\linear\glm_vec3_smoothinterpc` — smooth Hermite interpolation between two vectors (clamped)
- `math\linear\glm_vec3_smoothstep` — threshold function with a smooth transition
- `math\linear\glm_vec3_smoothstep_uni` — threshold function with a smooth transition (unidimensional)
- `math\linear\glm_vec3_sqrt` — square root of each vector item
- `math\linear\glm_vec3_step`
- `math\linear\glm_vec3_stepr` — threshold a value with *vector* as the threshold condition is: (x < edge[i]) ? 0.0 : 1.0
- `math\linear\glm_vec3_steps` — threshold each vector item with scalar condition is: (x[i] < edge) ? 0.0 : 1.0
- `math\linear\glm_vec3_sub` — subtract b vector from a vector store result in dest
- `math\linear\glm_vec3_subadd` — sub two vectors and add result to dest
- `math\linear\glm_vec3_subs` — subtract scalar from v vector store result in dest (d = v - s)
- `math\linear\glm_vec3_subsub` — sub two vectors and sub result to dest
- `math\linear\glm_vec3_swap`
- `math\linear\glm_vec3_swizzle`
- `math\linear\glm_vec3_zero`


<a id="family-iv2"></a>
### Two-component integer vectors

- `math\linear\glm_ivec2` — init ivec2 using vec3 or vec4
- `math\linear\glm_ivec2_abs` — absolute value of v
- `math\linear\glm_ivec2_add` — add vector [a] to vector [b] and store result in [dest]
- `math\linear\glm_ivec2_addadd` — add vector [a] with vector [b] and add result to vector [dest]
- `math\linear\glm_ivec2_addadds` — add scalar [s] onto vector [a] and add result to vector [dest]
- `math\linear\glm_ivec2_adds` — add scalar s to vector [v] and store result in [dest]
- `math\linear\glm_ivec2_addsub` — add vector [a] to vector [b] and subtract the result from [dest]
- `math\linear\glm_ivec2_addsubs` — add scalar [s] to vector [a] and subtract the result from [dest]
- `math\linear\glm_ivec2_clamp` — clamp each member of [v] between minVal and maxVal (inclusive)
- `math\linear\glm_ivec2_copy` — copy all members of [a] to [dest]
- `math\linear\glm_ivec2_cross`
- `math\linear\glm_ivec2_distance` — distance between two vectors
- `math\linear\glm_ivec2_distance2` — squared distance between two vectors
- `math\linear\glm_ivec2_div` — div vector with another component-wise division: d = a / b
- `math\linear\glm_ivec2_divs` — div vector with scalar: d = v / s
- `math\linear\glm_ivec2_dot`
- `math\linear\glm_ivec2_eq` — check if vector is equal to value
- `math\linear\glm_ivec2_eqv` — check if vector is equal to another
- `math\linear\glm_ivec2_fill` — fill a vector with specified value
- `math\linear\glm_ivec2_maxadd` — add maximum of vector [a] and vector [b] to vector [dest]
- `math\linear\glm_ivec2_maxsub` — subtract maximum of vector [a] and vector [b] from vector [dest]
- `math\linear\glm_ivec2_maxv` — set each member of dest to greater of vector a and b
- `math\linear\glm_ivec2_minadd` — add minimum of vector [a] and vector [b] to vector [dest]
- `math\linear\glm_ivec2_minsub` — subtract minimum of vector [a] and vector [b] from vector [dest]
- `math\linear\glm_ivec2_minv` — set each member of dest to lesser of vector a and b
- `math\linear\glm_ivec2_mod` — mod vector with another component-wise modulo: d = a % b
- `math\linear\glm_ivec2_mul` — multiply vector [a] with vector [b] and store result in [dest]
- `math\linear\glm_ivec2_muladd` — multiply vector [a] with vector [b] and add result to [dest]
- `math\linear\glm_ivec2_muladds` — multiply vector [a] with scalar [s] and add result to [dest]
- `math\linear\glm_ivec2_mulsub` — multiply vector [a] and vector [b] and subtract the result from [dest]
- `math\linear\glm_ivec2_mulsubs` — multiply vector [a] with scalar [s] and subtract the result from [dest]
- `math\linear\glm_ivec2_one` — set all members of [v] to one
- `math\linear\glm_ivec2_print`
- `math\linear\glm_ivec2_scale` — multiply vector [a] with scalar s and store result in [dest]
- `math\linear\glm_ivec2_sub` — subtract vector [b] from vector [a] and store result in [dest]
- `math\linear\glm_ivec2_subadd` — subtract vector [a] from vector [b] and add result to [dest]
- `math\linear\glm_ivec2_subadds` — subtract scalar [s] from vector [a] and add result to [dest]
- `math\linear\glm_ivec2_subs` — subtract scalar s from vector [v] and store result in [dest]
- `math\linear\glm_ivec2_subsub` — subtract vector [a] from vector [b] and subtract result from [dest]
- `math\linear\glm_ivec2_subsubs` — subtract scalar [s] from vector [a] and subtract result from [dest]
- `math\linear\glm_ivec2_zero` — set all members of [v] to zero


<a id="family-iv3"></a>
### Three-component integer vectors

- `math\linear\glm_ivec3` — init ivec3 using ivec4
- `math\linear\glm_ivec3_abs` — absolute value of v
- `math\linear\glm_ivec3_add` — add vector [a] to vector [b] and store result in [dest]
- `math\linear\glm_ivec3_addadd` — add vector [a] with vector [b] and add result to vector [dest]
- `math\linear\glm_ivec3_addadds` — add scalar [s] onto vector [a] and add result to vector [dest]
- `math\linear\glm_ivec3_adds` — add scalar s to vector [v] and store result in [dest]
- `math\linear\glm_ivec3_addsub` — add vector [a] to vector [b] and subtract the result from [dest]
- `math\linear\glm_ivec3_addsubs` — add scalar [s] to vector [a] and subtract the result from [dest]
- `math\linear\glm_ivec3_clamp` — clamp each member of [v] between minVal and maxVal (inclusive)
- `math\linear\glm_ivec3_copy` — copy all members of [a] to [dest]
- `math\linear\glm_ivec3_distance` — distance between two vectors
- `math\linear\glm_ivec3_distance2` — squared distance between two vectors
- `math\linear\glm_ivec3_div` — div vector with another component-wise division: d = a / b
- `math\linear\glm_ivec3_divs` — div vector with scalar: d = v / s
- `math\linear\glm_ivec3_dot`
- `math\linear\glm_ivec3_eq` — check if vector is equal to value
- `math\linear\glm_ivec3_eqv` — check if vector is equal to another
- `math\linear\glm_ivec3_fill` — fill a vector with specified value
- `math\linear\glm_ivec3_maxadd` — add maximum of vector [a] and vector [b] to vector [dest]
- `math\linear\glm_ivec3_maxsub` — subtract maximum of vector [a] and vector [b] from vector [dest]
- `math\linear\glm_ivec3_maxv` — set each member of dest to greater of vector a and b
- `math\linear\glm_ivec3_minadd` — add minimum of vector [a] and vector [b] to vector [dest]
- `math\linear\glm_ivec3_minsub` — subtract minimum of vector [a] and vector [b] from vector [dest]
- `math\linear\glm_ivec3_minv` — set each member of dest to lesser of vector a and b
- `math\linear\glm_ivec3_mod` — Element-wise modulo operation on ivec3 vectors: dest = a % b
- `math\linear\glm_ivec3_mul` — multiply vector [a] with vector [b] and store result in [dest]
- `math\linear\glm_ivec3_muladd` — multiply vector [a] with vector [b] and add result to [dest]
- `math\linear\glm_ivec3_muladds` — multiply vector [a] with scalar [s] and add result to [dest]
- `math\linear\glm_ivec3_mulsub` — multiply vector [a] and vector [b] and subtract the result from [dest]
- `math\linear\glm_ivec3_mulsubs` — multiply vector [a] with scalar [s] and subtract the result from [dest]
- `math\linear\glm_ivec3_norm` — euclidean norm (magnitude), also called L2 norm this will give magnitude of vector in euclidean space
- `math\linear\glm_ivec3_norm2` — norm * norm (magnitude) of vec
- `math\linear\glm_ivec3_one` — set all members of [v] to one
- `math\linear\glm_ivec3_print`
- `math\linear\glm_ivec3_scale` — multiply vector [a] with scalar s and store result in [dest]
- `math\linear\glm_ivec3_sub` — subtract vector [b] from vector [a] and store result in [dest]
- `math\linear\glm_ivec3_subadd` — subtract vector [a] from vector [b] and add result to [dest]
- `math\linear\glm_ivec3_subadds` — subtract scalar [s] from vector [a] and add result to [dest]
- `math\linear\glm_ivec3_subs` — subtract scalar s from vector [v] and store result in [dest]
- `math\linear\glm_ivec3_subsub` — subtract vector [a] from vector [b] and subtract result from [dest]
- `math\linear\glm_ivec3_subsubs` — subtract scalar [s] from vector [a] and subtract result from [dest]
- `math\linear\glm_ivec3_zero` — set all members of [v] to zero


<a id="family-iv4"></a>
### Four-component integer vectors

- `math\linear\glm_ivec4` — init ivec4 using ivec3
- `math\linear\glm_ivec4_abs` — absolute value of v
- `math\linear\glm_ivec4_add` — add vector [a] to vector [b] and store result in [dest]
- `math\linear\glm_ivec4_addadd` — add vector [a] with vector [b] and add result to vector [dest]
- `math\linear\glm_ivec4_addadds` — add scalar [s] onto vector [a] and add result to vector [dest]
- `math\linear\glm_ivec4_adds` — add scalar s to vector [v] and store result in [dest]
- `math\linear\glm_ivec4_addsub` — add vector [a] to vector [b] and subtract the result from [dest]
- `math\linear\glm_ivec4_addsubs` — add scalar [s] to vector [a] and subtract the result from [dest]
- `math\linear\glm_ivec4_clamp` — clamp each member of [v] between minVal and maxVal (inclusive)
- `math\linear\glm_ivec4_copy` — copy all members of [a] to [dest]
- `math\linear\glm_ivec4_distance` — distance between two vectors
- `math\linear\glm_ivec4_distance2` — squared distance between two vectors
- `math\linear\glm_ivec4_maxadd` — add maximum of vector [a] and vector [b] to vector [dest]
- `math\linear\glm_ivec4_maxsub` — subtract maximum of vector [a] and vector [b] from vector [dest]
- `math\linear\glm_ivec4_maxv` — set each member of dest to greater of vector a and b
- `math\linear\glm_ivec4_minadd` — add minimum of vector [a] and vector [b] to vector [dest]
- `math\linear\glm_ivec4_minsub` — subtract minimum of vector [a] and vector [b] from vector [dest]
- `math\linear\glm_ivec4_minv` — set each member of dest to lesser of vector a and b
- `math\linear\glm_ivec4_mul` — multiply vector [a] with vector [b] and store result in [dest]
- `math\linear\glm_ivec4_muladd` — multiply vector [a] with vector [b] and add result to [dest]
- `math\linear\glm_ivec4_muladds` — multiply vector [a] with scalar [s] and add result to [dest]
- `math\linear\glm_ivec4_mulsub` — multiply vector [a] and vector [b] and subtract the result from [dest]
- `math\linear\glm_ivec4_mulsubs` — multiply vector [a] with scalar [s] and subtract the result from [dest]
- `math\linear\glm_ivec4_one` — set all members of [v] to one
- `math\linear\glm_ivec4_print`
- `math\linear\glm_ivec4_scale` — multiply vector [a] with scalar s and store result in [dest]
- `math\linear\glm_ivec4_sub` — subtract vector [b] from vector [a] and store result in [dest]
- `math\linear\glm_ivec4_subadd` — subtract vector [a] from vector [b] and add result to [dest]
- `math\linear\glm_ivec4_subadds` — subtract scalar [s] from vector [a] and add result to [dest]
- `math\linear\glm_ivec4_subs` — subtract scalar s from vector [v] and store result in [dest]
- `math\linear\glm_ivec4_subsub` — subtract vector [a] from vector [b] and subtract result from [dest]
- `math\linear\glm_ivec4_subsubs` — subtract scalar [s] from vector [a] and subtract result from [dest]
- `math\linear\glm_ivec4_zero` — set all members of [v] to zero


<a id="family-v2"></a>
### Two-component vectors

- `math\linear\glm_perlin_vec2`
- `math\linear\glm_vec2` — init vec2 using another vector
- `math\linear\glm_vec2_abs` — absolute value of v
- `math\linear\glm_vec2_add` — add a vector to b vector store result in dest
- `math\linear\glm_vec2_addadd` — add two vectors and add result to sum
- `math\linear\glm_vec2_adds` — add scalar to v vector store result in dest (d = v + s)
- `math\linear\glm_vec2_addsub` — add two vectors and sub result to dest
- `math\linear\glm_vec2_center` — find center point of two vector
- `math\linear\glm_vec2_clamp` — clamp vector's individual members between min and max values
- `math\linear\glm_vec2_complex_conjugate` — treat the vector as a complex number and conjugate it as such.
- `math\linear\glm_vec2_complex_div` — treat vectors as complex numbers and divide them as such.
- `math\linear\glm_vec2_complex_mul` — treat vectors as complex numbers and multiply them as such.
- `math\linear\glm_vec2_copy` — copy all members of [a] to [dest]
- `math\linear\glm_vec2_cross`
- `math\linear\glm_vec2_distance` — distance between two vectors
- `math\linear\glm_vec2_distance2` — squared distance between two vectors
- `math\linear\glm_vec2_div` — div vector with another component-wise division: d = a / b
- `math\linear\glm_vec2_divs` — div vector with scalar: d = v / s
- `math\linear\glm_vec2_dot`
- `math\linear\glm_vec2_eq` — check if vector is equal to value (without epsilon)
- `math\linear\glm_vec2_eq_all` — check if vector members are equal (without epsilon)
- `math\linear\glm_vec2_eq_eps` — check if vector is equal to value (with epsilon)
- `math\linear\glm_vec2_eqv` — check if vector is equal to another (without epsilon)
- `math\linear\glm_vec2_eqv_eps` — check if vector is equal to another (with epsilon)
- `math\linear\glm_vec2_fill` — fill a vector with specified value
- `math\linear\glm_vec2_floor` — floor of each vector item
- `math\linear\glm_vec2_fract` — fractional part of each vector item
- `math\linear\glm_vec2_isinf` — check if one of items is INFINITY you should only use this in DEBUG mode or very critical asserts
- `math\linear\glm_vec2_isnan` — check if one of items is NaN (not a number) you should only use this in DEBUG mode or very critical asserts
- `math\linear\glm_vec2_isvalid` — check if all items are valid number you should only use this in DEBUG mode or very critical asserts
- `math\linear\glm_vec2_lerp` — linear interpolation between two vector
- `math\linear\glm_vec2_make` — Create two dimensional vector from pointer
- `math\linear\glm_vec2_max` — max value of vector
- `math\linear\glm_vec2_maxadd` — add max of two vectors to result/dest
- `math\linear\glm_vec2_maxsub` — sub max of two vectors to result/dest
- `math\linear\glm_vec2_maxv` — max values of vectors
- `math\linear\glm_vec2_min` — min value of vector
- `math\linear\glm_vec2_minadd` — add min of two vectors to result/dest
- `math\linear\glm_vec2_minsub` — sub min of two vectors to result/dest
- `math\linear\glm_vec2_minv` — min values of vectors
- `math\linear\glm_vec2_mods` — mod of each vector item, result is written to dest (dest = v % s)
- `math\linear\glm_vec2_mul` — multiply two vectors (component-wise multiplication)
- `math\linear\glm_vec2_muladd` — mul two vectors and add result to dest
- `math\linear\glm_vec2_muladds` — mul vector with scalar and add result to sum
- `math\linear\glm_vec2_mulsub` — mul two vectors and sub result to dest
- `math\linear\glm_vec2_mulsubs` — mul vector with scalar and sub result to sum
- `math\linear\glm_vec2_negate`
- `math\linear\glm_vec2_negate_to` — negate vector components and store result in dest
- `math\linear\glm_vec2_norm` — norm (magnitude) of vec2
- `math\linear\glm_vec2_norm2` — norm * norm (magnitude) of vec
- `math\linear\glm_vec2_normalize` — normalize vector and store result in same vec
- `math\linear\glm_vec2_normalize_to` — normalize vector to dest
- `math\linear\glm_vec2_one`
- `math\linear\glm_vec2_print`
- `math\linear\glm_vec2_reflect` — reflection vector using an incident ray and a surface normal
- `math\linear\glm_vec2_refract` — computes refraction vector for an incident vector and a surface normal.
- `math\linear\glm_vec2_rotate` — rotate vec2 around origin by angle (CCW: counterclockwise)
- `math\linear\glm_vec2_scale` — multiply/scale vector with scalar: result = v * s
- `math\linear\glm_vec2_scale_as` — scale as vector specified: result = unit(v) * s
- `math\linear\glm_vec2_sign` — get sign of 32 bit float as +1, -1, 0
- `math\linear\glm_vec2_sqrt` — square root of each vector item
- `math\linear\glm_vec2_step`
- `math\linear\glm_vec2_stepr` — threshold a value with *vector* as the threshold condition is: (x < edge[i]) ? 0.0 : 1.0
- `math\linear\glm_vec2_steps` — threshold each vector item with scalar condition is: (x[i] < edge) ? 0.0 : 1.0
- `math\linear\glm_vec2_sub` — subtract b vector from a vector store result in dest
- `math\linear\glm_vec2_subadd` — sub two vectors and add result to dest
- `math\linear\glm_vec2_subs` — subtract scalar from v vector store result in dest (d = v - s)
- `math\linear\glm_vec2_subsub` — sub two vectors and sub result to dest
- `math\linear\glm_vec2_swap`
- `math\linear\glm_vec2_swizzle`
- `math\linear\glm_vec2_zero`


<a id="family-v4"></a>
### Four-component vectors

- `math\linear\glm_perlin_vec4`
- `math\linear\glm_plane_normalize`
- `math\linear\glm_vec4` — init vec4 using vec3
- `math\linear\glm_vec4_abs` — absolute value of each vector item
- `math\linear\glm_vec4_add` — add b vector to a vector store result in dest
- `math\linear\glm_vec4_addadd` — add two vectors and add result to sum
- `math\linear\glm_vec4_adds` — add scalar to v vector store result in dest (d = v + vec(s))
- `math\linear\glm_vec4_addsub` — add two vectors and sub result to dest
- `math\linear\glm_vec4_applesimd` — converts vec4 to Apple's simd type simd_float4
- `math\linear\glm_vec4_broadcast` — fill a vector with specified value
- `math\linear\glm_vec4_clamp` — clamp vector's individual members between min and max values
- `math\linear\glm_vec4_copy` — copy all members of [a] to [dest]
- `math\linear\glm_vec4_copy3` — copy first 3 members of [a] to [dest]
- `math\linear\glm_vec4_cubic` — helper to fill vec4 as [S^3, S^2, S, 1]
- `math\linear\glm_vec4_distance` — distance between two vectors
- `math\linear\glm_vec4_distance2` — squared distance between two vectors
- `math\linear\glm_vec4_div` — div vector with another component-wise division: d = a / b
- `math\linear\glm_vec4_divs` — div vec4 vector with scalar: d = v / s
- `math\linear\glm_vec4_dot`
- `math\linear\glm_vec4_eq` — check if vector is equal to value (without epsilon)
- `math\linear\glm_vec4_eq_all` — check if vector members are equal (without epsilon)
- `math\linear\glm_vec4_eq_eps` — check if vector is equal to value (with epsilon)


[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
