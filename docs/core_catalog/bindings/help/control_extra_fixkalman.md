# control_extra:fixkalman — method reference

Pinned source version: `snapshot fda184f12e42`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_8740c90190cacdde"></a>
## `kalman_correct`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `kf` | `kalman16_t *` | [in] The Kalman Filter structure to correct. |
| `kfm` | `kalman16_observation_t *` | Parameter of the source C declaration. |

```c
HOT NONNULL void kalman_correct ( kalman16_t * kf , kalman16_observation_t * kfm )
```

Performs the measurement update step.

**Native result:** `HOT NONNULL void`.

**Call shape:**

```lm2
math\filter\fixkalman\kalman_correct(kf := input_kf; kfm := input_kfm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fixkalman.c:675](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.c#L675) · [fixkalman.h:263](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L263) · [fixkalman.h:268](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L268)


<a id="method-capi_76a11ec9c25b371d"></a>
## `kalman_correct_uc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `kf` | `kalman16_uc_t *` | [in] The Kalman Filter structure to correct. |
| `kfm` | `kalman16_observation_t *` | Parameter of the source C declaration. |

```c
HOT NONNULL STATIC_INLINE void kalman_correct_uc ( kalman16_uc_t * kf , kalman16_observation_t * kfm )
```

Performs the measurement update step.

**Native result:** `HOT NONNULL STATIC_INLINE void`.

**Call shape:**

```lm2
math\filter\fixkalman\kalman_correct_uc(kf := input_kf; kfm := input_kfm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fixkalman.h:545](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L545) · [fixkalman.h:550](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L550)


<a id="method-capi_01542b26020b10d1"></a>
## `kalman_cpredict_P_uc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `kf` | `register kalman16_uc_t * const` | [in] The Kalman Filter structure to predict with. |
| `deltaT` | `register fix16_t` | [in] The time differential (seconds) |

```c
HOT NONNULL void kalman_cpredict_P_uc ( register kalman16_uc_t * const kf , register fix16_t deltaT )
```

Performs the continuous-time time update / prediction step of only the state covariance matrix with integration.

Performs the time update / prediction step of only the state covariance matrix

**Native result:** `HOT NONNULL void`.

see: kalman_predict_uc
see: kalman_predict_P_tuned_uc

**Call shape:**

```lm2
math\filter\fixkalman\kalman_cpredict_P_uc(kf := input_kf; deltaT := input_deltaT)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fixkalman.c:546](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.c#L546) · [fixkalman.h:432](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L432) · [fixkalman.h:441](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L441)


<a id="method-capi_e595a5d704518d8c"></a>
## `kalman_cpredict_uc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `kf` | `kalman16_uc_t *` | [in] The Kalman Filter structure to predict with. |
| `deltaT` | `register fix16_t` | [in] The time differential (seconds)  This call assumes that the input covariance and variables are already set in the filter structure. |

```c
NONNULL EXTERN_INLINE_KALMAN void kalman_cpredict_uc ( kalman16_uc_t * kf , register fix16_t deltaT )
```

Performs the continous-time filter time update / prediction step with integration.

**Native result:** `NONNULL EXTERN_INLINE_KALMAN void`.

see: kalman_predict_x
see: kalman_predict_P

**Call shape:**

```lm2
math\filter\fixkalman\kalman_cpredict_uc(kf := input_kf; deltaT := input_deltaT)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fixkalman.h:485](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L485) · [fixkalman.h:496](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L496)


<a id="method-capi_faeecec4531fbf91"></a>
## `kalman_cpredict_x_uc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `kf` | `register kalman16_uc_t * const` | [in] The Kalman Filter structure to predict with. |
| `deltaT` | `register fix16_t` | [in] The time differential (seconds) |

```c
HOT NONNULL void kalman_cpredict_x_uc ( register kalman16_uc_t * const kf , register fix16_t deltaT )
```

Performs the time update / prediction step of only the state vector with integration.

Performs the time update / prediction step of only the state vector

**Native result:** `HOT NONNULL void`.

see: kalman_predict_uc
see: kalman_predict_tuned_uc

**Call shape:**

```lm2
math\filter\fixkalman\kalman_cpredict_x_uc(kf := input_kf; deltaT := input_deltaT)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fixkalman.c:454](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.c#L454) · [fixkalman.h:411](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L411) · [fixkalman.h:420](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L420)


<a id="method-capi_803c25066ae04fc5"></a>
## `kalman_filter_initialize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `kf` | `kalman16_t * const` | [in] The Kalman Filter structure to initialize |
| `num_states` | `uint_fast8_t` | [in] The number of state variables |
| `num_inputs` | `uint_fast8_t` | [in] The number of input variables |

```c
COLD NONNULL void kalman_filter_initialize ( kalman16_t * const kf , uint_fast8_t num_states , uint_fast8_t num_inputs )
```

Initializes the Kalman Filter

**Native result:** `COLD NONNULL void`.

**Call shape:**

```lm2
math\filter\fixkalman\kalman_filter_initialize(kf := input_kf; num_states := input_num_states; num_inputs := input_num_inputs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fixkalman.h:158](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L158) · [fixkalman.h:165](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L165)


<a id="method-capi_406ef932083b3559"></a>
## `kalman_filter_initialize_uc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `kf` | `kalman16_uc_t * const` | [in] The Kalman Filter structure to initialize |
| `num_states` | `uint_fast8_t` | [in] The number of state variables |

```c
COLD NONNULL void kalman_filter_initialize_uc ( kalman16_uc_t * const kf , uint_fast8_t num_states )
```

Initializes the Kalman Filter

**Native result:** `COLD NONNULL void`.

**Call shape:**

```lm2
math\filter\fixkalman\kalman_filter_initialize_uc(kf := input_kf; num_states := input_num_states)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fixkalman.h:393](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L393) · [fixkalman.h:399](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L399)


<a id="method-capi_5cac032959d295bc"></a>
## `kalman_get_input_covariance`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `kf` | `kalman16_t *` | [in] The Kalman Filter structure |

```c
LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_input_covariance ( kalman16_t * kf )
```

Gets a pointer to the input covariance matrix P.

**Result:** The input covariance matrix.

**Call shape:**

```lm2
math\filter\fixkalman\kalman_get_input_covariance(kf := input_kf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fixkalman.h:327](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L327) · [fixkalman.h:333](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L333)


<a id="method-capi_0be482e1702e9ed3"></a>
## `kalman_get_input_transition`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `kf` | `kalman16_t *` | [in] The Kalman Filter structure |

```c
LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_input_transition ( kalman16_t * kf )
```

Gets a pointer to the input transition matrix B.

**Result:** The input transition matrix B.

**Call shape:**

```lm2
math\filter\fixkalman\kalman_get_input_transition(kf := input_kf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fixkalman.h:316](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L316) · [fixkalman.h:322](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L322)


<a id="method-capi_dc9d63e9766d5445"></a>
## `kalman_get_input_vector`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `kf` | `kalman16_t *` | [in] The Kalman Filter structure |

```c
LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_input_vector ( kalman16_t * kf )
```

Gets a pointer to the input vector u.

**Result:** The input vector u.

**Call shape:**

```lm2
math\filter\fixkalman\kalman_get_input_vector(kf := input_kf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fixkalman.h:305](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L305) · [fixkalman.h:311](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L311)


<a id="method-capi_eb3263a178f10571"></a>
## `kalman_get_observation_process_noise`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `kfm` | `kalman16_observation_t *` | [in] The Kalman Filter measurement structure. |

```c
LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_observation_process_noise ( kalman16_observation_t * kfm )
```

Gets a pointer to the process noise matrix R.

**Result:** The process noise matrix R.

**Call shape:**

```lm2
math\filter\fixkalman\kalman_get_observation_process_noise(kfm := input_kfm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fixkalman.h:376](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L376) · [fixkalman.h:382](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L382)


<a id="method-capi_5db71cdc219d6f46"></a>
## `kalman_get_observation_transformation`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `kfm` | `kalman16_observation_t *` | [in] The Kalman Filter measurement structure. |

```c
RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_observation_transformation ( kalman16_observation_t * kfm )
```

Gets a pointer to the measurement transformation matrix H.

**Result:** The measurement transformation matrix H.

**Call shape:**

```lm2
math\filter\fixkalman\kalman_get_observation_transformation(kfm := input_kfm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fixkalman.h:365](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L365) · [fixkalman.h:371](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L371)


<a id="method-capi_50c7ac983bcc3772"></a>
## `kalman_get_observation_vector`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `kfm` | `kalman16_observation_t *` | [in] The Kalman Filter measurement structure. |

```c
LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_observation_vector ( kalman16_observation_t * kfm )
```

Gets a pointer to the measurement vector z.

**Result:** The measurement vector z.

**Call shape:**

```lm2
math\filter\fixkalman\kalman_get_observation_vector(kfm := input_kfm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fixkalman.h:354](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L354) · [fixkalman.h:360](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L360)


<a id="method-capi_91cfaad17e702608"></a>
## `kalman_get_state_transition`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `kf` | `kalman16_t *` | [in] The Kalman Filter structure |

```c
LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_state_transition ( kalman16_t * kf )
```

Gets a pointer to the state transition matrix A.

**Result:** The state transition matrix A.

**Call shape:**

```lm2
math\filter\fixkalman\kalman_get_state_transition(kf := input_kf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fixkalman.h:283](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L283) · [fixkalman.h:289](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L289)


<a id="method-capi_9bd284fa14da9058"></a>
## `kalman_get_state_transition_uc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `kf` | `kalman16_uc_t *` | [in] The Kalman Filter structure |

```c
LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_state_transition_uc ( kalman16_uc_t * kf )
```

Gets a pointer to the state transition matrix A.

**Result:** The state transition matrix A.

**Call shape:**

```lm2
math\filter\fixkalman\kalman_get_state_transition_uc(kf := input_kf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fixkalman.h:567](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L567) · [fixkalman.h:573](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L573)


<a id="method-capi_a9346de9013bf90a"></a>
## `kalman_get_state_vector`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `kf` | `kalman16_t *` | [in] The Kalman Filter structure |

```c
LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_state_vector ( kalman16_t * kf )
```

Gets a pointer to the state vector x.

**Result:** The state vector x.

**Call shape:**

```lm2
math\filter\fixkalman\kalman_get_state_vector(kf := input_kf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fixkalman.h:272](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L272) · [fixkalman.h:278](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L278)


<a id="method-capi_5a3c64675543ae11"></a>
## `kalman_get_state_vector_uc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `kf` | `kalman16_uc_t *` | [in] The Kalman Filter structure |

```c
LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_state_vector_uc ( kalman16_uc_t * kf )
```

Gets a pointer to the state vector x.

**Result:** The state vector x.

**Call shape:**

```lm2
math\filter\fixkalman\kalman_get_state_vector_uc(kf := input_kf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fixkalman.h:556](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L556) · [fixkalman.h:562](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L562)


<a id="method-capi_d2e869bc22b8ffa1"></a>
## `kalman_get_system_covariance`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `kf` | `kalman16_t *` | [in] The Kalman Filter structure |

```c
LEAF RETURNS_NONNULL NONNULL PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_system_covariance ( kalman16_t * kf )
```

Gets a pointer to the system covariance matrix P.

**Result:** The system covariance matrix.

**Call shape:**

```lm2
math\filter\fixkalman\kalman_get_system_covariance(kf := input_kf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fixkalman.h:294](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L294) · [fixkalman.h:300](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L300)


<a id="method-capi_479e4bfcdc8e514b"></a>
## `kalman_get_system_covariance_uc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `kf` | `kalman16_uc_t *` | [in] The Kalman Filter structure |

```c
LEAF RETURNS_NONNULL NONNULL PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_system_covariance_uc ( kalman16_uc_t * kf )
```

Gets a pointer to the system covariance matrix P.

**Result:** The system covariance matrix.

**Call shape:**

```lm2
math\filter\fixkalman\kalman_get_system_covariance_uc(kf := input_kf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fixkalman.h:578](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L578) · [fixkalman.h:584](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L584)


<a id="method-capi_be261444cb0a1ffa"></a>
## `kalman_get_system_process_noise_uc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `kf` | `kalman16_uc_t *` | [in] The Kalman Filter structure |

```c
LEAF RETURNS_NONNULL NONNULL PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_system_process_noise_uc ( kalman16_uc_t * kf )
```

Gets a pointer to the system process noise vector.

**Result:** The process noise vector.

**Call shape:**

```lm2
math\filter\fixkalman\kalman_get_system_process_noise_uc(kf := input_kf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fixkalman.h:589](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L589) · [fixkalman.h:595](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L595)


<a id="method-capi_56542ba728e14748"></a>
## `kalman_observation_initialize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `kfm` | `kalman16_observation_t * const` | [in] The Kalman Filter measurement structure to initialize |
| `num_states` | `uint_fast8_t` | [in] The number of states |
| `num_observations` | `uint_fast8_t` | [in] The number of observations |

```c
COLD LEAF NONNULL void kalman_observation_initialize ( kalman16_observation_t * const kfm , uint_fast8_t num_states , uint_fast8_t num_observations )
```

Sets the measurement vector

**Native result:** `COLD LEAF NONNULL void`.

**Call shape:**

```lm2
math\filter\fixkalman\kalman_observation_initialize(kfm := input_kfm; num_states := input_num_states; num_observations := input_num_observations)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fixkalman.h:344](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L344) · [fixkalman.h:351](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L351)


<a id="method-capi_22b5f42230814278"></a>
## `kalman_predict`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `kf` | `kalman16_t *` | [in] The Kalman Filter structure to predict with. |

```c
HOT NONNULL EXTERN_INLINE_KALMAN void kalman_predict ( kalman16_t * kf )
```

Performs the time update / prediction step.

**Native result:** `HOT NONNULL EXTERN_INLINE_KALMAN void`.

see: kalman_predict_x
see: kalman_predict_P

**Call shape:**

```lm2
math\filter\fixkalman\kalman_predict(kf := input_kf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fixkalman.h:201](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L201) · [fixkalman.h:212](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L212)


<a id="method-capi_ec6b25e2fc8d4eb2"></a>
## `kalman_predict_P`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `kf` | `register kalman16_t * const` | [in] The Kalman Filter structure to predict with. |

```c
HOT NONNULL void kalman_predict_P ( register kalman16_t * const kf )
```

Performs the time update / prediction step of only the state covariance matrix

**Native result:** `HOT NONNULL void`.

see: kalman_predict
see: kalman_predict_P_tuned

**Call shape:**

```lm2
math\filter\fixkalman\kalman_predict_P(kf := input_kf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fixkalman.h:177](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L177) · [fixkalman.h:185](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L185)


<a id="method-capi_d6ec0fc5b0c5f488"></a>
## `kalman_predict_P_tuned`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `kf` | `register kalman16_t * const` | [in] The Kalman Filter structure to predict with. |
| `lambda` | `fix16_t` | Parameter of the source C declaration. |

```c
HOT NONNULL void kalman_predict_P_tuned ( register kalman16_t * const kf , fix16_t lambda )
```

Performs the time update / prediction step of only the state covariance matrix

**Native result:** `HOT NONNULL void`.

see: kalman_predict_tuned
see: kalman_predict_P

**Call shape:**

```lm2
math\filter\fixkalman\kalman_predict_P_tuned(kf := input_kf; lambda := input_lambda)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fixkalman.c:575](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.c#L575) · [fixkalman.h:189](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L189) · [fixkalman.h:197](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L197)


<a id="method-capi_cdb11c268f1cc102"></a>
## `kalman_predict_P_tuned_uc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `kf` | `register kalman16_uc_t * const` | [in] The Kalman Filter structure to predict with. |
| `lambda` | `fix16_t` | Parameter of the source C declaration. |

```c
HOT NONNULL void kalman_predict_P_tuned_uc ( register kalman16_uc_t * const kf , fix16_t lambda )
```

Performs the time update / prediction step of only the state covariance matrix

**Native result:** `HOT NONNULL void`.

see: kalman_predict_tuned_uc
see: kalman_predict_P_uc

**Call shape:**

```lm2
math\filter\fixkalman\kalman_predict_P_tuned_uc(kf := input_kf; lambda := input_lambda)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fixkalman.c:632](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.c#L632) · [fixkalman.h:445](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L445) · [fixkalman.h:453](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L453)


<a id="method-capi_6f6c1cb8184367ef"></a>
## `kalman_predict_P_uc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `kf` | `register kalman16_uc_t * const` | [in] The Kalman Filter structure to predict with. |

```c
HOT NONNULL void kalman_predict_P_uc ( register kalman16_uc_t * const kf )
```

Performs the time update / prediction step of only the state covariance matrix

**Native result:** `HOT NONNULL void`.

see: kalman_predict_uc
see: kalman_predict_P_tuned_uc

**Call shape:**

```lm2
math\filter\fixkalman\kalman_predict_P_uc(kf := input_kf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fixkalman.h:422](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L422) · [fixkalman.h:430](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L430)


<a id="method-capi_3a8b7361528ed6cb"></a>
## `kalman_predict_tuned`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `kf` | `kalman16_t *` | [in] The Kalman Filter structure to predict with. |
| `lambda` | `fix16_t` | [in] Lambda factor (`0` < {`lambda`} <= `1`) to forcibly reduce prediction certainty. Smaller values mean larger uncertainty.  This call assumes that the input covariance and variables are already set in the filter structure. |

```c
HOT NONNULL EXTERN_INLINE_KALMAN void kalman_predict_tuned ( kalman16_t * kf , fix16_t lambda )
```

Performs the time update / prediction step.

**Native result:** `HOT NONNULL EXTERN_INLINE_KALMAN void`.

see: kalman_predict_x
see: kalman_predict_P_tuned

**Call shape:**

```lm2
math\filter\fixkalman\kalman_predict_tuned(kf := input_kf; lambda := input_lambda)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fixkalman.h:231](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L231) · [fixkalman.h:242](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L242)


<a id="method-capi_8e2230a35053dee4"></a>
## `kalman_predict_tuned_uc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `kf` | `kalman16_uc_t *` | [in] The Kalman Filter structure to predict with. |
| `lambda` | `fix16_t` | [in] Lambda factor (`0` < {`lambda`} <= `1`) to forcibly reduce prediction certainty. Smaller values mean larger uncertainty.  This call assumes that the input covariance and variables are already set in the filter structure. |

```c
HOT NONNULL EXTERN_INLINE_KALMAN void kalman_predict_tuned_uc ( kalman16_uc_t * kf , fix16_t lambda )
```

Performs the time update / prediction step.

**Native result:** `HOT NONNULL EXTERN_INLINE_KALMAN void`.

see: kalman_predict_x
see: kalman_predict_P_tuned

**Call shape:**

```lm2
math\filter\fixkalman\kalman_predict_tuned_uc(kf := input_kf; lambda := input_lambda)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fixkalman.h:515](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L515) · [fixkalman.h:526](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L526)


<a id="method-capi_c4ea6901ad8e7cbc"></a>
## `kalman_predict_uc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `kf` | `kalman16_uc_t *` | [in] The Kalman Filter structure to predict with. |

```c
NONNULL EXTERN_INLINE_KALMAN void kalman_predict_uc ( kalman16_uc_t * kf )
```

Performs the time update / prediction step.

**Native result:** `NONNULL EXTERN_INLINE_KALMAN void`.

see: kalman_predict_x
see: kalman_predict_P

**Call shape:**

```lm2
math\filter\fixkalman\kalman_predict_uc(kf := input_kf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fixkalman.h:457](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L457) · [fixkalman.h:468](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L468)


<a id="method-capi_1f78aa14d54ea612"></a>
## `kalman_predict_x`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `kf` | `register kalman16_t * const` | [in] The Kalman Filter structure to predict with. |

```c
HOT NONNULL void kalman_predict_x ( register kalman16_t * const kf )
```

Performs the time update / prediction step of only the state vector

**Native result:** `HOT NONNULL void`.

see: kalman_predict
see: kalman_predict_tuned

**Call shape:**

```lm2
math\filter\fixkalman\kalman_predict_x(kf := input_kf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fixkalman.h:167](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L167) · [fixkalman.h:175](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L175)


<a id="method-capi_9b3683e32df50868"></a>
## `kalman_predict_x_uc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `kf` | `register kalman16_uc_t * const` | [in] The Kalman Filter structure to predict with. |

```c
HOT NONNULL void kalman_predict_x_uc ( register kalman16_uc_t * const kf )
```

Performs the time update / prediction step of only the state vector

**Native result:** `HOT NONNULL void`.

see: kalman_predict_uc
see: kalman_predict_tuned_uc

**Call shape:**

```lm2
math\filter\fixkalman\kalman_predict_x_uc(kf := input_kf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fixkalman.h:401](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L401) · [fixkalman.h:409](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L409)
