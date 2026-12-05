# Filters

Filters — the libfixkalman library.

[All operator groups](../operators.en.md)

Group: `math\filter`.

A Kalman filter alternates state prediction with measurement correction. Set dimensions, state, transition matrix and covariances before the first step; controlled variants also use an input matrix and vector.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libfixkalman | [Help](../../docs/core_catalog/bindings/control_extra_fixkalman.help.lmx) | [Adapters](../../docs/core_catalog/bindings/control_extra_fixkalman.lm3) | Fixed-point Kalman filters with caller-owned matrices and explicit state dimensions. |

## Contents

- [Filter design](#purpose-design)
- [Signal processing](#purpose-processing)
- [State and options](#purpose-state)

<a id="purpose-design"></a>
## Filter design

- `math\filter\kalman_filter_initialize` — Initializes the Kalman Filter
- `math\filter\kalman_filter_initialize_uc` — Initializes the Kalman Filter
- `math\filter\kalman_observation_initialize` — Sets the measurement vector

<a id="purpose-processing"></a>
## Signal processing

Prediction advances the state and covariance to the next step. Correction combines that prediction with an observation vector and its error covariance.

- `math\filter\kalman_predict_x_uc` — Performs the time update / prediction step of only the state vector
- `math\filter\kalman_predict_x` — Performs the time update / prediction step of only the state vector
- `math\filter\kalman_predict_uc` — Performs the time update / prediction step.
- `math\filter\kalman_predict_tuned_uc` — Performs the time update / prediction step.
- `math\filter\kalman_predict_tuned` — Performs the time update / prediction step.
- `math\filter\kalman_predict_P_uc` — Performs the time update / prediction step of only the state covariance matrix
- `math\filter\kalman_predict_P_tuned_uc` — Performs the time update / prediction step of only the state covariance matrix
- `math\filter\kalman_predict_P_tuned` — Performs the time update / prediction step of only the state covariance matrix
- `math\filter\kalman_predict_P` — Performs the time update / prediction step of only the state covariance matrix
- `math\filter\kalman_predict` — Performs the time update / prediction step.
- `math\filter\kalman_cpredict_x_uc` — Performs the time update / prediction step of only the state vector with integration.
- `math\filter\kalman_cpredict_uc` — Performs the continous-time filter time update / prediction step with integration.
- `math\filter\kalman_cpredict_P_uc` — Performs the continuous-time time update / prediction step of only the state covariance matrix with integration.
- `math\filter\kalman_correct_uc` — Performs the measurement update step.
- `math\filter\kalman_correct` — Performs the measurement update step.

<a id="purpose-state"></a>
## State and options

Accessors return matrices stored inside the filter. Their lifetime follows the filter's lifetime, and modifying a matrix changes the data used by subsequent steps.

- `math\filter\kalman_get_system_process_noise_uc` — Gets a pointer to the system process noise vector.
- `math\filter\kalman_get_observation_process_noise` — Gets a pointer to the process noise matrix R.
- `math\filter\kalman_get_input_covariance` — Gets a pointer to the input covariance matrix P.
- `math\filter\kalman_get_input_transition` — Gets a pointer to the input transition matrix B.
- `math\filter\kalman_get_input_vector` — Gets a pointer to the input vector u.
- `math\filter\kalman_get_observation_transformation` — Gets a pointer to the measurement transformation matrix H.
- `math\filter\kalman_get_observation_vector` — Gets a pointer to the measurement vector z.
- `math\filter\kalman_get_state_transition` — Gets a pointer to the state transition matrix A.
- `math\filter\kalman_get_state_transition_uc` — Gets a pointer to the state transition matrix A.
- `math\filter\kalman_get_state_vector` — Gets a pointer to the state vector x.
- `math\filter\kalman_get_state_vector_uc` — Gets a pointer to the state vector x.
- `math\filter\kalman_get_system_covariance` — Gets a pointer to the system covariance matrix P.
- `math\filter\kalman_get_system_covariance_uc` — Gets a pointer to the system covariance matrix P.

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

[LMX example](../../docs/core_catalog/bindings/control_extra_fixkalman.help.lmx#L54) · [LMX test](../../docs/core_catalog/bindings/control_extra_fixkalman.help.lmx#L101)


[All operator groups](../operators.en.md)
