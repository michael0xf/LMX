# Filters

Filters — the libfixkalman library.

[All operator groups](../operators.en.md)

Group: `math\filter`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| libfixkalman | [Help](../../docs/core_catalog/bindings/control_extra_fixkalman.help.lmx) | [Adapters](../../docs/core_catalog/bindings/control_extra_fixkalman.lm3) | [Catalog](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx) |

## Contents

- [Filter design](#purpose-design)
- [Signal processing](#purpose-processing)
- [State and options](#purpose-state)

<a id="purpose-design"></a>
## Filter design

- [`math\filter\kalman_filter_initialize`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L46) — Initializes the Kalman Filter
- [`math\filter\kalman_filter_initialize_uc`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L47) — Initializes the Kalman Filter
- [`math\filter\kalman_observation_initialize`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L61) — Sets the measurement vector

<a id="purpose-processing"></a>
## Signal processing

- [`math\filter\kalman_get_observation_process_noise`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L51) — Gets a pointer to the process noise matrix R.
- [`math\filter\kalman_get_system_process_noise_uc`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L60) — Gets a pointer to the system process noise vector.

<a id="purpose-state"></a>
## State and options

- [`math\filter\kalman_correct`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L41) — Performs the measurement update step.
- [`math\filter\kalman_correct_uc`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L42) — Performs the measurement update step.
- [`math\filter\kalman_cpredict_P_uc`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L43) — Performs the continuous-time time update / prediction step of only the state covariance matrix with integration.
- [`math\filter\kalman_cpredict_uc`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L44) — Performs the continous-time filter time update / prediction step with integration.
- [`math\filter\kalman_cpredict_x_uc`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L45) — Performs the time update / prediction step of only the state vector with integration.
- [`math\filter\kalman_get_input_covariance`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L48) — Gets a pointer to the input covariance matrix P.
- [`math\filter\kalman_get_input_transition`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L49) — Gets a pointer to the input transition matrix B.
- [`math\filter\kalman_get_input_vector`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L50) — Gets a pointer to the input vector u.
- [`math\filter\kalman_get_observation_transformation`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L52) — Gets a pointer to the measurement transformation matrix H.
- [`math\filter\kalman_get_observation_vector`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L53) — Gets a pointer to the measurement vector z.
- [`math\filter\kalman_get_state_transition`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L54) — Gets a pointer to the state transition matrix A.
- [`math\filter\kalman_get_state_transition_uc`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L55) — Gets a pointer to the state transition matrix A.
- [`math\filter\kalman_get_state_vector`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L56) — Gets a pointer to the state vector x.
- [`math\filter\kalman_get_state_vector_uc`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L57) — Gets a pointer to the state vector x.
- [`math\filter\kalman_get_system_covariance`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L58) — Gets a pointer to the system covariance matrix P.
- [`math\filter\kalman_get_system_covariance_uc`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L59) — Gets a pointer to the system covariance matrix P.
- [`math\filter\kalman_predict`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L62) — Performs the time update / prediction step.
- [`math\filter\kalman_predict_P`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L63) — Performs the time update / prediction step of only the state covariance matrix
- [`math\filter\kalman_predict_P_tuned`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L64) — Performs the time update / prediction step of only the state covariance matrix
- [`math\filter\kalman_predict_P_tuned_uc`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L65) — Performs the time update / prediction step of only the state covariance matrix
- [`math\filter\kalman_predict_P_uc`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L66) — Performs the time update / prediction step of only the state covariance matrix
- [`math\filter\kalman_predict_tuned`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L67) — Performs the time update / prediction step.
- [`math\filter\kalman_predict_tuned_uc`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L68) — Performs the time update / prediction step.
- [`math\filter\kalman_predict_uc`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L69) — Performs the time update / prediction step.
- [`math\filter\kalman_predict_x`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L70) — Performs the time update / prediction step of only the state vector
- [`math\filter\kalman_predict_x_uc`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L71) — Performs the time update / prediction step of only the state vector

<a id="example-capi_a9346de9013bf90a"></a>
### Example: `math\filter\kalman_get_state_vector`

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
| `kf` | A live kalman16_t initialized for 2 states and 1 input; x has rows 2, columns 1, errors 0 and both fixed-point entries zero. |

Conditions of this example:

- Keep the filter alive; the returned pointer aliases kf.x and is not an allocated matrix copy. Admit mf16 layout and compare both alias identity and the two zero entries.

The example check expects: `1`.

[Example and result check](../../docs/core_catalog/bindings/control_extra_fixkalman.help.lmx)

[All operator groups](../operators.en.md)
