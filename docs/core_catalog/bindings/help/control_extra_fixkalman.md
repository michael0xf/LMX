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

**Call shape [`kalman_correct`](../math.lm2#L1739):**

```lm2
math\filter\fixkalman\kalman_correct(input_kf input_kfm)
```

**C implementation:** [fixkalman.c:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-680)

Source: [fixkalman.c:675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-675) · [fixkalman.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-263) · [LMX adapter: math.lm2:1730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1730) · [fixkalman.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-268) · [LMX adapter: math.lm2:1730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1730)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:268 (fixkalman: kalman_correct)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-268) · [LMX adapter: math.lm2:1730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1730)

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

**Call shape [`kalman_correct_uc`](../math.lm2#L1781):**

```lm2
math\filter\fixkalman\kalman_correct_uc(input_kf input_kfm)
```

**Implementation in header:** [fixkalman.h:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-550) · [LMX adapter: math.lm2:1772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1772)

Source: [fixkalman.h:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-545) · [LMX adapter: math.lm2:1772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1772) · [fixkalman.h:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-550) · [LMX adapter: math.lm2:1772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1772)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:550 (fixkalman: kalman_correct_uc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-550) · [LMX adapter: math.lm2:1772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1772)


<a id="method-capi_01542b26020b10d1"></a>
## `kalman_cpredict_P_uc`

Performs the continuous-time time update / prediction step of only the state covariance matrix with integration.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `const: @kalman16_uc_t` | [in] The Kalman Filter structure to predict with. |
| `deltaT` | `fix16_t` | [in] The time differential (seconds) |

**LMX result type:** `HOT_NONNULL_void`.

```c
HOT NONNULL void kalman_cpredict_P_uc ( register kalman16_uc_t * const kf , register fix16_t deltaT )
```

**Native result:** `HOT NONNULL void`.

**Call shape [`kalman_cpredict_P_uc`](../math.lm2#L1677):**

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

Source: [fixkalman.c:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-546) · [fixkalman.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-432) · [LMX adapter: math.lm2:1669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1669) · [fixkalman.h:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-441) · [LMX adapter: math.lm2:1669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1669)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:441 (fixkalman: kalman_cpredict_P_uc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-441) · [LMX adapter: math.lm2:1669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1669)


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

**Call shape [`kalman_cpredict_uc`](../math.lm2#L1753):**

```lm2
math\filter\fixkalman\kalman_cpredict_uc(input_kf input_deltaT)
```

<details>
<summary>Details from the library documentation</summary>

see: kalman_predict_x
see: kalman_predict_P

</details>

**Implementation in header:** [fixkalman.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-496) · [LMX adapter: math.lm2:1744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1744)

Source: [fixkalman.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-485) · [LMX adapter: math.lm2:1744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1744) · [fixkalman.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-496) · [LMX adapter: math.lm2:1744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1744)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:496 (fixkalman: kalman_cpredict_uc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-496) · [LMX adapter: math.lm2:1744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1744)


<a id="method-capi_faeecec4531fbf91"></a>
## `kalman_cpredict_x_uc`

Performs the time update / prediction step of only the state vector with integration.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `const: @kalman16_uc_t` | [in] The Kalman Filter structure to predict with. |
| `deltaT` | `fix16_t` | [in] The time differential (seconds) |

**LMX result type:** `HOT_NONNULL_void`.

```c
HOT NONNULL void kalman_cpredict_x_uc ( register kalman16_uc_t * const kf , register fix16_t deltaT )
```

**Native result:** `HOT NONNULL void`.

**Call shape [`kalman_cpredict_x_uc`](../math.lm2#L1684):**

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

Source: [fixkalman.c:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-454) · [fixkalman.h:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-411) · [LMX adapter: math.lm2:1669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1669) · [fixkalman.h:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-420) · [LMX adapter: math.lm2:1669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1669)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:420 (fixkalman: kalman_cpredict_x_uc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-420) · [LMX adapter: math.lm2:1669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1669)


<a id="method-capi_803c25066ae04fc5"></a>
## `kalman_filter_initialize`

Initializes the Kalman Filter

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `const: @kalman16_t` | [in] The Kalman Filter structure to initialize |
| `num_states` | `uint_fast8_t` | [in] The number of state variables |
| `num_inputs` | `uint_fast8_t` | [in] The number of input variables |

**LMX result type:** `COLD_NONNULL_void`.

```c
COLD NONNULL void kalman_filter_initialize ( kalman16_t * const kf , uint_fast8_t num_states , uint_fast8_t num_inputs )
```

**Native result:** `COLD NONNULL void`.

**Call shape [`kalman_filter_initialize`](../math.lm2#L1664):**

```lm2
math\filter\fixkalman\kalman_filter_initialize(input_kf input_num_states input_num_inputs)
```

**C implementation:** [fixkalman.c:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-297)

Source: [fixkalman.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-158) · [LMX adapter: math.lm2:1654](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1654) · [fixkalman.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-165) · [LMX adapter: math.lm2:1654](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1654)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:165 (fixkalman: kalman_filter_initialize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-165) · [LMX adapter: math.lm2:1654](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1654)


<a id="method-capi_406ef932083b3559"></a>
## `kalman_filter_initialize_uc`

Initializes the Kalman Filter

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `const: @kalman16_uc_t` | [in] The Kalman Filter structure to initialize |
| `num_states` | `uint_fast8_t` | [in] The number of state variables |

**LMX result type:** `COLD_NONNULL_void`.

```c
COLD NONNULL void kalman_filter_initialize_uc ( kalman16_uc_t * const kf , uint_fast8_t num_states )
```

**Native result:** `COLD NONNULL void`.

**Call shape [`kalman_filter_initialize_uc`](../math.lm2#L1710):**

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

Source: [fixkalman.h:393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-393) · [LMX adapter: math.lm2:1702](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1702) · [fixkalman.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-399) · [LMX adapter: math.lm2:1702](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1702)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:399 (fixkalman: kalman_filter_initialize_uc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-399) · [LMX adapter: math.lm2:1702](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1702)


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

**Call shape [`kalman_get_input_covariance`](../math.lm2#L1833):**

```lm2
math\filter\fixkalman\kalman_get_input_covariance(input_kf)
```

**Implementation in header:** [fixkalman.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-333) · [LMX adapter: math.lm2:1826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1826)

Source: [fixkalman.h:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-327) · [LMX adapter: math.lm2:1826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1826) · [fixkalman.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-333) · [LMX adapter: math.lm2:1826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1826)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:333 (fixkalman: kalman_get_input_covariance)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-333) · [LMX adapter: math.lm2:1826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1826)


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

**Call shape [`kalman_get_input_transition`](../math.lm2#L1840):**

```lm2
math\filter\fixkalman\kalman_get_input_transition(input_kf)
```

**Implementation in header:** [fixkalman.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-322) · [LMX adapter: math.lm2:1826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1826)

Source: [fixkalman.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-316) · [LMX adapter: math.lm2:1826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1826) · [fixkalman.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-322) · [LMX adapter: math.lm2:1826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1826)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:322 (fixkalman: kalman_get_input_transition)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-322) · [LMX adapter: math.lm2:1826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1826)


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

**Call shape [`kalman_get_input_vector`](../math.lm2#L1847):**

```lm2
math\filter\fixkalman\kalman_get_input_vector(input_kf)
```

<a id="worked-capi_dc9d63e9766d5445"></a>
**LMX example · `kalman_get_input_vector`**

Save the address returned by `kalman_get_input_vector` and check it before accessing the data.

```lm2
@math\filter\fixkalman\LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16: address := math\filter\fixkalman\kalman_get_input_vector(kf)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**Implementation in header:** [fixkalman.h:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-311) · [LMX adapter: math.lm2:1826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1826)

Source: [fixkalman.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-305) · [LMX adapter: math.lm2:1826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1826) · [fixkalman.h:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-311) · [LMX adapter: math.lm2:1826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1826)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:311 (fixkalman: kalman_get_input_vector)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-311) · [LMX adapter: math.lm2:1826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1826)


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

**Call shape [`kalman_get_observation_process_noise`](../math.lm2#L1793):**

```lm2
math\filter\fixkalman\kalman_get_observation_process_noise(input_kfm)
```

**Implementation in header:** [fixkalman.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-382) · [LMX adapter: math.lm2:1786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1786)

Source: [fixkalman.h:376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-376) · [LMX adapter: math.lm2:1786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1786) · [fixkalman.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-382) · [LMX adapter: math.lm2:1786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1786)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:382 (fixkalman: kalman_get_observation_process_noise)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-382) · [LMX adapter: math.lm2:1786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1786)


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

**Call shape [`kalman_get_observation_transformation`](../math.lm2#L1811):**

```lm2
math\filter\fixkalman\kalman_get_observation_transformation(input_kfm)
```

**Implementation in header:** [fixkalman.h:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-371) · [LMX adapter: math.lm2:1804](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1804)

Source: [fixkalman.h:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-365) · [LMX adapter: math.lm2:1804](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1804) · [fixkalman.h:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-371) · [LMX adapter: math.lm2:1804](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1804)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:371 (fixkalman: kalman_get_observation_transformation)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-371) · [LMX adapter: math.lm2:1804](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1804)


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

**Call shape [`kalman_get_observation_vector`](../math.lm2#L1800):**

```lm2
math\filter\fixkalman\kalman_get_observation_vector(input_kfm)
```

**Implementation in header:** [fixkalman.h:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-360) · [LMX adapter: math.lm2:1786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1786)

Source: [fixkalman.h:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-354) · [LMX adapter: math.lm2:1786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1786) · [fixkalman.h:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-360) · [LMX adapter: math.lm2:1786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1786)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:360 (fixkalman: kalman_get_observation_vector)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-360) · [LMX adapter: math.lm2:1786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1786)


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

**Call shape [`kalman_get_state_transition`](../math.lm2#L1854):**

```lm2
math\filter\fixkalman\kalman_get_state_transition(input_kf)
```

**Implementation in header:** [fixkalman.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-289) · [LMX adapter: math.lm2:1826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1826)

Source: [fixkalman.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-283) · [LMX adapter: math.lm2:1826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1826) · [fixkalman.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-289) · [LMX adapter: math.lm2:1826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1826)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:289 (fixkalman: kalman_get_state_transition)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-289) · [LMX adapter: math.lm2:1826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1826)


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

**Call shape [`kalman_get_state_transition_uc`](../math.lm2#L1894):**

```lm2
math\filter\fixkalman\kalman_get_state_transition_uc(input_kf)
```

**Implementation in header:** [fixkalman.h:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-573) · [LMX adapter: math.lm2:1887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1887)

Source: [fixkalman.h:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-567) · [LMX adapter: math.lm2:1887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1887) · [fixkalman.h:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-573) · [LMX adapter: math.lm2:1887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1887)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:573 (fixkalman: kalman_get_state_transition_uc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-573) · [LMX adapter: math.lm2:1887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1887)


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

**Call shape [`kalman_get_state_vector`](../math.lm2#L1861):**

```lm2
math\filter\fixkalman\kalman_get_state_vector(input_kf)
```

**Implementation in header:** [fixkalman.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-278) · [LMX adapter: math.lm2:1826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1826)

Source: [fixkalman.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-272) · [LMX adapter: math.lm2:1826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1826) · [fixkalman.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-278) · [LMX adapter: math.lm2:1826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1826)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:278 (fixkalman: kalman_get_state_vector)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-278) · [LMX adapter: math.lm2:1826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1826)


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

**Call shape [`kalman_get_state_vector_uc`](../math.lm2#L1901):**

```lm2
math\filter\fixkalman\kalman_get_state_vector_uc(input_kf)
```

**Implementation in header:** [fixkalman.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-562) · [LMX adapter: math.lm2:1887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1887)

Source: [fixkalman.h:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-556) · [LMX adapter: math.lm2:1887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1887) · [fixkalman.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-562) · [LMX adapter: math.lm2:1887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1887)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:562 (fixkalman: kalman_get_state_vector_uc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-562) · [LMX adapter: math.lm2:1887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1887)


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

**Call shape [`kalman_get_system_covariance`](../math.lm2#L1872):**

```lm2
math\filter\fixkalman\kalman_get_system_covariance(input_kf)
```

**Implementation in header:** [fixkalman.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-300) · [LMX adapter: math.lm2:1865](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1865)

Source: [fixkalman.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-294) · [LMX adapter: math.lm2:1865](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1865) · [fixkalman.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-300) · [LMX adapter: math.lm2:1865](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1865)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:300 (fixkalman: kalman_get_system_covariance)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-300) · [LMX adapter: math.lm2:1865](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1865)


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

**Call shape [`kalman_get_system_covariance_uc`](../math.lm2#L1912):**

```lm2
math\filter\fixkalman\kalman_get_system_covariance_uc(input_kf)
```

**Implementation in header:** [fixkalman.h:584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-584) · [LMX adapter: math.lm2:1905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1905)

Source: [fixkalman.h:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-578) · [LMX adapter: math.lm2:1905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1905) · [fixkalman.h:584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-584) · [LMX adapter: math.lm2:1905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1905)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:584 (fixkalman: kalman_get_system_covariance_uc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-584) · [LMX adapter: math.lm2:1905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1905)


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

**Call shape [`kalman_get_system_process_noise_uc`](../math.lm2#L1919):**

```lm2
math\filter\fixkalman\kalman_get_system_process_noise_uc(input_kf)
```

**Implementation in header:** [fixkalman.h:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-595) · [LMX adapter: math.lm2:1905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1905)

Source: [fixkalman.h:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-589) · [LMX adapter: math.lm2:1905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1905) · [fixkalman.h:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-595) · [LMX adapter: math.lm2:1905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1905)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:595 (fixkalman: kalman_get_system_process_noise_uc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-595) · [LMX adapter: math.lm2:1905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1905)


<a id="method-capi_56542ba728e14748"></a>
## `kalman_observation_initialize`

Sets the measurement vector

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kfm` | `const: @kalman16_observation_t` | [in] The Kalman Filter measurement structure to initialize |
| `num_states` | `uint_fast8_t` | [in] The number of states |
| `num_observations` | `uint_fast8_t` | [in] The number of observations |

**LMX result type:** `COLD_LEAF_NONNULL_void`.

```c
COLD LEAF NONNULL void kalman_observation_initialize ( kalman16_observation_t * const kfm , uint_fast8_t num_states , uint_fast8_t num_observations )
```

**Native result:** `COLD LEAF NONNULL void`.

**Call shape [`kalman_observation_initialize`](../math.lm2#L1635):**

```lm2
math\filter\fixkalman\kalman_observation_initialize(input_kfm input_num_states input_num_observations)
```

**C implementation:** [fixkalman.c:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-381)

Source: [fixkalman.h:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-344) · [LMX adapter: math.lm2:1625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1625) · [fixkalman.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-351) · [LMX adapter: math.lm2:1625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1625)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:351 (fixkalman: kalman_observation_initialize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-351) · [LMX adapter: math.lm2:1625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1625)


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

**Call shape [`kalman_predict`](../math.lm2#L1822):**

```lm2
math\filter\fixkalman\kalman_predict(input_kf)
```

<details>
<summary>Details from the library documentation</summary>

see: kalman_predict_x
see: kalman_predict_P

</details>

**Implementation in header:** [fixkalman.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-212) · [LMX adapter: math.lm2:1816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1816)

Source: [fixkalman.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-201) · [LMX adapter: math.lm2:1816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1816) · [fixkalman.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-212) · [LMX adapter: math.lm2:1816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1816)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:212 (fixkalman: kalman_predict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-212) · [LMX adapter: math.lm2:1816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1816)


<a id="method-capi_ec6b25e2fc8d4eb2"></a>
## `kalman_predict_P`

Performs the time update / prediction step of only the state covariance matrix

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `const: @kalman16_t` | [in] The Kalman Filter structure to predict with. |

**LMX result type:** `HOT_NONNULL_void`.

```c
HOT NONNULL void kalman_predict_P ( register kalman16_t * const kf )
```

**Native result:** `HOT NONNULL void`.

**Call shape [`kalman_predict_P`](../math.lm2#L1587):**

```lm2
math\filter\fixkalman\kalman_predict_P(input_kf)
```

<details>
<summary>Details from the library documentation</summary>

see: kalman_predict
see: kalman_predict_P_tuned

</details>

**C implementation:** [fixkalman.c:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-489)

Source: [fixkalman.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-177) · [LMX adapter: math.lm2:1581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1581) · [fixkalman.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-185) · [LMX adapter: math.lm2:1581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1581)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:185 (fixkalman: kalman_predict_P)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-185) · [LMX adapter: math.lm2:1581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1581)


<a id="method-capi_d6ec0fc5b0c5f488"></a>
## `kalman_predict_P_tuned`

Performs the time update / prediction step of only the state covariance matrix

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `const: @kalman16_t` | [in] The Kalman Filter structure to predict with. |
| `lambda` | `fix16_t` | Uncertainty tuning factor in (0, 1]; prediction divides the propagated covariance by lambda squared. † |

**LMX result type:** `HOT_NONNULL_void`.

```c
HOT NONNULL void kalman_predict_P_tuned ( register kalman16_t * const kf , fix16_t lambda )
```

**Native result:** `HOT NONNULL void`.

**Call shape [`kalman_predict_P_tuned`](../math.lm2#L1649):**

```lm2
math\filter\fixkalman\kalman_predict_P_tuned(input_kf input_lambda)
```

<details>
<summary>Details from the library documentation</summary>

see: kalman_predict_tuned
see: kalman_predict_P

</details>

**C implementation:** [fixkalman.c:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-580)

Source: [fixkalman.c:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-575) · [fixkalman.h:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-189) · [LMX adapter: math.lm2:1640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1640) · [fixkalman.h:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-197) · [LMX adapter: math.lm2:1640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1640)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:197 (fixkalman: kalman_predict_P_tuned)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-197) · [LMX adapter: math.lm2:1640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1640)


<a id="method-capi_cdb11c268f1cc102"></a>
## `kalman_predict_P_tuned_uc`

Performs the time update / prediction step of only the state covariance matrix

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `const: @kalman16_uc_t` | [in] The Kalman Filter structure to predict with. |
| `lambda` | `fix16_t` | Uncertainty tuning factor in (0, 1]; prediction divides the propagated covariance by lambda squared. † |

**LMX result type:** `HOT_NONNULL_void`.

```c
HOT NONNULL void kalman_predict_P_tuned_uc ( register kalman16_uc_t * const kf , fix16_t lambda )
```

**Native result:** `HOT NONNULL void`.

**Call shape [`kalman_predict_P_tuned_uc`](../math.lm2#L1697):**

```lm2
math\filter\fixkalman\kalman_predict_P_tuned_uc(input_kf input_lambda)
```

<details>
<summary>Details from the library documentation</summary>

see: kalman_predict_tuned_uc
see: kalman_predict_P_uc

</details>

**C implementation:** [fixkalman.c:637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-637)

Source: [fixkalman.c:632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-632) · [fixkalman.h:445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-445) · [LMX adapter: math.lm2:1688](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1688) · [fixkalman.h:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-453) · [LMX adapter: math.lm2:1688](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1688)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:453 (fixkalman: kalman_predict_P_tuned_uc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-453) · [LMX adapter: math.lm2:1688](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1688)


<a id="method-capi_6f6c1cb8184367ef"></a>
## `kalman_predict_P_uc`

Performs the time update / prediction step of only the state covariance matrix

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `const: @kalman16_uc_t` | [in] The Kalman Filter structure to predict with. |

**LMX result type:** `HOT_NONNULL_void`.

```c
HOT NONNULL void kalman_predict_P_uc ( register kalman16_uc_t * const kf )
```

**Native result:** `HOT NONNULL void`.

**Call shape [`kalman_predict_P_uc`](../math.lm2#L1614):**

```lm2
math\filter\fixkalman\kalman_predict_P_uc(input_kf)
```

<details>
<summary>Details from the library documentation</summary>

see: kalman_predict_uc
see: kalman_predict_P_tuned_uc

</details>

**C implementation:** [fixkalman.c:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-529)

Source: [fixkalman.h:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-422) · [LMX adapter: math.lm2:1608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1608) · [fixkalman.h:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-430) · [LMX adapter: math.lm2:1608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1608)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:430 (fixkalman: kalman_predict_P_uc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-430) · [LMX adapter: math.lm2:1608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1608)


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

**Call shape [`kalman_predict_tuned`](../math.lm2#L1725):**

```lm2
math\filter\fixkalman\kalman_predict_tuned(input_kf input_lambda)
```

<details>
<summary>Details from the library documentation</summary>

see: kalman_predict_x
see: kalman_predict_P_tuned

</details>

**Implementation in header:** [fixkalman.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-242) · [LMX adapter: math.lm2:1715](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1715)

Source: [fixkalman.h:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-231) · [LMX adapter: math.lm2:1715](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1715) · [fixkalman.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-242) · [LMX adapter: math.lm2:1715](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1715)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:242 (fixkalman: kalman_predict_tuned)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-242) · [LMX adapter: math.lm2:1715](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1715)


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

**Call shape [`kalman_predict_tuned_uc`](../math.lm2#L1767):**

```lm2
math\filter\fixkalman\kalman_predict_tuned_uc(input_kf input_lambda)
```

<details>
<summary>Details from the library documentation</summary>

see: kalman_predict_x
see: kalman_predict_P_tuned

</details>

**Implementation in header:** [fixkalman.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-526) · [LMX adapter: math.lm2:1757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1757)

Source: [fixkalman.h:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-515) · [LMX adapter: math.lm2:1757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1757) · [fixkalman.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-526) · [LMX adapter: math.lm2:1757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1757)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:526 (fixkalman: kalman_predict_tuned_uc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-526) · [LMX adapter: math.lm2:1757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1757)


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

**Call shape [`kalman_predict_uc`](../math.lm2#L1883):**

```lm2
math\filter\fixkalman\kalman_predict_uc(input_kf)
```

<details>
<summary>Details from the library documentation</summary>

see: kalman_predict_x
see: kalman_predict_P

</details>

**Implementation in header:** [fixkalman.h:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-468) · [LMX adapter: math.lm2:1877](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1877)

Source: [fixkalman.h:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-457) · [LMX adapter: math.lm2:1877](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1877) · [fixkalman.h:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-468) · [LMX adapter: math.lm2:1877](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1877)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:468 (fixkalman: kalman_predict_uc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-468) · [LMX adapter: math.lm2:1877](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1877)


<a id="method-capi_1f78aa14d54ea612"></a>
## `kalman_predict_x`

Performs the time update / prediction step of only the state vector

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `const: @kalman16_t` | [in] The Kalman Filter structure to predict with. |

**LMX result type:** `HOT_NONNULL_void`.

```c
HOT NONNULL void kalman_predict_x ( register kalman16_t * const kf )
```

**Native result:** `HOT NONNULL void`.

**Call shape [`kalman_predict_x`](../math.lm2#L1593):**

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

Source: [fixkalman.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-167) · [LMX adapter: math.lm2:1581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1581) · [fixkalman.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-175) · [LMX adapter: math.lm2:1581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1581)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:175 (fixkalman: kalman_predict_x)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-175) · [LMX adapter: math.lm2:1581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1581)


<a id="method-capi_9b3683e32df50868"></a>
## `kalman_predict_x_uc`

Performs the time update / prediction step of only the state vector

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kf` | `const: @kalman16_uc_t` | [in] The Kalman Filter structure to predict with. |

**LMX result type:** `HOT_NONNULL_void`.

```c
HOT NONNULL void kalman_predict_x_uc ( register kalman16_uc_t * const kf )
```

**Native result:** `HOT NONNULL void`.

**Call shape [`kalman_predict_x_uc`](../math.lm2#L1620):**

```lm2
math\filter\fixkalman\kalman_predict_x_uc(input_kf)
```

<details>
<summary>Details from the library documentation</summary>

see: kalman_predict_uc
see: kalman_predict_tuned_uc

</details>

**C implementation:** [fixkalman.c:439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-439)

Source: [fixkalman.h:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-401) · [LMX adapter: math.lm2:1608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1608) · [fixkalman.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-409) · [LMX adapter: math.lm2:1608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1608)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:409 (fixkalman: kalman_predict_x_uc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-409) · [LMX adapter: math.lm2:1608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1608)
