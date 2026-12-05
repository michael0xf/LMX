# Filters

[All operator groups](../operators.en.md)

Group: `math\filter`.

<a id="library-control-extra-fixkalman"></a>
## fixkalman

Fixed-point Kalman filters with caller-owned matrices and explicit state dimensions. Getter pointers borrow matrix storage inside the filter and must not be freed independently.

[Library help](../../docs/core_catalog/bindings/control_extra_fixkalman.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/control_extra_fixkalman.lm3) · [Operation catalog](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx)

### Example

Obtain the borrowed two-by-one state-vector matrix of an initialized filter.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_control_extra_fixkalman\capi_a9346de9013bf90a(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `kf` | A live kalman16\_t initialized for 2 states and 1 input; x has rows 2, columns 1, errors 0 and both fixed-point entries zero. |

Conditions of this example:

- Keep the filter alive; the returned pointer aliases kf.x and is not an allocated matrix copy. Admit mf16 layout and compare both alias identity and the two zero entries.

The example check expects: `1`.

[Example, result check and source references](../../docs/core_catalog/bindings/control_extra_fixkalman.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`math\filter\kalman_correct`](../../third_party/lmx_c99_compact/vendor/fixkalman/fixkalman.h#L268) | Performs the measurement update step. `HOT NONNULL void kalman_correct ( kalman16_t * kf , kalman16_observation_t * kfm )` |
| [`math\filter\kalman_correct_uc`](../../third_party/lmx_c99_compact/vendor/fixkalman/fixkalman.h#L550) | Performs the measurement update step. `HOT NONNULL STATIC_INLINE void kalman_correct_uc ( kalman16_uc_t * kf , kalman16_observation_t * kfm )` |
| [`math\filter\kalman_cpredict_P_uc`](../../third_party/lmx_c99_compact/vendor/fixkalman/fixkalman.h#L441) | Performs the continuous-time time update / prediction step of only the state covariance matrix with integration. `HOT NONNULL void kalman_cpredict_P_uc ( register kalman16_uc_t * const kf , register fix16_t deltaT )` |
| [`math\filter\kalman_cpredict_uc`](../../third_party/lmx_c99_compact/vendor/fixkalman/fixkalman.h#L496) | Performs the continous-time filter time update / prediction step with integration. `NONNULL EXTERN_INLINE_KALMAN void kalman_cpredict_uc ( kalman16_uc_t * kf , register fix16_t deltaT )` |
| [`math\filter\kalman_cpredict_x_uc`](../../third_party/lmx_c99_compact/vendor/fixkalman/fixkalman.h#L420) | Performs the time update / prediction step of only the state vector with integration. `HOT NONNULL void kalman_cpredict_x_uc ( register kalman16_uc_t * const kf , register fix16_t deltaT )` |
| [`math\filter\kalman_filter_initialize`](../../third_party/lmx_c99_compact/vendor/fixkalman/fixkalman.h#L165) | Initializes the Kalman Filter `COLD NONNULL void kalman_filter_initialize ( kalman16_t * const kf , uint_fast8_t num_states , uint_fast8_t num_inputs )` |
| [`math\filter\kalman_filter_initialize_uc`](../../third_party/lmx_c99_compact/vendor/fixkalman/fixkalman.h#L399) | Initializes the Kalman Filter `COLD NONNULL void kalman_filter_initialize_uc ( kalman16_uc_t * const kf , uint_fast8_t num_states )` |
| [`math\filter\kalman_get_input_covariance`](../../third_party/lmx_c99_compact/vendor/fixkalman/fixkalman.h#L333) | Gets a pointer to the input covariance matrix P. `LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_input_covariance ( kalman16_t * kf )` |
| [`math\filter\kalman_get_input_transition`](../../third_party/lmx_c99_compact/vendor/fixkalman/fixkalman.h#L322) | Gets a pointer to the input transition matrix B. `LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_input_transition ( kalman16_t * kf )` |
| [`math\filter\kalman_get_input_vector`](../../third_party/lmx_c99_compact/vendor/fixkalman/fixkalman.h#L311) | Gets a pointer to the input vector u. `LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_input_vector ( kalman16_t * kf )` |
| [`math\filter\kalman_get_observation_process_noise`](../../third_party/lmx_c99_compact/vendor/fixkalman/fixkalman.h#L382) | Gets a pointer to the process noise matrix R. `LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_observation_process_noise ( kalman16_observation_t * kfm )` |
| [`math\filter\kalman_get_observation_transformation`](../../third_party/lmx_c99_compact/vendor/fixkalman/fixkalman.h#L371) | Gets a pointer to the measurement transformation matrix H. `RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_observation_transformation ( kalman16_observation_t * kfm )` |
| [`math\filter\kalman_get_observation_vector`](../../third_party/lmx_c99_compact/vendor/fixkalman/fixkalman.h#L360) | Gets a pointer to the measurement vector z. `LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_observation_vector ( kalman16_observation_t * kfm )` |
| [`math\filter\kalman_get_state_transition`](../../third_party/lmx_c99_compact/vendor/fixkalman/fixkalman.h#L289) | Gets a pointer to the state transition matrix A. `LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_state_transition ( kalman16_t * kf )` |
| [`math\filter\kalman_get_state_transition_uc`](../../third_party/lmx_c99_compact/vendor/fixkalman/fixkalman.h#L573) | Gets a pointer to the state transition matrix A. `LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_state_transition_uc ( kalman16_uc_t * kf )` |
| [`math\filter\kalman_get_state_vector`](../../third_party/lmx_c99_compact/vendor/fixkalman/fixkalman.h#L278) | Gets a pointer to the state vector x. `LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_state_vector ( kalman16_t * kf )` |
| [`math\filter\kalman_get_state_vector_uc`](../../third_party/lmx_c99_compact/vendor/fixkalman/fixkalman.h#L562) | Gets a pointer to the state vector x. `LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_state_vector_uc ( kalman16_uc_t * kf )` |
| [`math\filter\kalman_get_system_covariance`](../../third_party/lmx_c99_compact/vendor/fixkalman/fixkalman.h#L300) | Gets a pointer to the system covariance matrix P. `LEAF RETURNS_NONNULL NONNULL PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_system_covariance ( kalman16_t * kf )` |
| [`math\filter\kalman_get_system_covariance_uc`](../../third_party/lmx_c99_compact/vendor/fixkalman/fixkalman.h#L584) | Gets a pointer to the system covariance matrix P. `LEAF RETURNS_NONNULL NONNULL PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_system_covariance_uc ( kalman16_uc_t * kf )` |
| [`math\filter\kalman_get_system_process_noise_uc`](../../third_party/lmx_c99_compact/vendor/fixkalman/fixkalman.h#L595) | Gets a pointer to the system process noise vector. `LEAF RETURNS_NONNULL NONNULL PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_system_process_noise_uc ( kalman16_uc_t * kf )` |
| [`math\filter\kalman_observation_initialize`](../../third_party/lmx_c99_compact/vendor/fixkalman/fixkalman.h#L351) | Sets the measurement vector `COLD LEAF NONNULL void kalman_observation_initialize ( kalman16_observation_t * const kfm , uint_fast8_t num_states , uint_fast8_t num_observations )` |
| [`math\filter\kalman_predict`](../../third_party/lmx_c99_compact/vendor/fixkalman/fixkalman.h#L212) | Performs the time update / prediction step. `HOT NONNULL EXTERN_INLINE_KALMAN void kalman_predict ( kalman16_t * kf )` |
| [`math\filter\kalman_predict_P`](../../third_party/lmx_c99_compact/vendor/fixkalman/fixkalman.h#L185) | Performs the time update / prediction step of only the state covariance matrix `HOT NONNULL void kalman_predict_P ( register kalman16_t * const kf )` |
| [`math\filter\kalman_predict_P_tuned`](../../third_party/lmx_c99_compact/vendor/fixkalman/fixkalman.h#L197) | Performs the time update / prediction step of only the state covariance matrix `HOT NONNULL void kalman_predict_P_tuned ( register kalman16_t * const kf , fix16_t lambda )` |
| [`math\filter\kalman_predict_P_tuned_uc`](../../third_party/lmx_c99_compact/vendor/fixkalman/fixkalman.h#L453) | Performs the time update / prediction step of only the state covariance matrix `HOT NONNULL void kalman_predict_P_tuned_uc ( register kalman16_uc_t * const kf , fix16_t lambda )` |
| [`math\filter\kalman_predict_P_uc`](../../third_party/lmx_c99_compact/vendor/fixkalman/fixkalman.h#L430) | Performs the time update / prediction step of only the state covariance matrix `HOT NONNULL void kalman_predict_P_uc ( register kalman16_uc_t * const kf )` |
| [`math\filter\kalman_predict_tuned`](../../third_party/lmx_c99_compact/vendor/fixkalman/fixkalman.h#L242) | Performs the time update / prediction step. `HOT NONNULL EXTERN_INLINE_KALMAN void kalman_predict_tuned ( kalman16_t * kf , fix16_t lambda )` |
| [`math\filter\kalman_predict_tuned_uc`](../../third_party/lmx_c99_compact/vendor/fixkalman/fixkalman.h#L526) | Performs the time update / prediction step. `HOT NONNULL EXTERN_INLINE_KALMAN void kalman_predict_tuned_uc ( kalman16_uc_t * kf , fix16_t lambda )` |
| [`math\filter\kalman_predict_uc`](../../third_party/lmx_c99_compact/vendor/fixkalman/fixkalman.h#L468) | Performs the time update / prediction step. `NONNULL EXTERN_INLINE_KALMAN void kalman_predict_uc ( kalman16_uc_t * kf )` |
| [`math\filter\kalman_predict_x`](../../third_party/lmx_c99_compact/vendor/fixkalman/fixkalman.h#L175) | Performs the time update / prediction step of only the state vector `HOT NONNULL void kalman_predict_x ( register kalman16_t * const kf )` |
| [`math\filter\kalman_predict_x_uc`](../../third_party/lmx_c99_compact/vendor/fixkalman/fixkalman.h#L409) | Performs the time update / prediction step of only the state vector `HOT NONNULL void kalman_predict_x_uc ( register kalman16_uc_t * const kf )` |

[All operator groups](../operators.en.md)
