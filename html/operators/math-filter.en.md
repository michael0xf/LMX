# Filters

Filters — the libfixkalman library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\filter`.

A Kalman filter alternates state prediction with measurement correction. Set dimensions, state, transition matrix and covariances before the first step; controlled variants also use an input matrix and vector.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libfixkalman | [Help](../../docs/core_catalog/bindings/control_extra_fixkalman.help.lmx) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L1302) | Fixed-point Kalman filters with caller-owned matrices and explicit state dimensions. |

## Contents

- [Filter design](#purpose-design)
- [Signal processing](#purpose-processing)
- [State and options](#purpose-state)

<a id="purpose-design"></a>
## Filter design

| Arguments | Meaning and use |
| --- | --- |
| `kf`, `kfm` | Filter state and measurement description to initialize. |
| `num_states`, `num_inputs`, `num_observations` | State, control and observation vector lengths; they determine Q16.16 matrix dimensions. |

- [`math\filter\kalman_filter_initialize`](../../docs/core_catalog/bindings/math.lm2#L1322) — Initializes the Kalman Filter
- [`math\filter\kalman_filter_initialize_uc`](../../docs/core_catalog/bindings/math.lm2#L1309) — Initializes the Kalman Filter
- [`math\filter\kalman_observation_initialize`](../../docs/core_catalog/bindings/math.lm2#L1334) — Sets the measurement vector

<a id="purpose-processing"></a>
## Signal processing

Prediction advances the state and covariance to the next step. Correction combines that prediction with an observation vector and its error covariance.

| Arguments | Meaning and use |
| --- | --- |
| `kf` | Mutable filter state: `x` state vector, `A` transition, `P` covariance, `Q` process noise; controlled forms also use `B` and `u`. |
| `kfm` | Measurement model: vector `z`, observation matrix `H` and noise covariance `R`. |
| `deltaT`, `lambda` | Time-step interval and certainty-tuning factor; values use Q16.16. |

- [`math\filter\kalman_predict_x_uc`](../../docs/core_catalog/bindings/math.lm2#L1468) — Performs the time update / prediction step of only the state vector
- [`math\filter\kalman_predict_x`](../../docs/core_catalog/bindings/math.lm2#L1463) — Performs the time update / prediction step of only the state vector
- [`math\filter\kalman_predict_uc`](../../docs/core_catalog/bindings/math.lm2#L1458) — Performs the time update / prediction step.
- [`math\filter\kalman_predict_tuned_uc`](../../docs/core_catalog/bindings/math.lm2#L1382) — Performs the time update / prediction step.
- [`math\filter\kalman_predict_tuned`](../../docs/core_catalog/bindings/math.lm2#L1377) — Performs the time update / prediction step.
- [`math\filter\kalman_predict_P_uc`](../../docs/core_catalog/bindings/math.lm2#L1453) — Performs the time update / prediction step of only the state covariance matrix
- [`math\filter\kalman_predict_P_tuned_uc`](../../docs/core_catalog/bindings/math.lm2#L1372) — Performs the time update / prediction step of only the state covariance matrix
- [`math\filter\kalman_predict_P_tuned`](../../docs/core_catalog/bindings/math.lm2#L1367) — Performs the time update / prediction step of only the state covariance matrix
- [`math\filter\kalman_predict_P`](../../docs/core_catalog/bindings/math.lm2#L1448) — Performs the time update / prediction step of only the state covariance matrix
- [`math\filter\kalman_predict`](../../docs/core_catalog/bindings/math.lm2#L1443) — Performs the time update / prediction step.
- [`math\filter\kalman_cpredict_x_uc`](../../docs/core_catalog/bindings/math.lm2#L1356) — Performs the time update / prediction step of only the state vector with integration.
- [`math\filter\kalman_cpredict_uc`](../../docs/core_catalog/bindings/math.lm2#L1351) — Performs the continous-time filter time update / prediction step with integration.
- [`math\filter\kalman_cpredict_P_uc`](../../docs/core_catalog/bindings/math.lm2#L1346) — Performs the continuous-time time update / prediction step of only the state covariance matrix with integration.
- [`math\filter\kalman_correct_uc`](../../docs/core_catalog/bindings/math.lm2#L1484) — Performs the measurement update step.
- [`math\filter\kalman_correct`](../../docs/core_catalog/bindings/math.lm2#L1479) — Performs the measurement update step.

<a id="purpose-state"></a>
## State and options

Accessors return matrices stored inside the filter. Their lifetime follows the filter's lifetime, and modifying a matrix changes the data used by subsequent steps.

**Arguments:** `kf`, `kfm` — Filter or measurement model whose matrices are queried. Returned addresses refer to internal storage: editing those matrices changes the model.

- [`math\filter\kalman_get_system_process_noise_uc`](../../docs/core_catalog/bindings/math.lm2#L1438) — Gets a pointer to the system process noise vector.
- [`math\filter\kalman_get_observation_process_noise`](../../docs/core_catalog/bindings/math.lm2#L1494) — Gets a pointer to the process noise matrix R.
- [`math\filter\kalman_get_input_covariance`](../../docs/core_catalog/bindings/math.lm2#L1393) — Gets a pointer to the input covariance matrix P.
- [`math\filter\kalman_get_input_transition`](../../docs/core_catalog/bindings/math.lm2#L1398) — Gets a pointer to the input transition matrix B.
- [`math\filter\kalman_get_input_vector`](../../docs/core_catalog/bindings/math.lm2#L1403) — Gets a pointer to the input vector u.
- [`math\filter\kalman_get_observation_transformation`](../../docs/core_catalog/bindings/math.lm2#L1499) — Gets a pointer to the measurement transformation matrix H.
- [`math\filter\kalman_get_observation_vector`](../../docs/core_catalog/bindings/math.lm2#L1504) — Gets a pointer to the measurement vector z.
- [`math\filter\kalman_get_state_transition`](../../docs/core_catalog/bindings/math.lm2#L1408) — Gets a pointer to the state transition matrix A.
- [`math\filter\kalman_get_state_transition_uc`](../../docs/core_catalog/bindings/math.lm2#L1413) — Gets a pointer to the state transition matrix A.
- [`math\filter\kalman_get_state_vector`](../../docs/core_catalog/bindings/math.lm2#L1418) — Gets a pointer to the state vector x.
- [`math\filter\kalman_get_state_vector_uc`](../../docs/core_catalog/bindings/math.lm2#L1423) — Gets a pointer to the state vector x.
- [`math\filter\kalman_get_system_covariance`](../../docs/core_catalog/bindings/math.lm2#L1428) — Gets a pointer to the system covariance matrix P.
- [`math\filter\kalman_get_system_covariance_uc`](../../docs/core_catalog/bindings/math.lm2#L1433) — Gets a pointer to the system covariance matrix P.

<a id="example-capi_a9346de9013bf90a"></a>
### Example: `math\filter\kalman_get_state_vector`

Obtain the borrowed two-by-one state-vector matrix of an initialized filter.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: math\filter\fixkalman\prepared\kalman_get_state_vector(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `kf` | A live kalman16_t initialized for 2 states and 1 input; x has rows 2, columns 1, errors 0 and both fixed-point entries zero. |

Conditions of this example:

- Keep the filter alive; the returned pointer aliases kf.x and is not an allocated matrix copy. Admit mf16 layout and compare both alias identity and the two zero entries.

The example check expects: `1`.

[LMX example](../../docs/core_catalog/bindings/control_extra_fixkalman.help.lmx#L56) · [LMX test](../../docs/core_catalog/bindings/control_extra_fixkalman.help.lmx#L102)


[All operator groups](../operators.en.md)
