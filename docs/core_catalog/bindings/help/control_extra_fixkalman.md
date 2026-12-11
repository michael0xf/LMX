# control_extra:fixkalman — method reference

Pinned source version: `snapshot fda184f12e42`. License: MIT.

<a id="example"></a>
## LMX example · `kalman_get_state_vector`

A Kalman filter tracks two quantities such as position and velocity. Both estimates start at zero.

```lm2
CurrentEstimate:
    @math\filter\fixkalman\kalman16_t: filter
    return: @math\filter\fixkalman\LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16
    run:
        return: math\filter\fixkalman\kalman_get_state_vector(filter)
```

The result points to a two-element column inside the filter. Keep the filter alive while reading it. Copy the values to preserve an earlier estimate.

[`kalman_get_state_vector`](#method-capi_a9346de9013bf90a)

## Practical examples

- [A scalar Kalman measurement update](#scenario-more_science_scalar_measurement_update)

## Function examples

[`kalman_filter_initialize_uc`](#worked-capi_406ef932083b3559) · [`kalman_get_input_vector`](#worked-capi_dc9d63e9766d5445) · [`kalman_predict_x`](#worked-capi_1f78aa14d54ea612)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_8740c90190cacdde"></a>
## `kalman_correct`

Performs the measurement update step.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `@kalman16_t` | [in] The Kalman Filter structure to correct. |
| `kfm` | `@kalman16_observation_t` | Measurement model containing observed vector z, observation matrix H and measurement-noise covariance R. † |

**LMX result type:** `HOT_NONNULL_void`.

```c
HOT NONNULL void kalman_correct ( kalman16_t * kf , kalman16_observation_t * kfm )
```

**Native result:** `HOT NONNULL void`.

**Call shape [`kalman_correct`](../math.lm2#L1750):**

```lm2
math\filter\fixkalman\kalman_correct(input_kf input_kfm)
```

**C implementation:** [fixkalman.c:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-680)

Source: [fixkalman.c:675](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.c#L675) · [fixkalman.h:263](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L263) · [fixkalman.h:268](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L268)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_correct](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L268)

<a id="scenario-more_science_scalar_measurement_update"></a>
**A scalar Kalman measurement update**

The prior estimate is 10 with variance 4, and a new measurement is 14 with the same variance. Observation matrix 1 and equal confidence give Kalman gain 1/2.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/math.lm2"
include: "../bindings/extensions/numeric_extra_libfixmath.lm2"

ScalarMeasurementUpdate:
    return: int
    run:
        math\filter\fixkalman\kalman16_t: filter
        math\filter\fixkalman\kalman16_observation_t: observation
        math\filter\kalman_filter_initialize(@filter 1 0)
        math\filter\kalman_observation_initialize(@observation 1 1)
        filter\x\data[0][0] := 10 * LibFixMathNative\one()
        filter\P\data[0][0] := 4 * LibFixMathNative\one()
        observation\z\data[0][0] := 14 * LibFixMathNative\one()
        observation\H\data[0][0] := LibFixMathNative\one()
        observation\R\data[0][0] := 4 * LibFixMathNative\one()
        math\filter\kalman_correct(@filter @observation)
        Standard\assert(filter\x\errors = 0 && filter\P\errors = 0)
        Standard\assert(math\fabs(number\fixed\fix16_to_dbl(filter\x\data[0][0]) - 12) < 0.001)
        Standard\assert(math\fabs(number\fixed\fix16_to_dbl(filter\P\data[0][0]) - 2) < 0.001)
        Standard\puts("Kalman estimate = 12; variance = 2")
        return: 0
```

After correction, the estimate is 12 and variance is 2 within 0.001 in Q16.16. Also check for matrix-operation errors.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_scalar_measurement_update.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_scalar_measurement_update.lm3&lang=en&ref=main#line-1)


<a id="method-capi_76a11ec9c25b371d"></a>
## `kalman_correct_uc`

Performs the measurement update step.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `@kalman16_uc_t` | [in] The Kalman Filter structure to correct. |
| `kfm` | `@kalman16_observation_t` | Measurement model containing observed vector z, observation matrix H and measurement-noise covariance R. † |

**LMX result type:** `HOT_NONNULL_STATIC_INLINE_void`.

```c
HOT NONNULL STATIC_INLINE void kalman_correct_uc ( kalman16_uc_t * kf , kalman16_observation_t * kfm )
```

**Native result:** `HOT NONNULL STATIC_INLINE void`.

**Call shape [`kalman_correct_uc`](../math.lm2#L1791):**

```lm2
math\filter\fixkalman\kalman_correct_uc(input_kf input_kfm)
```

**Implementation in header:** [fixkalman.h:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-550)

Source: [fixkalman.h:545](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L545) · [fixkalman.h:550](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L550)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_correct_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L550)


<a id="method-capi_01542b26020b10d1"></a>
## `kalman_cpredict_P_uc`

Performs the continuous-time time update / prediction step of only the state covariance matrix with integration.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `kalman16_uc_t_ptr_const` | [in] The Kalman Filter structure to predict with. |
| `deltaT` | `fix16_t` | [in] The time differential (seconds) |

**LMX result type:** `HOT_NONNULL_void`.

```c
HOT NONNULL void kalman_cpredict_P_uc ( register kalman16_uc_t * const kf , register fix16_t deltaT )
```

**Native result:** `HOT NONNULL void`.

**Call shape [`kalman_cpredict_P_uc`](../math.lm2#L1690):**

```lm2
math\filter\fixkalman\kalman_cpredict_P_uc(input_kf input_deltaT)
```

<details>
<summary>Details from the library documentation</summary>

Performs the time update / prediction step of only the state covariance matrix

see: kalman_predict_uc
see: kalman_predict_P_tuned_uc

</details>

**C implementation:** [fixkalman.c:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-552)

Source: [fixkalman.c:546](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.c#L546) · [fixkalman.h:432](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L432) · [fixkalman.h:441](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L441)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_cpredict_P_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L441)


<a id="method-capi_e595a5d704518d8c"></a>
## `kalman_cpredict_uc`

Performs the continous-time filter time update / prediction step with integration.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `@kalman16_uc_t` | [in] The Kalman Filter structure to predict with. |
| `deltaT` | `fix16_t` | [in] The time differential (seconds)  This call assumes that the input covariance and variables are already set in the filter structure. |

**LMX result type:** `NONNULL_EXTERN_INLINE_KALMAN_void`.

```c
NONNULL EXTERN_INLINE_KALMAN void kalman_cpredict_uc ( kalman16_uc_t * kf , register fix16_t deltaT )
```

**Native result:** `NONNULL EXTERN_INLINE_KALMAN void`.

**Call shape [`kalman_cpredict_uc`](../math.lm2#L1764):**

```lm2
math\filter\fixkalman\kalman_cpredict_uc(input_kf input_deltaT)
```

<details>
<summary>Details from the library documentation</summary>

see: kalman_predict_x
see: kalman_predict_P

</details>

**Implementation in header:** [fixkalman.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-496)

Source: [fixkalman.h:485](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L485) · [fixkalman.h:496](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L496)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_cpredict_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L496)


<a id="method-capi_faeecec4531fbf91"></a>
## `kalman_cpredict_x_uc`

Performs the time update / prediction step of only the state vector with integration.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `kalman16_uc_t_ptr_const` | [in] The Kalman Filter structure to predict with. |
| `deltaT` | `fix16_t` | [in] The time differential (seconds) |

**LMX result type:** `HOT_NONNULL_void`.

```c
HOT NONNULL void kalman_cpredict_x_uc ( register kalman16_uc_t * const kf , register fix16_t deltaT )
```

**Native result:** `HOT NONNULL void`.

**Call shape [`kalman_cpredict_x_uc`](../math.lm2#L1697):**

```lm2
math\filter\fixkalman\kalman_cpredict_x_uc(input_kf input_deltaT)
```

<details>
<summary>Details from the library documentation</summary>

Performs the time update / prediction step of only the state vector

see: kalman_predict_uc
see: kalman_predict_tuned_uc

</details>

**C implementation:** [fixkalman.c:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-459)

Source: [fixkalman.c:454](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.c#L454) · [fixkalman.h:411](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L411) · [fixkalman.h:420](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L420)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_cpredict_x_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L420)


<a id="method-capi_803c25066ae04fc5"></a>
## `kalman_filter_initialize`

Initializes the Kalman Filter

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

**Native result:** `COLD NONNULL void`.

**Call shape [`kalman_filter_initialize`](../math.lm2#L1677):**

```lm2
math\filter\fixkalman\kalman_filter_initialize(input_kf input_num_states input_num_inputs)
```

**C implementation:** [fixkalman.c:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-297)

Source: [fixkalman.h:158](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L158) · [fixkalman.h:165](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L165)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_filter_initialize](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L165)


<a id="method-capi_406ef932083b3559"></a>
## `kalman_filter_initialize_uc`

Initializes the Kalman Filter

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `kalman16_uc_t_ptr_const` | [in] The Kalman Filter structure to initialize |
| `num_states` | `uint_fast8_t` | [in] The number of state variables |

**LMX result type:** `COLD_NONNULL_void`.

```c
COLD NONNULL void kalman_filter_initialize_uc ( kalman16_uc_t * const kf , uint_fast8_t num_states )
```

**Native result:** `COLD NONNULL void`.

**Call shape [`kalman_filter_initialize_uc`](../math.lm2#L1722):**

```lm2
math\filter\fixkalman\kalman_filter_initialize_uc(input_kf input_num_states)
```

<a id="worked-capi_406ef932083b3559"></a>
**LMX example · `kalman_filter_initialize_uc`**

Call `kalman_filter_initialize_uc` only after a settings change.

```lm2
if: settingsChanged
    math\filter\fixkalman\kalman_filter_initialize_uc(kf num_states)
    settingsChanged := 0
```

The next pass skips the call. Set the flag again when the settings change.

**C implementation:** [fixkalman.c:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-350)

Source: [fixkalman.h:393](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L393) · [fixkalman.h:399](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L399)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_filter_initialize_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L399)


<a id="method-capi_5cac032959d295bc"></a>
## `kalman_get_input_covariance`

Gets a pointer to the input covariance matrix P.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `@kalman16_t` | [in] The Kalman Filter structure |

**LMX result type:** `@LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_input_covariance ( kalman16_t * kf )
```

**Result:** The input covariance matrix.

**Call shape [`kalman_get_input_covariance`](../math.lm2#L1843):**

```lm2
math\filter\fixkalman\kalman_get_input_covariance(input_kf)
```

**Implementation in header:** [fixkalman.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-333)

Source: [fixkalman.h:327](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L327) · [fixkalman.h:333](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L333)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_get_input_covariance](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L333)


<a id="method-capi_0be482e1702e9ed3"></a>
## `kalman_get_input_transition`

Gets a pointer to the input transition matrix B.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `@kalman16_t` | [in] The Kalman Filter structure |

**LMX result type:** `@LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_input_transition ( kalman16_t * kf )
```

**Result:** The input transition matrix B.

**Call shape [`kalman_get_input_transition`](../math.lm2#L1850):**

```lm2
math\filter\fixkalman\kalman_get_input_transition(input_kf)
```

**Implementation in header:** [fixkalman.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-322)

Source: [fixkalman.h:316](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L316) · [fixkalman.h:322](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L322)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_get_input_transition](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L322)


<a id="method-capi_dc9d63e9766d5445"></a>
## `kalman_get_input_vector`

Gets a pointer to the input vector u.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `@kalman16_t` | [in] The Kalman Filter structure |

**LMX result type:** `@LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_input_vector ( kalman16_t * kf )
```

**Result:** The input vector u.

**Call shape [`kalman_get_input_vector`](../math.lm2#L1857):**

```lm2
math\filter\fixkalman\kalman_get_input_vector(input_kf)
```

<a id="worked-capi_dc9d63e9766d5445"></a>
**LMX example · `kalman_get_input_vector`**

Save the address returned by `kalman_get_input_vector` and check it before accessing the data.

```lm2
@math\filter\fixkalman\LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16: address math\filter\fixkalman\kalman_get_input_vector(kf)
int: hasAddress address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**Implementation in header:** [fixkalman.h:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-311)

Source: [fixkalman.h:305](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L305) · [fixkalman.h:311](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L311)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_get_input_vector](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L311)


<a id="method-capi_eb3263a178f10571"></a>
## `kalman_get_observation_process_noise`

Gets a pointer to the process noise matrix R.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kfm` | `@kalman16_observation_t` | [in] The Kalman Filter measurement structure. |

**LMX result type:** `@LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_observation_process_noise ( kalman16_observation_t * kfm )
```

**Result:** The process noise matrix R.

**Call shape [`kalman_get_observation_process_noise`](../math.lm2#L1803):**

```lm2
math\filter\fixkalman\kalman_get_observation_process_noise(input_kfm)
```

**Implementation in header:** [fixkalman.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-382)

Source: [fixkalman.h:376](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L376) · [fixkalman.h:382](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L382)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_get_observation_process_noise](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L382)


<a id="method-capi_5db71cdc219d6f46"></a>
## `kalman_get_observation_transformation`

Gets a pointer to the measurement transformation matrix H.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kfm` | `@kalman16_observation_t` | [in] The Kalman Filter measurement structure. |

**LMX result type:** `@RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_observation_transformation ( kalman16_observation_t * kfm )
```

**Result:** The measurement transformation matrix H.

**Call shape [`kalman_get_observation_transformation`](../math.lm2#L1821):**

```lm2
math\filter\fixkalman\kalman_get_observation_transformation(input_kfm)
```

**Implementation in header:** [fixkalman.h:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-371)

Source: [fixkalman.h:365](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L365) · [fixkalman.h:371](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L371)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_get_observation_transformation](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L371)


<a id="method-capi_50c7ac983bcc3772"></a>
## `kalman_get_observation_vector`

Gets a pointer to the measurement vector z.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kfm` | `@kalman16_observation_t` | [in] The Kalman Filter measurement structure. |

**LMX result type:** `@LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_observation_vector ( kalman16_observation_t * kfm )
```

**Result:** The measurement vector z.

**Call shape [`kalman_get_observation_vector`](../math.lm2#L1810):**

```lm2
math\filter\fixkalman\kalman_get_observation_vector(input_kfm)
```

**Implementation in header:** [fixkalman.h:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-360)

Source: [fixkalman.h:354](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L354) · [fixkalman.h:360](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L360)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_get_observation_vector](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L360)


<a id="method-capi_91cfaad17e702608"></a>
## `kalman_get_state_transition`

Gets a pointer to the state transition matrix A.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `@kalman16_t` | [in] The Kalman Filter structure |

**LMX result type:** `@LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_state_transition ( kalman16_t * kf )
```

**Result:** The state transition matrix A.

**Call shape [`kalman_get_state_transition`](../math.lm2#L1864):**

```lm2
math\filter\fixkalman\kalman_get_state_transition(input_kf)
```

**Implementation in header:** [fixkalman.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-289)

Source: [fixkalman.h:283](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L283) · [fixkalman.h:289](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L289)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_get_state_transition](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L289)


<a id="method-capi_9bd284fa14da9058"></a>
## `kalman_get_state_transition_uc`

Gets a pointer to the state transition matrix A.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `@kalman16_uc_t` | [in] The Kalman Filter structure |

**LMX result type:** `@LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_state_transition_uc ( kalman16_uc_t * kf )
```

**Result:** The state transition matrix A.

**Call shape [`kalman_get_state_transition_uc`](../math.lm2#L1904):**

```lm2
math\filter\fixkalman\kalman_get_state_transition_uc(input_kf)
```

**Implementation in header:** [fixkalman.h:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-573)

Source: [fixkalman.h:567](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L567) · [fixkalman.h:573](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L573)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_get_state_transition_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L573)


<a id="method-capi_a9346de9013bf90a"></a>
## `kalman_get_state_vector`

Gets a pointer to the state vector x.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `@kalman16_t` | [in] The Kalman Filter structure |

**LMX result type:** `@LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_state_vector ( kalman16_t * kf )
```

**Result:** The state vector x.

**Call shape [`kalman_get_state_vector`](../math.lm2#L1871):**

```lm2
math\filter\fixkalman\kalman_get_state_vector(input_kf)
```

**Implementation in header:** [fixkalman.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-278)

Source: [fixkalman.h:272](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L272) · [fixkalman.h:278](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L278)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_get_state_vector](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L278)


<a id="method-capi_5a3c64675543ae11"></a>
## `kalman_get_state_vector_uc`

Gets a pointer to the state vector x.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `@kalman16_uc_t` | [in] The Kalman Filter structure |

**LMX result type:** `@LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_state_vector_uc ( kalman16_uc_t * kf )
```

**Result:** The state vector x.

**Call shape [`kalman_get_state_vector_uc`](../math.lm2#L1911):**

```lm2
math\filter\fixkalman\kalman_get_state_vector_uc(input_kf)
```

**Implementation in header:** [fixkalman.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-562)

Source: [fixkalman.h:556](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L556) · [fixkalman.h:562](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L562)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_get_state_vector_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L562)


<a id="method-capi_d2e869bc22b8ffa1"></a>
## `kalman_get_system_covariance`

Gets a pointer to the system covariance matrix P.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `@kalman16_t` | [in] The Kalman Filter structure |

**LMX result type:** `@LEAF_RETURNS_NONNULL_NONNULL_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_system_covariance ( kalman16_t * kf )
```

**Result:** The system covariance matrix.

**Call shape [`kalman_get_system_covariance`](../math.lm2#L1882):**

```lm2
math\filter\fixkalman\kalman_get_system_covariance(input_kf)
```

**Implementation in header:** [fixkalman.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-300)

Source: [fixkalman.h:294](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L294) · [fixkalman.h:300](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L300)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_get_system_covariance](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L300)


<a id="method-capi_479e4bfcdc8e514b"></a>
## `kalman_get_system_covariance_uc`

Gets a pointer to the system covariance matrix P.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `@kalman16_uc_t` | [in] The Kalman Filter structure |

**LMX result type:** `@LEAF_RETURNS_NONNULL_NONNULL_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_system_covariance_uc ( kalman16_uc_t * kf )
```

**Result:** The system covariance matrix.

**Call shape [`kalman_get_system_covariance_uc`](../math.lm2#L1922):**

```lm2
math\filter\fixkalman\kalman_get_system_covariance_uc(input_kf)
```

**Implementation in header:** [fixkalman.h:584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-584)

Source: [fixkalman.h:578](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L578) · [fixkalman.h:584](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L584)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_get_system_covariance_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L584)


<a id="method-capi_be261444cb0a1ffa"></a>
## `kalman_get_system_process_noise_uc`

Gets a pointer to the system process noise vector.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `@kalman16_uc_t` | [in] The Kalman Filter structure |

**LMX result type:** `@LEAF_RETURNS_NONNULL_NONNULL_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_system_process_noise_uc ( kalman16_uc_t * kf )
```

**Result:** The process noise vector.

**Call shape [`kalman_get_system_process_noise_uc`](../math.lm2#L1929):**

```lm2
math\filter\fixkalman\kalman_get_system_process_noise_uc(input_kf)
```

**Implementation in header:** [fixkalman.h:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-595)

Source: [fixkalman.h:589](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L589) · [fixkalman.h:595](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L595)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_get_system_process_noise_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L595)


<a id="method-capi_56542ba728e14748"></a>
## `kalman_observation_initialize`

Sets the measurement vector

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

**Native result:** `COLD LEAF NONNULL void`.

**Call shape [`kalman_observation_initialize`](../math.lm2#L1649):**

```lm2
math\filter\fixkalman\kalman_observation_initialize(input_kfm input_num_states input_num_observations)
```

**C implementation:** [fixkalman.c:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-381)

Source: [fixkalman.h:344](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L344) · [fixkalman.h:351](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L351)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_observation_initialize](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L351)


<a id="method-capi_22b5f42230814278"></a>
## `kalman_predict`

Performs the time update / prediction step.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `@kalman16_t` | [in] The Kalman Filter structure to predict with. |

**LMX result type:** `HOT_NONNULL_EXTERN_INLINE_KALMAN_void`.

```c
HOT NONNULL EXTERN_INLINE_KALMAN void kalman_predict ( kalman16_t * kf )
```

**Native result:** `HOT NONNULL EXTERN_INLINE_KALMAN void`.

**Call shape [`kalman_predict`](../math.lm2#L1832):**

```lm2
math\filter\fixkalman\kalman_predict(input_kf)
```

<details>
<summary>Details from the library documentation</summary>

see: kalman_predict_x
see: kalman_predict_P

</details>

**Implementation in header:** [fixkalman.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-212)

Source: [fixkalman.h:201](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L201) · [fixkalman.h:212](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L212)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_predict](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L212)


<a id="method-capi_ec6b25e2fc8d4eb2"></a>
## `kalman_predict_P`

Performs the time update / prediction step of only the state covariance matrix

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `kalman16_t_ptr_const` | [in] The Kalman Filter structure to predict with. |

**LMX result type:** `HOT_NONNULL_void`.

```c
HOT NONNULL void kalman_predict_P ( register kalman16_t * const kf )
```

**Native result:** `HOT NONNULL void`.

**Call shape [`kalman_predict_P`](../math.lm2#L1591):**

```lm2
math\filter\fixkalman\kalman_predict_P(input_kf)
```

<details>
<summary>Details from the library documentation</summary>

see: kalman_predict
see: kalman_predict_P_tuned

</details>

**C implementation:** [fixkalman.c:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-489)

Source: [fixkalman.h:177](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L177) · [fixkalman.h:185](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L185)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_predict_P](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L185)


<a id="method-capi_d6ec0fc5b0c5f488"></a>
## `kalman_predict_P_tuned`

Performs the time update / prediction step of only the state covariance matrix

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `kalman16_t_ptr_const` | [in] The Kalman Filter structure to predict with. |
| `lambda` | `fix16_t` | Uncertainty tuning factor in (0, 1]; prediction divides the propagated covariance by lambda squared. † |

**LMX result type:** `HOT_NONNULL_void`.

```c
HOT NONNULL void kalman_predict_P_tuned ( register kalman16_t * const kf , fix16_t lambda )
```

**Native result:** `HOT NONNULL void`.

**Call shape [`kalman_predict_P_tuned`](../math.lm2#L1662):**

```lm2
math\filter\fixkalman\kalman_predict_P_tuned(input_kf input_lambda)
```

<details>
<summary>Details from the library documentation</summary>

see: kalman_predict_tuned
see: kalman_predict_P

</details>

**C implementation:** [fixkalman.c:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-580)

Source: [fixkalman.c:575](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.c#L575) · [fixkalman.h:189](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L189) · [fixkalman.h:197](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L197)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_predict_P_tuned](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L197)


<a id="method-capi_cdb11c268f1cc102"></a>
## `kalman_predict_P_tuned_uc`

Performs the time update / prediction step of only the state covariance matrix

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `kalman16_uc_t_ptr_const` | [in] The Kalman Filter structure to predict with. |
| `lambda` | `fix16_t` | Uncertainty tuning factor in (0, 1]; prediction divides the propagated covariance by lambda squared. † |

**LMX result type:** `HOT_NONNULL_void`.

```c
HOT NONNULL void kalman_predict_P_tuned_uc ( register kalman16_uc_t * const kf , fix16_t lambda )
```

**Native result:** `HOT NONNULL void`.

**Call shape [`kalman_predict_P_tuned_uc`](../math.lm2#L1709):**

```lm2
math\filter\fixkalman\kalman_predict_P_tuned_uc(input_kf input_lambda)
```

<details>
<summary>Details from the library documentation</summary>

see: kalman_predict_tuned_uc
see: kalman_predict_P_uc

</details>

**C implementation:** [fixkalman.c:637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-637)

Source: [fixkalman.c:632](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.c#L632) · [fixkalman.h:445](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L445) · [fixkalman.h:453](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L453)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_predict_P_tuned_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L453)


<a id="method-capi_6f6c1cb8184367ef"></a>
## `kalman_predict_P_uc`

Performs the time update / prediction step of only the state covariance matrix

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `kalman16_uc_t_ptr_const` | [in] The Kalman Filter structure to predict with. |

**LMX result type:** `HOT_NONNULL_void`.

```c
HOT NONNULL void kalman_predict_P_uc ( register kalman16_uc_t * const kf )
```

**Native result:** `HOT NONNULL void`.

**Call shape [`kalman_predict_P_uc`](../math.lm2#L1628):**

```lm2
math\filter\fixkalman\kalman_predict_P_uc(input_kf)
```

<details>
<summary>Details from the library documentation</summary>

see: kalman_predict_uc
see: kalman_predict_P_tuned_uc

</details>

**C implementation:** [fixkalman.c:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-529)

Source: [fixkalman.h:422](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L422) · [fixkalman.h:430](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L430)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_predict_P_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L430)


<a id="method-capi_3a8b7361528ed6cb"></a>
## `kalman_predict_tuned`

Performs the time update / prediction step.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `@kalman16_t` | [in] The Kalman Filter structure to predict with. |
| `lambda` | `fix16_t` | [in] Lambda factor (`0` < {`lambda`} <= `1`) to forcibly reduce prediction certainty. Smaller values mean larger uncertainty.  This call assumes that the input covariance and variables are already set in the filter structure. |

**LMX result type:** `HOT_NONNULL_EXTERN_INLINE_KALMAN_void`.

```c
HOT NONNULL EXTERN_INLINE_KALMAN void kalman_predict_tuned ( kalman16_t * kf , fix16_t lambda )
```

**Native result:** `HOT NONNULL EXTERN_INLINE_KALMAN void`.

**Call shape [`kalman_predict_tuned`](../math.lm2#L1737):**

```lm2
math\filter\fixkalman\kalman_predict_tuned(input_kf input_lambda)
```

<details>
<summary>Details from the library documentation</summary>

see: kalman_predict_x
see: kalman_predict_P_tuned

</details>

**Implementation in header:** [fixkalman.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-242)

Source: [fixkalman.h:231](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L231) · [fixkalman.h:242](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L242)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_predict_tuned](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L242)


<a id="method-capi_8e2230a35053dee4"></a>
## `kalman_predict_tuned_uc`

Performs the time update / prediction step.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `@kalman16_uc_t` | [in] The Kalman Filter structure to predict with. |
| `lambda` | `fix16_t` | [in] Lambda factor (`0` < {`lambda`} <= `1`) to forcibly reduce prediction certainty. Smaller values mean larger uncertainty.  This call assumes that the input covariance and variables are already set in the filter structure. |

**LMX result type:** `HOT_NONNULL_EXTERN_INLINE_KALMAN_void`.

```c
HOT NONNULL EXTERN_INLINE_KALMAN void kalman_predict_tuned_uc ( kalman16_uc_t * kf , fix16_t lambda )
```

**Native result:** `HOT NONNULL EXTERN_INLINE_KALMAN void`.

**Call shape [`kalman_predict_tuned_uc`](../math.lm2#L1778):**

```lm2
math\filter\fixkalman\kalman_predict_tuned_uc(input_kf input_lambda)
```

<details>
<summary>Details from the library documentation</summary>

see: kalman_predict_x
see: kalman_predict_P_tuned

</details>

**Implementation in header:** [fixkalman.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-526)

Source: [fixkalman.h:515](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L515) · [fixkalman.h:526](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L526)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_predict_tuned_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L526)


<a id="method-capi_c4ea6901ad8e7cbc"></a>
## `kalman_predict_uc`

Performs the time update / prediction step.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `@kalman16_uc_t` | [in] The Kalman Filter structure to predict with. |

**LMX result type:** `NONNULL_EXTERN_INLINE_KALMAN_void`.

```c
NONNULL EXTERN_INLINE_KALMAN void kalman_predict_uc ( kalman16_uc_t * kf )
```

**Native result:** `NONNULL EXTERN_INLINE_KALMAN void`.

**Call shape [`kalman_predict_uc`](../math.lm2#L1893):**

```lm2
math\filter\fixkalman\kalman_predict_uc(input_kf)
```

<details>
<summary>Details from the library documentation</summary>

see: kalman_predict_x
see: kalman_predict_P

</details>

**Implementation in header:** [fixkalman.h:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-468)

Source: [fixkalman.h:457](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L457) · [fixkalman.h:468](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L468)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_predict_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L468)


<a id="method-capi_1f78aa14d54ea612"></a>
## `kalman_predict_x`

Performs the time update / prediction step of only the state vector

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `kalman16_t_ptr_const` | [in] The Kalman Filter structure to predict with. |

**LMX result type:** `HOT_NONNULL_void`.

```c
HOT NONNULL void kalman_predict_x ( register kalman16_t * const kf )
```

**Native result:** `HOT NONNULL void`.

**Call shape [`kalman_predict_x`](../math.lm2#L1597):**

```lm2
math\filter\fixkalman\kalman_predict_x(input_kf)
```

<a id="worked-capi_1f78aa14d54ea612"></a>
**LMX example · `kalman_predict_x`**

Count calls to `kalman_predict_x` while processing the next item.

```lm2
if: hasItem
    math\filter\fixkalman\kalman_predict_x(kf)
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

<details>
<summary>Details from the library documentation</summary>

see: kalman_predict
see: kalman_predict_tuned

</details>

**C implementation:** [fixkalman.c:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-406)

Source: [fixkalman.h:167](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L167) · [fixkalman.h:175](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L175)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_predict_x](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L175)


<a id="method-capi_9b3683e32df50868"></a>
## `kalman_predict_x_uc`

Performs the time update / prediction step of only the state vector

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `kalman16_uc_t_ptr_const` | [in] The Kalman Filter structure to predict with. |

**LMX result type:** `HOT_NONNULL_void`.

```c
HOT NONNULL void kalman_predict_x_uc ( register kalman16_uc_t * const kf )
```

**Native result:** `HOT NONNULL void`.

**Call shape [`kalman_predict_x_uc`](../math.lm2#L1634):**

```lm2
math\filter\fixkalman\kalman_predict_x_uc(input_kf)
```

<details>
<summary>Details from the library documentation</summary>

see: kalman_predict_uc
see: kalman_predict_tuned_uc

</details>

**C implementation:** [fixkalman.c:439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-439)

Source: [fixkalman.h:401](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L401) · [fixkalman.h:409](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L409)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_predict_x_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L409)
