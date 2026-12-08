# control_extra:fixkalman — method reference

Pinned source version: `snapshot fda184f12e42`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_8740c90190cacdde"></a>
## `kalman_correct`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `@kalman16_t` | [in] The Kalman Filter structure to correct. |
| `kfm` | `@kalman16_observation_t` | Measurement model containing observed vector z, observation matrix H and measurement-noise covariance R. † |

**LMX result type:** `HOT_NONNULL_void`.

```c
HOT NONNULL void kalman_correct ( kalman16_t * kf , kalman16_observation_t * kfm )
```

Performs the measurement update step.

**Native result:** `HOT NONNULL void`.

**Call shape [`kalman_correct`](../math.lm2#L1750):**

```lm2
math\filter\fixkalman\kalman_correct(input_kf input_kfm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixkalman.c:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-680)

Source: [fixkalman.c:675](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.c#L675) · [fixkalman.h:263](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L263) · [fixkalman.h:268](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L268)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_correct](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L268)


<a id="method-capi_76a11ec9c25b371d"></a>
## `kalman_correct_uc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `@kalman16_uc_t` | [in] The Kalman Filter structure to correct. |
| `kfm` | `@kalman16_observation_t` | Measurement model containing observed vector z, observation matrix H and measurement-noise covariance R. † |

**LMX result type:** `HOT_NONNULL_STATIC_INLINE_void`.

```c
HOT NONNULL STATIC_INLINE void kalman_correct_uc ( kalman16_uc_t * kf , kalman16_observation_t * kfm )
```

Performs the measurement update step.

**Native result:** `HOT NONNULL STATIC_INLINE void`.

**Call shape [`kalman_correct_uc`](../math.lm2#L1791):**

```lm2
math\filter\fixkalman\kalman_correct_uc(input_kf input_kfm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fixkalman.h:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-550)

Source: [fixkalman.h:545](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L545) · [fixkalman.h:550](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L550)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_correct_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L550)


<a id="method-capi_01542b26020b10d1"></a>
## `kalman_cpredict_P_uc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `kalman16_uc_t_ptr_const` | [in] The Kalman Filter structure to predict with. |
| `deltaT` | `fix16_t` | [in] The time differential (seconds) |

**LMX result type:** `HOT_NONNULL_void`.

```c
HOT NONNULL void kalman_cpredict_P_uc ( register kalman16_uc_t * const kf , register fix16_t deltaT )
```

Performs the continuous-time time update / prediction step of only the state covariance matrix with integration.

Performs the time update / prediction step of only the state covariance matrix

**Native result:** `HOT NONNULL void`.

see: kalman_predict_uc
see: kalman_predict_P_tuned_uc

**Call shape [`kalman_cpredict_P_uc`](../math.lm2#L1690):**

```lm2
math\filter\fixkalman\kalman_cpredict_P_uc(input_kf input_deltaT)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixkalman.c:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-552)

Source: [fixkalman.c:546](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.c#L546) · [fixkalman.h:432](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L432) · [fixkalman.h:441](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L441)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_cpredict_P_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L441)


<a id="method-capi_e595a5d704518d8c"></a>
## `kalman_cpredict_uc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `@kalman16_uc_t` | [in] The Kalman Filter structure to predict with. |
| `deltaT` | `fix16_t` | [in] The time differential (seconds)  This call assumes that the input covariance and variables are already set in the filter structure. |

**LMX result type:** `NONNULL_EXTERN_INLINE_KALMAN_void`.

```c
NONNULL EXTERN_INLINE_KALMAN void kalman_cpredict_uc ( kalman16_uc_t * kf , register fix16_t deltaT )
```

Performs the continous-time filter time update / prediction step with integration.

**Native result:** `NONNULL EXTERN_INLINE_KALMAN void`.

see: kalman_predict_x
see: kalman_predict_P

**Call shape [`kalman_cpredict_uc`](../math.lm2#L1764):**

```lm2
math\filter\fixkalman\kalman_cpredict_uc(input_kf input_deltaT)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fixkalman.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-496)

Source: [fixkalman.h:485](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L485) · [fixkalman.h:496](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L496)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_cpredict_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L496)


<a id="method-capi_faeecec4531fbf91"></a>
## `kalman_cpredict_x_uc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `kalman16_uc_t_ptr_const` | [in] The Kalman Filter structure to predict with. |
| `deltaT` | `fix16_t` | [in] The time differential (seconds) |

**LMX result type:** `HOT_NONNULL_void`.

```c
HOT NONNULL void kalman_cpredict_x_uc ( register kalman16_uc_t * const kf , register fix16_t deltaT )
```

Performs the time update / prediction step of only the state vector with integration.

Performs the time update / prediction step of only the state vector

**Native result:** `HOT NONNULL void`.

see: kalman_predict_uc
see: kalman_predict_tuned_uc

**Call shape [`kalman_cpredict_x_uc`](../math.lm2#L1697):**

```lm2
math\filter\fixkalman\kalman_cpredict_x_uc(input_kf input_deltaT)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixkalman.c:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-459)

Source: [fixkalman.c:454](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.c#L454) · [fixkalman.h:411](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L411) · [fixkalman.h:420](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L420)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_cpredict_x_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L420)


<a id="method-capi_803c25066ae04fc5"></a>
## `kalman_filter_initialize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `kalman16_t_ptr_const` | [in] The Kalman Filter structure to initialize |
| `num_states` | `uint_fast8_t` | [in] The number of state variables |
| `num_inputs` | `uint_fast8_t` | [in] The number of input variables |

**LMX result type:** `COLD_NONNULL_void`.

```c
COLD NONNULL void kalman_filter_initialize ( kalman16_t * const kf , uint_fast8_t num_states , uint_fast8_t num_inputs )
```

Initializes the Kalman Filter

**Native result:** `COLD NONNULL void`.

**Call shape [`kalman_filter_initialize`](../math.lm2#L1677):**

```lm2
math\filter\fixkalman\kalman_filter_initialize(input_kf input_num_states input_num_inputs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixkalman.c:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-297)

Source: [fixkalman.h:158](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L158) · [fixkalman.h:165](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L165)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_filter_initialize](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L165)


<a id="method-capi_406ef932083b3559"></a>
## `kalman_filter_initialize_uc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `kalman16_uc_t_ptr_const` | [in] The Kalman Filter structure to initialize |
| `num_states` | `uint_fast8_t` | [in] The number of state variables |

**LMX result type:** `COLD_NONNULL_void`.

```c
COLD NONNULL void kalman_filter_initialize_uc ( kalman16_uc_t * const kf , uint_fast8_t num_states )
```

Initializes the Kalman Filter

**Native result:** `COLD NONNULL void`.

**Call shape [`kalman_filter_initialize_uc`](../math.lm2#L1722):**

```lm2
math\filter\fixkalman\kalman_filter_initialize_uc(input_kf input_num_states)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixkalman.c:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-350)

Source: [fixkalman.h:393](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L393) · [fixkalman.h:399](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L399)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_filter_initialize_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L399)


<a id="method-capi_5cac032959d295bc"></a>
## `kalman_get_input_covariance`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `@kalman16_t` | [in] The Kalman Filter structure |

**LMX result type:** `@LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_input_covariance ( kalman16_t * kf )
```

Gets a pointer to the input covariance matrix P.

**Result:** The input covariance matrix.

**Call shape [`kalman_get_input_covariance`](../math.lm2#L1843):**

```lm2
math\filter\fixkalman\kalman_get_input_covariance(input_kf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fixkalman.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-333)

Source: [fixkalman.h:327](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L327) · [fixkalman.h:333](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L333)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_get_input_covariance](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L333)


<a id="method-capi_0be482e1702e9ed3"></a>
## `kalman_get_input_transition`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `@kalman16_t` | [in] The Kalman Filter structure |

**LMX result type:** `@LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_input_transition ( kalman16_t * kf )
```

Gets a pointer to the input transition matrix B.

**Result:** The input transition matrix B.

**Call shape [`kalman_get_input_transition`](../math.lm2#L1850):**

```lm2
math\filter\fixkalman\kalman_get_input_transition(input_kf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fixkalman.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-322)

Source: [fixkalman.h:316](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L316) · [fixkalman.h:322](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L322)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_get_input_transition](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L322)


<a id="method-capi_dc9d63e9766d5445"></a>
## `kalman_get_input_vector`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `@kalman16_t` | [in] The Kalman Filter structure |

**LMX result type:** `@LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_input_vector ( kalman16_t * kf )
```

Gets a pointer to the input vector u.

**Result:** The input vector u.

**Call shape [`kalman_get_input_vector`](../math.lm2#L1857):**

```lm2
math\filter\fixkalman\kalman_get_input_vector(input_kf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fixkalman.h:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-311)

Source: [fixkalman.h:305](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L305) · [fixkalman.h:311](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L311)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_get_input_vector](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L311)


<a id="method-capi_eb3263a178f10571"></a>
## `kalman_get_observation_process_noise`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kfm` | `@kalman16_observation_t` | [in] The Kalman Filter measurement structure. |

**LMX result type:** `@LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_observation_process_noise ( kalman16_observation_t * kfm )
```

Gets a pointer to the process noise matrix R.

**Result:** The process noise matrix R.

**Call shape [`kalman_get_observation_process_noise`](../math.lm2#L1803):**

```lm2
math\filter\fixkalman\kalman_get_observation_process_noise(input_kfm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fixkalman.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-382)

Source: [fixkalman.h:376](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L376) · [fixkalman.h:382](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L382)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_get_observation_process_noise](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L382)


<a id="method-capi_5db71cdc219d6f46"></a>
## `kalman_get_observation_transformation`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kfm` | `@kalman16_observation_t` | [in] The Kalman Filter measurement structure. |

**LMX result type:** `@RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_observation_transformation ( kalman16_observation_t * kfm )
```

Gets a pointer to the measurement transformation matrix H.

**Result:** The measurement transformation matrix H.

**Call shape [`kalman_get_observation_transformation`](../math.lm2#L1821):**

```lm2
math\filter\fixkalman\kalman_get_observation_transformation(input_kfm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fixkalman.h:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-371)

Source: [fixkalman.h:365](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L365) · [fixkalman.h:371](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L371)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_get_observation_transformation](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L371)


<a id="method-capi_50c7ac983bcc3772"></a>
## `kalman_get_observation_vector`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kfm` | `@kalman16_observation_t` | [in] The Kalman Filter measurement structure. |

**LMX result type:** `@LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_observation_vector ( kalman16_observation_t * kfm )
```

Gets a pointer to the measurement vector z.

**Result:** The measurement vector z.

**Call shape [`kalman_get_observation_vector`](../math.lm2#L1810):**

```lm2
math\filter\fixkalman\kalman_get_observation_vector(input_kfm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fixkalman.h:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-360)

Source: [fixkalman.h:354](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L354) · [fixkalman.h:360](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L360)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_get_observation_vector](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L360)


<a id="method-capi_91cfaad17e702608"></a>
## `kalman_get_state_transition`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `@kalman16_t` | [in] The Kalman Filter structure |

**LMX result type:** `@LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_state_transition ( kalman16_t * kf )
```

Gets a pointer to the state transition matrix A.

**Result:** The state transition matrix A.

**Call shape [`kalman_get_state_transition`](../math.lm2#L1864):**

```lm2
math\filter\fixkalman\kalman_get_state_transition(input_kf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fixkalman.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-289)

Source: [fixkalman.h:283](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L283) · [fixkalman.h:289](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L289)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_get_state_transition](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L289)


<a id="method-capi_9bd284fa14da9058"></a>
## `kalman_get_state_transition_uc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `@kalman16_uc_t` | [in] The Kalman Filter structure |

**LMX result type:** `@LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_state_transition_uc ( kalman16_uc_t * kf )
```

Gets a pointer to the state transition matrix A.

**Result:** The state transition matrix A.

**Call shape [`kalman_get_state_transition_uc`](../math.lm2#L1904):**

```lm2
math\filter\fixkalman\kalman_get_state_transition_uc(input_kf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fixkalman.h:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-573)

Source: [fixkalman.h:567](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L567) · [fixkalman.h:573](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L573)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_get_state_transition_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L573)


<a id="method-capi_a9346de9013bf90a"></a>
## `kalman_get_state_vector`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `@kalman16_t` | [in] The Kalman Filter structure |

**LMX result type:** `@LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_state_vector ( kalman16_t * kf )
```

Gets a pointer to the state vector x.

**Result:** The state vector x.

**Call shape [`kalman_get_state_vector`](../math.lm2#L1871):**

```lm2
math\filter\fixkalman\kalman_get_state_vector(input_kf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fixkalman.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-278)

Source: [fixkalman.h:272](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L272) · [fixkalman.h:278](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L278)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_get_state_vector](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L278)


<a id="method-capi_5a3c64675543ae11"></a>
## `kalman_get_state_vector_uc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `@kalman16_uc_t` | [in] The Kalman Filter structure |

**LMX result type:** `@LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_state_vector_uc ( kalman16_uc_t * kf )
```

Gets a pointer to the state vector x.

**Result:** The state vector x.

**Call shape [`kalman_get_state_vector_uc`](../math.lm2#L1911):**

```lm2
math\filter\fixkalman\kalman_get_state_vector_uc(input_kf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fixkalman.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-562)

Source: [fixkalman.h:556](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L556) · [fixkalman.h:562](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L562)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_get_state_vector_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L562)


<a id="method-capi_d2e869bc22b8ffa1"></a>
## `kalman_get_system_covariance`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `@kalman16_t` | [in] The Kalman Filter structure |

**LMX result type:** `@LEAF_RETURNS_NONNULL_NONNULL_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_system_covariance ( kalman16_t * kf )
```

Gets a pointer to the system covariance matrix P.

**Result:** The system covariance matrix.

**Call shape [`kalman_get_system_covariance`](../math.lm2#L1882):**

```lm2
math\filter\fixkalman\kalman_get_system_covariance(input_kf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fixkalman.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-300)

Source: [fixkalman.h:294](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L294) · [fixkalman.h:300](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L300)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_get_system_covariance](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L300)


<a id="method-capi_479e4bfcdc8e514b"></a>
## `kalman_get_system_covariance_uc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `@kalman16_uc_t` | [in] The Kalman Filter structure |

**LMX result type:** `@LEAF_RETURNS_NONNULL_NONNULL_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_system_covariance_uc ( kalman16_uc_t * kf )
```

Gets a pointer to the system covariance matrix P.

**Result:** The system covariance matrix.

**Call shape [`kalman_get_system_covariance_uc`](../math.lm2#L1922):**

```lm2
math\filter\fixkalman\kalman_get_system_covariance_uc(input_kf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fixkalman.h:584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-584)

Source: [fixkalman.h:578](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L578) · [fixkalman.h:584](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L584)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_get_system_covariance_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L584)


<a id="method-capi_be261444cb0a1ffa"></a>
## `kalman_get_system_process_noise_uc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `@kalman16_uc_t` | [in] The Kalman Filter structure |

**LMX result type:** `@LEAF_RETURNS_NONNULL_NONNULL_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_system_process_noise_uc ( kalman16_uc_t * kf )
```

Gets a pointer to the system process noise vector.

**Result:** The process noise vector.

**Call shape [`kalman_get_system_process_noise_uc`](../math.lm2#L1929):**

```lm2
math\filter\fixkalman\kalman_get_system_process_noise_uc(input_kf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fixkalman.h:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-595)

Source: [fixkalman.h:589](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L589) · [fixkalman.h:595](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L595)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_get_system_process_noise_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L595)


<a id="method-capi_56542ba728e14748"></a>
## `kalman_observation_initialize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kfm` | `kalman16_observation_t_ptr_const` | [in] The Kalman Filter measurement structure to initialize |
| `num_states` | `uint_fast8_t` | [in] The number of states |
| `num_observations` | `uint_fast8_t` | [in] The number of observations |

**LMX result type:** `COLD_LEAF_NONNULL_void`.

```c
COLD LEAF NONNULL void kalman_observation_initialize ( kalman16_observation_t * const kfm , uint_fast8_t num_states , uint_fast8_t num_observations )
```

Sets the measurement vector

**Native result:** `COLD LEAF NONNULL void`.

**Call shape [`kalman_observation_initialize`](../math.lm2#L1649):**

```lm2
math\filter\fixkalman\kalman_observation_initialize(input_kfm input_num_states input_num_observations)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixkalman.c:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-381)

Source: [fixkalman.h:344](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L344) · [fixkalman.h:351](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L351)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_observation_initialize](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L351)


<a id="method-capi_22b5f42230814278"></a>
## `kalman_predict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `@kalman16_t` | [in] The Kalman Filter structure to predict with. |

**LMX result type:** `HOT_NONNULL_EXTERN_INLINE_KALMAN_void`.

```c
HOT NONNULL EXTERN_INLINE_KALMAN void kalman_predict ( kalman16_t * kf )
```

Performs the time update / prediction step.

**Native result:** `HOT NONNULL EXTERN_INLINE_KALMAN void`.

see: kalman_predict_x
see: kalman_predict_P

**Call shape [`kalman_predict`](../math.lm2#L1832):**

```lm2
math\filter\fixkalman\kalman_predict(input_kf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fixkalman.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-212)

Source: [fixkalman.h:201](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L201) · [fixkalman.h:212](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L212)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_predict](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L212)


<a id="method-capi_ec6b25e2fc8d4eb2"></a>
## `kalman_predict_P`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `kalman16_t_ptr_const` | [in] The Kalman Filter structure to predict with. |

**LMX result type:** `HOT_NONNULL_void`.

```c
HOT NONNULL void kalman_predict_P ( register kalman16_t * const kf )
```

Performs the time update / prediction step of only the state covariance matrix

**Native result:** `HOT NONNULL void`.

see: kalman_predict
see: kalman_predict_P_tuned

**Call shape [`kalman_predict_P`](../math.lm2#L1591):**

```lm2
math\filter\fixkalman\kalman_predict_P(input_kf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixkalman.c:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-489)

Source: [fixkalman.h:177](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L177) · [fixkalman.h:185](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L185)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_predict_P](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L185)


<a id="method-capi_d6ec0fc5b0c5f488"></a>
## `kalman_predict_P_tuned`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `kalman16_t_ptr_const` | [in] The Kalman Filter structure to predict with. |
| `lambda` | `fix16_t` | Uncertainty tuning factor in (0, 1]; prediction divides the propagated covariance by lambda squared. † |

**LMX result type:** `HOT_NONNULL_void`.

```c
HOT NONNULL void kalman_predict_P_tuned ( register kalman16_t * const kf , fix16_t lambda )
```

Performs the time update / prediction step of only the state covariance matrix

**Native result:** `HOT NONNULL void`.

see: kalman_predict_tuned
see: kalman_predict_P

**Call shape [`kalman_predict_P_tuned`](../math.lm2#L1662):**

```lm2
math\filter\fixkalman\kalman_predict_P_tuned(input_kf input_lambda)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixkalman.c:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-580)

Source: [fixkalman.c:575](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.c#L575) · [fixkalman.h:189](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L189) · [fixkalman.h:197](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L197)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_predict_P_tuned](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L197)


<a id="method-capi_cdb11c268f1cc102"></a>
## `kalman_predict_P_tuned_uc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `kalman16_uc_t_ptr_const` | [in] The Kalman Filter structure to predict with. |
| `lambda` | `fix16_t` | Uncertainty tuning factor in (0, 1]; prediction divides the propagated covariance by lambda squared. † |

**LMX result type:** `HOT_NONNULL_void`.

```c
HOT NONNULL void kalman_predict_P_tuned_uc ( register kalman16_uc_t * const kf , fix16_t lambda )
```

Performs the time update / prediction step of only the state covariance matrix

**Native result:** `HOT NONNULL void`.

see: kalman_predict_tuned_uc
see: kalman_predict_P_uc

**Call shape [`kalman_predict_P_tuned_uc`](../math.lm2#L1709):**

```lm2
math\filter\fixkalman\kalman_predict_P_tuned_uc(input_kf input_lambda)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixkalman.c:637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-637)

Source: [fixkalman.c:632](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.c#L632) · [fixkalman.h:445](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L445) · [fixkalman.h:453](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L453)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_predict_P_tuned_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L453)


<a id="method-capi_6f6c1cb8184367ef"></a>
## `kalman_predict_P_uc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `kalman16_uc_t_ptr_const` | [in] The Kalman Filter structure to predict with. |

**LMX result type:** `HOT_NONNULL_void`.

```c
HOT NONNULL void kalman_predict_P_uc ( register kalman16_uc_t * const kf )
```

Performs the time update / prediction step of only the state covariance matrix

**Native result:** `HOT NONNULL void`.

see: kalman_predict_uc
see: kalman_predict_P_tuned_uc

**Call shape [`kalman_predict_P_uc`](../math.lm2#L1628):**

```lm2
math\filter\fixkalman\kalman_predict_P_uc(input_kf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixkalman.c:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-529)

Source: [fixkalman.h:422](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L422) · [fixkalman.h:430](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L430)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_predict_P_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L430)


<a id="method-capi_3a8b7361528ed6cb"></a>
## `kalman_predict_tuned`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `@kalman16_t` | [in] The Kalman Filter structure to predict with. |
| `lambda` | `fix16_t` | [in] Lambda factor (`0` < {`lambda`} <= `1`) to forcibly reduce prediction certainty. Smaller values mean larger uncertainty.  This call assumes that the input covariance and variables are already set in the filter structure. |

**LMX result type:** `HOT_NONNULL_EXTERN_INLINE_KALMAN_void`.

```c
HOT NONNULL EXTERN_INLINE_KALMAN void kalman_predict_tuned ( kalman16_t * kf , fix16_t lambda )
```

Performs the time update / prediction step.

**Native result:** `HOT NONNULL EXTERN_INLINE_KALMAN void`.

see: kalman_predict_x
see: kalman_predict_P_tuned

**Call shape [`kalman_predict_tuned`](../math.lm2#L1737):**

```lm2
math\filter\fixkalman\kalman_predict_tuned(input_kf input_lambda)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fixkalman.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-242)

Source: [fixkalman.h:231](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L231) · [fixkalman.h:242](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L242)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_predict_tuned](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L242)


<a id="method-capi_8e2230a35053dee4"></a>
## `kalman_predict_tuned_uc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `@kalman16_uc_t` | [in] The Kalman Filter structure to predict with. |
| `lambda` | `fix16_t` | [in] Lambda factor (`0` < {`lambda`} <= `1`) to forcibly reduce prediction certainty. Smaller values mean larger uncertainty.  This call assumes that the input covariance and variables are already set in the filter structure. |

**LMX result type:** `HOT_NONNULL_EXTERN_INLINE_KALMAN_void`.

```c
HOT NONNULL EXTERN_INLINE_KALMAN void kalman_predict_tuned_uc ( kalman16_uc_t * kf , fix16_t lambda )
```

Performs the time update / prediction step.

**Native result:** `HOT NONNULL EXTERN_INLINE_KALMAN void`.

see: kalman_predict_x
see: kalman_predict_P_tuned

**Call shape [`kalman_predict_tuned_uc`](../math.lm2#L1778):**

```lm2
math\filter\fixkalman\kalman_predict_tuned_uc(input_kf input_lambda)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fixkalman.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-526)

Source: [fixkalman.h:515](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L515) · [fixkalman.h:526](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L526)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_predict_tuned_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L526)


<a id="method-capi_c4ea6901ad8e7cbc"></a>
## `kalman_predict_uc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `@kalman16_uc_t` | [in] The Kalman Filter structure to predict with. |

**LMX result type:** `NONNULL_EXTERN_INLINE_KALMAN_void`.

```c
NONNULL EXTERN_INLINE_KALMAN void kalman_predict_uc ( kalman16_uc_t * kf )
```

Performs the time update / prediction step.

**Native result:** `NONNULL EXTERN_INLINE_KALMAN void`.

see: kalman_predict_x
see: kalman_predict_P

**Call shape [`kalman_predict_uc`](../math.lm2#L1893):**

```lm2
math\filter\fixkalman\kalman_predict_uc(input_kf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fixkalman.h:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-468)

Source: [fixkalman.h:457](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L457) · [fixkalman.h:468](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L468)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_predict_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L468)


<a id="method-capi_1f78aa14d54ea612"></a>
## `kalman_predict_x`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `kalman16_t_ptr_const` | [in] The Kalman Filter structure to predict with. |

**LMX result type:** `HOT_NONNULL_void`.

```c
HOT NONNULL void kalman_predict_x ( register kalman16_t * const kf )
```

Performs the time update / prediction step of only the state vector

**Native result:** `HOT NONNULL void`.

see: kalman_predict
see: kalman_predict_tuned

**Call shape [`kalman_predict_x`](../math.lm2#L1597):**

```lm2
math\filter\fixkalman\kalman_predict_x(input_kf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixkalman.c:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-406)

Source: [fixkalman.h:167](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L167) · [fixkalman.h:175](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L175)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_predict_x](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L175)


<a id="method-capi_9b3683e32df50868"></a>
## `kalman_predict_x_uc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `kalman16_uc_t_ptr_const` | [in] The Kalman Filter structure to predict with. |

**LMX result type:** `HOT_NONNULL_void`.

```c
HOT NONNULL void kalman_predict_x_uc ( register kalman16_uc_t * const kf )
```

Performs the time update / prediction step of only the state vector

**Native result:** `HOT NONNULL void`.

see: kalman_predict_uc
see: kalman_predict_tuned_uc

**Call shape [`kalman_predict_x_uc`](../math.lm2#L1634):**

```lm2
math\filter\fixkalman\kalman_predict_x_uc(input_kf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixkalman.c:439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-439)

Source: [fixkalman.h:401](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L401) · [fixkalman.h:409](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L409)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_predict_x_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L409)
