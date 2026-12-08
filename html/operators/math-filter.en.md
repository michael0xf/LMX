# Filters

Filters — the libfixkalman library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\filter`.

A Kalman filter alternates state prediction with measurement correction. Set dimensions, state, transition matrix and covariances before the first step; controlled variants also use an input matrix and vector.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libfixkalman | [Help](../../docs/core_catalog/bindings/control_extra_fixkalman.help.lm2) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L1442) | Fixed-point Kalman filters with caller-owned matrices and explicit state dimensions. |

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

- [`math\filter\kalman_filter_initialize`](../../docs/core_catalog/bindings/math.lm2#L1677)

  Initializes the Kalman Filter

  **Call shape [`kalman_filter_initialize`](../../docs/core_catalog/bindings/math.lm2#L1677):**

  ```lm2
  math\filter\fixkalman\kalman_filter_initialize(input_kf input_num_states input_num_inputs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixkalman.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-297)

  Source: [fixkalman.h:158](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L158) · [fixkalman.h:165](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_803c25066ae04fc5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_filter_initialize](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L165)

- [`math\filter\kalman_filter_initialize_uc`](../../docs/core_catalog/bindings/math.lm2#L1722)

  Initializes the Kalman Filter

  **Call shape [`kalman_filter_initialize_uc`](../../docs/core_catalog/bindings/math.lm2#L1722):**

  ```lm2
  math\filter\fixkalman\kalman_filter_initialize_uc(input_kf input_num_states)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixkalman.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-350)

  Source: [fixkalman.h:393](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L393) · [fixkalman.h:399](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L399)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_406ef932083b3559).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_filter_initialize_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L399)

- [`math\filter\kalman_observation_initialize`](../../docs/core_catalog/bindings/math.lm2#L1649)

  Sets the measurement vector

  **Call shape [`kalman_observation_initialize`](../../docs/core_catalog/bindings/math.lm2#L1649):**

  ```lm2
  math\filter\fixkalman\kalman_observation_initialize(input_kfm input_num_states input_num_observations)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixkalman.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-381)

  Source: [fixkalman.h:344](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L344) · [fixkalman.h:351](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L351)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_56542ba728e14748).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_observation_initialize](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L351)

<a id="purpose-processing"></a>
## Signal processing

Prediction advances the state and covariance to the next step. Correction combines that prediction with an observation vector and its error covariance.

| Arguments | Meaning and use |
| --- | --- |
| `kf` | Mutable filter state: `x` state vector, `A` transition, `P` covariance, `Q` process noise; controlled forms also use `B` and `u`. |
| `kfm` | Measurement model: vector `z`, observation matrix `H` and noise covariance `R`. |
| `deltaT`, `lambda` | Time-step interval and certainty-tuning factor; values use Q16.16. |

- [`math\filter\kalman_predict_x_uc`](../../docs/core_catalog/bindings/math.lm2#L1634)

  Performs the time update / prediction step of only the state vector

  **Call shape [`kalman_predict_x_uc`](../../docs/core_catalog/bindings/math.lm2#L1634):**

  ```lm2
  math\filter\fixkalman\kalman_predict_x_uc(input_kf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixkalman.c:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-439)

  Source: [fixkalman.h:401](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L401) · [fixkalman.h:409](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L409)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_9b3683e32df50868).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_predict_x_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L409)

- [`math\filter\kalman_predict_x`](../../docs/core_catalog/bindings/math.lm2#L1597)

  Performs the time update / prediction step of only the state vector

  **Call shape [`kalman_predict_x`](../../docs/core_catalog/bindings/math.lm2#L1597):**

  ```lm2
  math\filter\fixkalman\kalman_predict_x(input_kf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixkalman.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-406)

  Source: [fixkalman.h:167](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L167) · [fixkalman.h:175](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_1f78aa14d54ea612).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_predict_x](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L175)

- [`math\filter\kalman_predict_uc`](../../docs/core_catalog/bindings/math.lm2#L1893)

  Performs the time update / prediction step.

  **Call shape [`kalman_predict_uc`](../../docs/core_catalog/bindings/math.lm2#L1893):**

  ```lm2
  math\filter\fixkalman\kalman_predict_uc(input_kf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fixkalman.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-468)

  Source: [fixkalman.h:457](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L457) · [fixkalman.h:468](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L468)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_c4ea6901ad8e7cbc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_predict_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L468)

- [`math\filter\kalman_predict_tuned_uc`](../../docs/core_catalog/bindings/math.lm2#L1778)

  Performs the time update / prediction step.

  **Call shape [`kalman_predict_tuned_uc`](../../docs/core_catalog/bindings/math.lm2#L1778):**

  ```lm2
  math\filter\fixkalman\kalman_predict_tuned_uc(input_kf input_lambda)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fixkalman.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-526)

  Source: [fixkalman.h:515](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L515) · [fixkalman.h:526](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L526)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_8e2230a35053dee4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_predict_tuned_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L526)

- [`math\filter\kalman_predict_tuned`](../../docs/core_catalog/bindings/math.lm2#L1737)

  Performs the time update / prediction step.

  **Call shape [`kalman_predict_tuned`](../../docs/core_catalog/bindings/math.lm2#L1737):**

  ```lm2
  math\filter\fixkalman\kalman_predict_tuned(input_kf input_lambda)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fixkalman.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-242)

  Source: [fixkalman.h:231](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L231) · [fixkalman.h:242](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L242)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_3a8b7361528ed6cb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_predict_tuned](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L242)

- [`math\filter\kalman_predict_P_uc`](../../docs/core_catalog/bindings/math.lm2#L1628)

  Performs the time update / prediction step of only the state covariance matrix

  **Call shape [`kalman_predict_P_uc`](../../docs/core_catalog/bindings/math.lm2#L1628):**

  ```lm2
  math\filter\fixkalman\kalman_predict_P_uc(input_kf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixkalman.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-529)

  Source: [fixkalman.h:422](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L422) · [fixkalman.h:430](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L430)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_6f6c1cb8184367ef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_predict_P_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L430)

- [`math\filter\kalman_predict_P_tuned_uc`](../../docs/core_catalog/bindings/math.lm2#L1709)

  Performs the time update / prediction step of only the state covariance matrix

  **Call shape [`kalman_predict_P_tuned_uc`](../../docs/core_catalog/bindings/math.lm2#L1709):**

  ```lm2
  math\filter\fixkalman\kalman_predict_P_tuned_uc(input_kf input_lambda)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixkalman.c:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-637)

  Source: [fixkalman.c:632](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.c#L632) · [fixkalman.h:445](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L445)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_cdb11c268f1cc102).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_predict_P_tuned_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L453)

- [`math\filter\kalman_predict_P_tuned`](../../docs/core_catalog/bindings/math.lm2#L1662)

  Performs the time update / prediction step of only the state covariance matrix

  **Call shape [`kalman_predict_P_tuned`](../../docs/core_catalog/bindings/math.lm2#L1662):**

  ```lm2
  math\filter\fixkalman\kalman_predict_P_tuned(input_kf input_lambda)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixkalman.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-580)

  Source: [fixkalman.c:575](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.c#L575) · [fixkalman.h:189](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L189)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_d6ec0fc5b0c5f488).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_predict_P_tuned](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L197)

- [`math\filter\kalman_predict_P`](../../docs/core_catalog/bindings/math.lm2#L1591)

  Performs the time update / prediction step of only the state covariance matrix

  **Call shape [`kalman_predict_P`](../../docs/core_catalog/bindings/math.lm2#L1591):**

  ```lm2
  math\filter\fixkalman\kalman_predict_P(input_kf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixkalman.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-489)

  Source: [fixkalman.h:177](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L177) · [fixkalman.h:185](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L185)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_ec6b25e2fc8d4eb2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_predict_P](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L185)

- [`math\filter\kalman_predict`](../../docs/core_catalog/bindings/math.lm2#L1832)

  Performs the time update / prediction step.

  **Call shape [`kalman_predict`](../../docs/core_catalog/bindings/math.lm2#L1832):**

  ```lm2
  math\filter\fixkalman\kalman_predict(input_kf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fixkalman.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-212)

  Source: [fixkalman.h:201](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L201) · [fixkalman.h:212](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L212)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_22b5f42230814278).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_predict](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L212)

- [`math\filter\kalman_cpredict_x_uc`](../../docs/core_catalog/bindings/math.lm2#L1697)

  Performs the time update / prediction step of only the state vector with integration.

  **Call shape [`kalman_cpredict_x_uc`](../../docs/core_catalog/bindings/math.lm2#L1697):**

  ```lm2
  math\filter\fixkalman\kalman_cpredict_x_uc(input_kf input_deltaT)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixkalman.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-459)

  Source: [fixkalman.c:454](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.c#L454) · [fixkalman.h:411](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L411)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_faeecec4531fbf91).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_cpredict_x_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L420)

- [`math\filter\kalman_cpredict_uc`](../../docs/core_catalog/bindings/math.lm2#L1764)

  Performs the continous-time filter time update / prediction step with integration.

  **Call shape [`kalman_cpredict_uc`](../../docs/core_catalog/bindings/math.lm2#L1764):**

  ```lm2
  math\filter\fixkalman\kalman_cpredict_uc(input_kf input_deltaT)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fixkalman.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-496)

  Source: [fixkalman.h:485](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L485) · [fixkalman.h:496](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L496)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_e595a5d704518d8c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_cpredict_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L496)

- [`math\filter\kalman_cpredict_P_uc`](../../docs/core_catalog/bindings/math.lm2#L1690)

  Performs the continuous-time time update / prediction step of only the state covariance matrix with integration.

  **Call shape [`kalman_cpredict_P_uc`](../../docs/core_catalog/bindings/math.lm2#L1690):**

  ```lm2
  math\filter\fixkalman\kalman_cpredict_P_uc(input_kf input_deltaT)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixkalman.c:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-552)

  Source: [fixkalman.c:546](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.c#L546) · [fixkalman.h:432](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L432)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_01542b26020b10d1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_cpredict_P_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L441)

- [`math\filter\kalman_correct_uc`](../../docs/core_catalog/bindings/math.lm2#L1791)

  Performs the measurement update step.

  **Call shape [`kalman_correct_uc`](../../docs/core_catalog/bindings/math.lm2#L1791):**

  ```lm2
  math\filter\fixkalman\kalman_correct_uc(input_kf input_kfm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fixkalman.h:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-550)

  Source: [fixkalman.h:545](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L545) · [fixkalman.h:550](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L550)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_76a11ec9c25b371d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_correct_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L550)

- [`math\filter\kalman_correct`](../../docs/core_catalog/bindings/math.lm2#L1750)

  Performs the measurement update step.

  **Call shape [`kalman_correct`](../../docs/core_catalog/bindings/math.lm2#L1750):**

  ```lm2
  math\filter\fixkalman\kalman_correct(input_kf input_kfm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixkalman.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-680)

  Source: [fixkalman.c:675](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.c#L675) · [fixkalman.h:263](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L263)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_8740c90190cacdde).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_correct](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L268)

<a id="purpose-state"></a>
## State and options

Accessors return matrices stored inside the filter. Their lifetime follows the filter's lifetime, and modifying a matrix changes the data used by subsequent steps.

**Arguments:** `kf`, `kfm` — Filter or measurement model whose matrices are queried. Returned addresses refer to internal storage: editing those matrices changes the model.

- [`math\filter\kalman_get_system_process_noise_uc`](../../docs/core_catalog/bindings/math.lm2#L1929)

  Gets a pointer to the system process noise vector.

  **Result:** The process noise vector.

  **Call shape [`kalman_get_system_process_noise_uc`](../../docs/core_catalog/bindings/math.lm2#L1929):**

  ```lm2
  math\filter\fixkalman\kalman_get_system_process_noise_uc(input_kf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fixkalman.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-595)

  Source: [fixkalman.h:589](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L589) · [fixkalman.h:595](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L595)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_be261444cb0a1ffa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_get_system_process_noise_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L595)

- [`math\filter\kalman_get_observation_process_noise`](../../docs/core_catalog/bindings/math.lm2#L1803)

  Gets a pointer to the process noise matrix R.

  **Result:** The process noise matrix R.

  **Call shape [`kalman_get_observation_process_noise`](../../docs/core_catalog/bindings/math.lm2#L1803):**

  ```lm2
  math\filter\fixkalman\kalman_get_observation_process_noise(input_kfm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fixkalman.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-382)

  Source: [fixkalman.h:376](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L376) · [fixkalman.h:382](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L382)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_eb3263a178f10571).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_get_observation_process_noise](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L382)

- [`math\filter\kalman_get_input_covariance`](../../docs/core_catalog/bindings/math.lm2#L1843)

  Gets a pointer to the input covariance matrix P.

  **Result:** The input covariance matrix.

  **Call shape [`kalman_get_input_covariance`](../../docs/core_catalog/bindings/math.lm2#L1843):**

  ```lm2
  math\filter\fixkalman\kalman_get_input_covariance(input_kf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fixkalman.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-333)

  Source: [fixkalman.h:327](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L327) · [fixkalman.h:333](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L333)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_5cac032959d295bc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_get_input_covariance](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L333)

- [`math\filter\kalman_get_input_transition`](../../docs/core_catalog/bindings/math.lm2#L1850)

  Gets a pointer to the input transition matrix B.

  **Result:** The input transition matrix B.

  **Call shape [`kalman_get_input_transition`](../../docs/core_catalog/bindings/math.lm2#L1850):**

  ```lm2
  math\filter\fixkalman\kalman_get_input_transition(input_kf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fixkalman.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-322)

  Source: [fixkalman.h:316](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L316) · [fixkalman.h:322](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L322)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_0be482e1702e9ed3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_get_input_transition](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L322)

- [`math\filter\kalman_get_input_vector`](../../docs/core_catalog/bindings/math.lm2#L1857)

  Gets a pointer to the input vector u.

  **Result:** The input vector u.

  **Call shape [`kalman_get_input_vector`](../../docs/core_catalog/bindings/math.lm2#L1857):**

  ```lm2
  math\filter\fixkalman\kalman_get_input_vector(input_kf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fixkalman.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-311)

  Source: [fixkalman.h:305](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L305) · [fixkalman.h:311](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L311)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_dc9d63e9766d5445).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_get_input_vector](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L311)

- [`math\filter\kalman_get_observation_transformation`](../../docs/core_catalog/bindings/math.lm2#L1821)

  Gets a pointer to the measurement transformation matrix H.

  **Result:** The measurement transformation matrix H.

  **Call shape [`kalman_get_observation_transformation`](../../docs/core_catalog/bindings/math.lm2#L1821):**

  ```lm2
  math\filter\fixkalman\kalman_get_observation_transformation(input_kfm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fixkalman.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-371)

  Source: [fixkalman.h:365](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L365) · [fixkalman.h:371](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L371)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_5db71cdc219d6f46).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_get_observation_transformation](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L371)

- [`math\filter\kalman_get_observation_vector`](../../docs/core_catalog/bindings/math.lm2#L1810)

  Gets a pointer to the measurement vector z.

  **Result:** The measurement vector z.

  **Call shape [`kalman_get_observation_vector`](../../docs/core_catalog/bindings/math.lm2#L1810):**

  ```lm2
  math\filter\fixkalman\kalman_get_observation_vector(input_kfm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fixkalman.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-360)

  Source: [fixkalman.h:354](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L354) · [fixkalman.h:360](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L360)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_50c7ac983bcc3772).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_get_observation_vector](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L360)

- [`math\filter\kalman_get_state_transition`](../../docs/core_catalog/bindings/math.lm2#L1864)

  Gets a pointer to the state transition matrix A.

  **Result:** The state transition matrix A.

  **Call shape [`kalman_get_state_transition`](../../docs/core_catalog/bindings/math.lm2#L1864):**

  ```lm2
  math\filter\fixkalman\kalman_get_state_transition(input_kf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fixkalman.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-289)

  Source: [fixkalman.h:283](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L283) · [fixkalman.h:289](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L289)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_91cfaad17e702608).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_get_state_transition](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L289)

- [`math\filter\kalman_get_state_transition_uc`](../../docs/core_catalog/bindings/math.lm2#L1904)

  Gets a pointer to the state transition matrix A.

  **Result:** The state transition matrix A.

  **Call shape [`kalman_get_state_transition_uc`](../../docs/core_catalog/bindings/math.lm2#L1904):**

  ```lm2
  math\filter\fixkalman\kalman_get_state_transition_uc(input_kf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fixkalman.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-573)

  Source: [fixkalman.h:567](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L567) · [fixkalman.h:573](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L573)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_9bd284fa14da9058).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_get_state_transition_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L573)

- [`math\filter\kalman_get_state_vector`](../../docs/core_catalog/bindings/math.lm2#L1871)

  Gets a pointer to the state vector x.

  **Result:** The state vector x.

  **Call shape [`kalman_get_state_vector`](../../docs/core_catalog/bindings/math.lm2#L1871):**

  ```lm2
  math\filter\fixkalman\kalman_get_state_vector(input_kf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fixkalman.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-278)

  Source: [fixkalman.h:272](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L272) · [fixkalman.h:278](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L278)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_a9346de9013bf90a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_get_state_vector](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L278)

- [`math\filter\kalman_get_state_vector_uc`](../../docs/core_catalog/bindings/math.lm2#L1911)

  Gets a pointer to the state vector x.

  **Result:** The state vector x.

  **Call shape [`kalman_get_state_vector_uc`](../../docs/core_catalog/bindings/math.lm2#L1911):**

  ```lm2
  math\filter\fixkalman\kalman_get_state_vector_uc(input_kf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fixkalman.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-562)

  Source: [fixkalman.h:556](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L556) · [fixkalman.h:562](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L562)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_5a3c64675543ae11).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_get_state_vector_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L562)

- [`math\filter\kalman_get_system_covariance`](../../docs/core_catalog/bindings/math.lm2#L1882)

  Gets a pointer to the system covariance matrix P.

  **Result:** The system covariance matrix.

  **Call shape [`kalman_get_system_covariance`](../../docs/core_catalog/bindings/math.lm2#L1882):**

  ```lm2
  math\filter\fixkalman\kalman_get_system_covariance(input_kf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fixkalman.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-300)

  Source: [fixkalman.h:294](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L294) · [fixkalman.h:300](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L300)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_d2e869bc22b8ffa1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_get_system_covariance](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L300)

- [`math\filter\kalman_get_system_covariance_uc`](../../docs/core_catalog/bindings/math.lm2#L1922)

  Gets a pointer to the system covariance matrix P.

  **Result:** The system covariance matrix.

  **Call shape [`kalman_get_system_covariance_uc`](../../docs/core_catalog/bindings/math.lm2#L1922):**

  ```lm2
  math\filter\fixkalman\kalman_get_system_covariance_uc(input_kf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fixkalman.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-584)

  Source: [fixkalman.h:578](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L578) · [fixkalman.h:584](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L584)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_479e4bfcdc8e514b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [Repository: fixkalman: kalman_get_system_covariance_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L584)

<a id="example-capi_a9346de9013bf90a"></a>
### Call template: `math\filter\kalman_get_state_vector`

Obtain the borrowed two-by-one state-vector matrix of an initialized filter.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @math\filter\fixkalman\kalman16_t: kf
        return: @math\filter\fixkalman\LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16
        run:
            return: math\filter\kalman_get_state_vector(kf)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `kf` | A live kalman16_t initialized for 2 states and 1 input; x has rows 2, columns 1, errors 0 and both fixed-point entries zero. |

Conditions of this example:

- Keep the filter alive; the returned pointer aliases kf.x and is not an allocated matrix copy. Admit mf16 layout and compare both alias identity and the two zero entries.

The check observes the result and output data:

| Observation | Expected |
| --- | --- |
| Return 1 exactly when the returned native pointer aliases the kf.x subobject of the same initialized input filter. Preserve its borrowed lifetime. | `1` |
| Read rows from the returned matrix through its admitted native layout. | `2` |
| Read columns from the returned matrix through its admitted native layout. | `1` |
| Read the matrix error flags through the admitted native layout. | `0` |
| Read the first state coordinate as its raw Q16.16 signed value. | `0` |
| Read the second state coordinate as its raw Q16.16 signed value. | `0` |

[LMX example](../../docs/core_catalog/bindings/control_extra_fixkalman.help.lm2#L57) · [LMX test](../../docs/core_catalog/bindings/control_extra_fixkalman.help.lm2#L106)

Test execution status: `NOT_RUN`.
