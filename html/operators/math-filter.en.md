# Filters

Filters — the libfixkalman library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math.filter`.

A Kalman filter alternates state prediction with measurement correction. Set dimensions, state, transition matrix and covariances before the first step; controlled variants also use an input matrix and vector.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libfixkalman | [Help](../../docs/core_catalog/bindings/control_extra_fixkalman.help.lm2) · [Example](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L1443) | Fixed-point Kalman filters with caller-owned matrices and explicit state dimensions. |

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

- [`math.filter\kalman_filter_initialize`](../../docs/core_catalog/bindings/math.lm2#L1673)

  Initializes the Kalman Filter

  **Call shape [`kalman_filter_initialize`](../../docs/core_catalog/bindings/math.lm2#L1673):**

  ```lm2
  math.filter\fixkalman\kalman_filter_initialize(input_kf input_num_states input_num_inputs)
  ```

  **C implementation:** [fixkalman.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-297)

  Source: [fixkalman.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-158) · [LMX adapter: math.lm2:1664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1664) · [fixkalman.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-165) · [LMX adapter: math.lm2:1664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1664)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_803c25066ae04fc5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:165 (fixkalman: kalman_filter_initialize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-165) · [LMX adapter: math.lm2:1664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1664)

- [`math.filter\kalman_filter_initialize_uc`](../../docs/core_catalog/bindings/math.lm2#L1719)

  Initializes the Kalman Filter

  **Call shape [`kalman_filter_initialize_uc`](../../docs/core_catalog/bindings/math.lm2#L1719):**

  ```lm2
  math.filter\fixkalman\kalman_filter_initialize_uc(input_kf input_num_states)
  ```

  <a id="worked-capi_406ef932083b3559"></a>
  **LMX example · `kalman_filter_initialize_uc`**

  Call `kalman_filter_initialize_uc` only after a settings change.

  ```lm2
  if: settingsChanged
      math.filter\fixkalman\kalman_filter_initialize_uc(kf num_states)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  **C implementation:** [fixkalman.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-350)

  Source: [fixkalman.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-393) · [LMX adapter: math.lm2:1711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1711) · [fixkalman.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-399) · [LMX adapter: math.lm2:1711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1711)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_406ef932083b3559).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:399 (fixkalman: kalman_filter_initialize_uc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-399) · [LMX adapter: math.lm2:1711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1711)

- [`math.filter\kalman_observation_initialize`](../../docs/core_catalog/bindings/math.lm2#L1645)

  Sets the measurement vector

  **Call shape [`kalman_observation_initialize`](../../docs/core_catalog/bindings/math.lm2#L1645):**

  ```lm2
  math.filter\fixkalman\kalman_observation_initialize(input_kfm input_num_states input_num_observations)
  ```

  **C implementation:** [fixkalman.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-381)

  Source: [fixkalman.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-344) · [LMX adapter: math.lm2:1636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1636) · [fixkalman.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-351) · [LMX adapter: math.lm2:1636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1636)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_56542ba728e14748).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:351 (fixkalman: kalman_observation_initialize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-351) · [LMX adapter: math.lm2:1636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1636)

<a id="purpose-processing"></a>
## Signal processing

Prediction advances the state and covariance to the next step. Correction combines that prediction with an observation vector and its error covariance.

| Arguments | Meaning and use |
| --- | --- |
| `kf` | Mutable filter state: `x` state vector, `A` transition, `P` covariance, `Q` process noise; controlled forms also use `B` and `u`. |
| `kfm` | Measurement model: vector `z`, observation matrix `H` and noise covariance `R`. |
| `deltaT`, `lambda` | Time-step interval and certainty-tuning factor; values use Q16.16. |

- [`math.filter\kalman_predict_x_uc`](../../docs/core_catalog/bindings/math.lm2#L1631)

  Performs the time update / prediction step of only the state vector

  **Call shape [`kalman_predict_x_uc`](../../docs/core_catalog/bindings/math.lm2#L1631):**

  ```lm2
  math.filter\fixkalman\kalman_predict_x_uc(input_kf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: kalman_predict_uc
  see: kalman_predict_tuned_uc

  </details>

  **C implementation:** [fixkalman.c:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-439)

  Source: [fixkalman.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-401) · [LMX adapter: math.lm2:1619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1619) · [fixkalman.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-409) · [LMX adapter: math.lm2:1619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1619)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_9b3683e32df50868).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:409 (fixkalman: kalman_predict_x_uc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-409) · [LMX adapter: math.lm2:1619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1619)

- [`math.filter\kalman_predict_x`](../../docs/core_catalog/bindings/math.lm2#L1602)

  Performs the time update / prediction step of only the state vector

  **Call shape [`kalman_predict_x`](../../docs/core_catalog/bindings/math.lm2#L1602):**

  ```lm2
  math.filter\fixkalman\kalman_predict_x(input_kf)
  ```

  <a id="worked-capi_1f78aa14d54ea612"></a>
  **LMX example · `kalman_predict_x`**

  Count calls to `kalman_predict_x` while processing the next item.

  ```lm2
  if: hasItem
      math.filter\fixkalman\kalman_predict_x(kf)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  <details>
  <summary>Details from the library documentation</summary>

  see: kalman_predict
  see: kalman_predict_tuned

  </details>

  **C implementation:** [fixkalman.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-406)

  Source: [fixkalman.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-167) · [LMX adapter: math.lm2:1590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1590) · [fixkalman.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-175) · [LMX adapter: math.lm2:1590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1590)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_1f78aa14d54ea612).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:175 (fixkalman: kalman_predict_x)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-175) · [LMX adapter: math.lm2:1590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1590)

- [`math.filter\kalman_predict_uc`](../../docs/core_catalog/bindings/math.lm2#L1892)

  Performs the time update / prediction step.

  **Call shape [`kalman_predict_uc`](../../docs/core_catalog/bindings/math.lm2#L1892):**

  ```lm2
  math.filter\fixkalman\kalman_predict_uc(input_kf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: kalman_predict_x
  see: kalman_predict_P

  </details>

  **Implementation in header:** [fixkalman.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-468) · [LMX adapter: math.lm2:1886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1886)

  Source: [fixkalman.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-457) · [LMX adapter: math.lm2:1886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1886) · [fixkalman.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-468) · [LMX adapter: math.lm2:1886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1886)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_c4ea6901ad8e7cbc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:468 (fixkalman: kalman_predict_uc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-468) · [LMX adapter: math.lm2:1886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1886)

- [`math.filter\kalman_predict_tuned_uc`](../../docs/core_catalog/bindings/math.lm2#L1776)

  Performs the time update / prediction step.

  **Call shape [`kalman_predict_tuned_uc`](../../docs/core_catalog/bindings/math.lm2#L1776):**

  ```lm2
  math.filter\fixkalman\kalman_predict_tuned_uc(input_kf input_lambda)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: kalman_predict_x
  see: kalman_predict_P_tuned

  </details>

  **Implementation in header:** [fixkalman.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-526) · [LMX adapter: math.lm2:1766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1766)

  Source: [fixkalman.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-515) · [LMX adapter: math.lm2:1766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1766) · [fixkalman.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-526) · [LMX adapter: math.lm2:1766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1766)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_8e2230a35053dee4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:526 (fixkalman: kalman_predict_tuned_uc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-526) · [LMX adapter: math.lm2:1766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1766)

- [`math.filter\kalman_predict_tuned`](../../docs/core_catalog/bindings/math.lm2#L1734)

  Performs the time update / prediction step.

  **Call shape [`kalman_predict_tuned`](../../docs/core_catalog/bindings/math.lm2#L1734):**

  ```lm2
  math.filter\fixkalman\kalman_predict_tuned(input_kf input_lambda)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: kalman_predict_x
  see: kalman_predict_P_tuned

  </details>

  **Implementation in header:** [fixkalman.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-242) · [LMX adapter: math.lm2:1724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1724)

  Source: [fixkalman.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-231) · [LMX adapter: math.lm2:1724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1724) · [fixkalman.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-242) · [LMX adapter: math.lm2:1724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1724)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_3a8b7361528ed6cb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:242 (fixkalman: kalman_predict_tuned)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-242) · [LMX adapter: math.lm2:1724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1724)

- [`math.filter\kalman_predict_P_uc`](../../docs/core_catalog/bindings/math.lm2#L1625)

  Performs the time update / prediction step of only the state covariance matrix

  **Call shape [`kalman_predict_P_uc`](../../docs/core_catalog/bindings/math.lm2#L1625):**

  ```lm2
  math.filter\fixkalman\kalman_predict_P_uc(input_kf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: kalman_predict_uc
  see: kalman_predict_P_tuned_uc

  </details>

  **C implementation:** [fixkalman.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-529)

  Source: [fixkalman.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-422) · [LMX adapter: math.lm2:1619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1619) · [fixkalman.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-430) · [LMX adapter: math.lm2:1619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1619)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_6f6c1cb8184367ef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:430 (fixkalman: kalman_predict_P_uc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-430) · [LMX adapter: math.lm2:1619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1619)

- [`math.filter\kalman_predict_P_tuned_uc`](../../docs/core_catalog/bindings/math.lm2#L1706)

  Performs the time update / prediction step of only the state covariance matrix

  **Call shape [`kalman_predict_P_tuned_uc`](../../docs/core_catalog/bindings/math.lm2#L1706):**

  ```lm2
  math.filter\fixkalman\kalman_predict_P_tuned_uc(input_kf input_lambda)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: kalman_predict_tuned_uc
  see: kalman_predict_P_uc

  </details>

  **C implementation:** [fixkalman.c:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-637)

  Source: [fixkalman.c:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-632) · [fixkalman.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-445) · [LMX adapter: math.lm2:1697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1697)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_cdb11c268f1cc102).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:453 (fixkalman: kalman_predict_P_tuned_uc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-453) · [LMX adapter: math.lm2:1697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1697)

- [`math.filter\kalman_predict_P_tuned`](../../docs/core_catalog/bindings/math.lm2#L1659)

  Performs the time update / prediction step of only the state covariance matrix

  **Call shape [`kalman_predict_P_tuned`](../../docs/core_catalog/bindings/math.lm2#L1659):**

  ```lm2
  math.filter\fixkalman\kalman_predict_P_tuned(input_kf input_lambda)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: kalman_predict_tuned
  see: kalman_predict_P

  </details>

  **C implementation:** [fixkalman.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-580)

  Source: [fixkalman.c:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-575) · [fixkalman.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-189) · [LMX adapter: math.lm2:1650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1650)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_d6ec0fc5b0c5f488).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:197 (fixkalman: kalman_predict_P_tuned)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-197) · [LMX adapter: math.lm2:1650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1650)

- [`math.filter\kalman_predict_P`](../../docs/core_catalog/bindings/math.lm2#L1596)

  Performs the time update / prediction step of only the state covariance matrix

  **Call shape [`kalman_predict_P`](../../docs/core_catalog/bindings/math.lm2#L1596):**

  ```lm2
  math.filter\fixkalman\kalman_predict_P(input_kf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: kalman_predict
  see: kalman_predict_P_tuned

  </details>

  **C implementation:** [fixkalman.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-489)

  Source: [fixkalman.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-177) · [LMX adapter: math.lm2:1590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1590) · [fixkalman.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-185) · [LMX adapter: math.lm2:1590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1590)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_ec6b25e2fc8d4eb2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:185 (fixkalman: kalman_predict_P)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-185) · [LMX adapter: math.lm2:1590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1590)

- [`math.filter\kalman_predict`](../../docs/core_catalog/bindings/math.lm2#L1831)

  Performs the time update / prediction step.

  **Call shape [`kalman_predict`](../../docs/core_catalog/bindings/math.lm2#L1831):**

  ```lm2
  math.filter\fixkalman\kalman_predict(input_kf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: kalman_predict_x
  see: kalman_predict_P

  </details>

  **Implementation in header:** [fixkalman.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-212) · [LMX adapter: math.lm2:1825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1825)

  Source: [fixkalman.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-201) · [LMX adapter: math.lm2:1825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1825) · [fixkalman.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-212) · [LMX adapter: math.lm2:1825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1825)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_22b5f42230814278).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:212 (fixkalman: kalman_predict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-212) · [LMX adapter: math.lm2:1825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1825)

- [`math.filter\kalman_cpredict_x_uc`](../../docs/core_catalog/bindings/math.lm2#L1693)

  Performs the time update / prediction step of only the state vector with integration.

  **Call shape [`kalman_cpredict_x_uc`](../../docs/core_catalog/bindings/math.lm2#L1693):**

  ```lm2
  math.filter\fixkalman\kalman_cpredict_x_uc(input_kf input_deltaT)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Performs the time update / prediction step of only the state vector

  see: kalman_predict_uc
  see: kalman_predict_tuned_uc

  </details>

  **C implementation:** [fixkalman.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-459)

  Source: [fixkalman.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-454) · [fixkalman.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-411) · [LMX adapter: math.lm2:1678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1678)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_faeecec4531fbf91).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:420 (fixkalman: kalman_cpredict_x_uc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-420) · [LMX adapter: math.lm2:1678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1678)

- [`math.filter\kalman_cpredict_uc`](../../docs/core_catalog/bindings/math.lm2#L1762)

  Performs the continous-time filter time update / prediction step with integration.

  **Call shape [`kalman_cpredict_uc`](../../docs/core_catalog/bindings/math.lm2#L1762):**

  ```lm2
  math.filter\fixkalman\kalman_cpredict_uc(input_kf input_deltaT)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: kalman_predict_x
  see: kalman_predict_P

  </details>

  **Implementation in header:** [fixkalman.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-496) · [LMX adapter: math.lm2:1753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1753)

  Source: [fixkalman.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-485) · [LMX adapter: math.lm2:1753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1753) · [fixkalman.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-496) · [LMX adapter: math.lm2:1753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1753)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_e595a5d704518d8c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:496 (fixkalman: kalman_cpredict_uc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-496) · [LMX adapter: math.lm2:1753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1753)

- [`math.filter\kalman_cpredict_P_uc`](../../docs/core_catalog/bindings/math.lm2#L1686)

  Performs the continuous-time time update / prediction step of only the state covariance matrix with integration.

  **Call shape [`kalman_cpredict_P_uc`](../../docs/core_catalog/bindings/math.lm2#L1686):**

  ```lm2
  math.filter\fixkalman\kalman_cpredict_P_uc(input_kf input_deltaT)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Performs the time update / prediction step of only the state covariance matrix

  see: kalman_predict_uc
  see: kalman_predict_P_tuned_uc

  </details>

  **C implementation:** [fixkalman.c:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-552)

  Source: [fixkalman.c:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-546) · [fixkalman.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-432) · [LMX adapter: math.lm2:1678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1678)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_01542b26020b10d1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:441 (fixkalman: kalman_cpredict_P_uc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-441) · [LMX adapter: math.lm2:1678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1678)

- [`math.filter\kalman_correct_uc`](../../docs/core_catalog/bindings/math.lm2#L1790)

  Performs the measurement update step.

  **Call shape [`kalman_correct_uc`](../../docs/core_catalog/bindings/math.lm2#L1790):**

  ```lm2
  math.filter\fixkalman\kalman_correct_uc(input_kf input_kfm)
  ```

  **Implementation in header:** [fixkalman.h:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-550) · [LMX adapter: math.lm2:1781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1781)

  Source: [fixkalman.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-545) · [LMX adapter: math.lm2:1781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1781) · [fixkalman.h:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-550) · [LMX adapter: math.lm2:1781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1781)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_76a11ec9c25b371d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:550 (fixkalman: kalman_correct_uc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-550) · [LMX adapter: math.lm2:1781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1781)

- [`math.filter\kalman_correct`](../../docs/core_catalog/bindings/math.lm2#L1748)

  Performs the measurement update step.

  **Call shape [`kalman_correct`](../../docs/core_catalog/bindings/math.lm2#L1748):**

  ```lm2
  math.filter\fixkalman\kalman_correct(input_kf input_kfm)
  ```

  **C implementation:** [fixkalman.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-680)

  Source: [fixkalman.c:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=en#line-675) · [fixkalman.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-263) · [LMX adapter: math.lm2:1739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1739)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_8740c90190cacdde).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:268 (fixkalman: kalman_correct)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-268) · [LMX adapter: math.lm2:1739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1739)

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
          math.filter\fixkalman\kalman16_t: filter
          math.filter\fixkalman\kalman16_observation_t: observation
          math.filter\kalman_filter_initialize(@filter 1 0)
          math.filter\kalman_observation_initialize(@observation 1 1)
          filter\x\data[0][0] := 10 * LibFixMathNative\one()
          filter\P\data[0][0] := 4 * LibFixMathNative\one()
          observation\z\data[0][0] := 14 * LibFixMathNative\one()
          observation\H\data[0][0] := LibFixMathNative\one()
          observation\R\data[0][0] := 4 * LibFixMathNative\one()
          math.filter\kalman_correct(@filter @observation)
          Standard\assert(filter\x\errors = 0 && filter\P\errors = 0)
          Standard\assert(math.fabs(number\fixed\fix16_to_dbl(filter\x\data[0][0]) - 12) < 0.001)
          Standard\assert(math.fabs(number\fixed\fix16_to_dbl(filter\P\data[0][0]) - 2) < 0.001)
          Standard\puts("Kalman estimate = 12; variance = 2")
          return: 0
  ```

  After correction, the estimate is 12 and variance is 2 within 0.001 in Q16.16. Also check for matrix-operation errors.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_scalar_measurement_update.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_scalar_measurement_update.lm3&lang=en&ref=main#line-1)

<a id="purpose-state"></a>
## State and options

Accessors return matrices stored inside the filter. Their lifetime follows the filter's lifetime, and modifying a matrix changes the data used by subsequent steps.

**Arguments:** `kf`, `kfm` — Filter or measurement model whose matrices are queried. Returned addresses refer to internal storage: editing those matrices changes the model.

- [`math.filter\kalman_get_system_process_noise_uc`](../../docs/core_catalog/bindings/math.lm2#L1928)

  Gets a pointer to the system process noise vector.

  **Result:** The process noise vector.

  **Call shape [`kalman_get_system_process_noise_uc`](../../docs/core_catalog/bindings/math.lm2#L1928):**

  ```lm2
  math.filter\fixkalman\kalman_get_system_process_noise_uc(input_kf)
  ```

  **Implementation in header:** [fixkalman.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-595) · [LMX adapter: math.lm2:1914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1914)

  Source: [fixkalman.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-589) · [LMX adapter: math.lm2:1914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1914) · [fixkalman.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-595) · [LMX adapter: math.lm2:1914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1914)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_be261444cb0a1ffa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:595 (fixkalman: kalman_get_system_process_noise_uc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-595) · [LMX adapter: math.lm2:1914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1914)

- [`math.filter\kalman_get_observation_process_noise`](../../docs/core_catalog/bindings/math.lm2#L1802)

  Gets a pointer to the process noise matrix R.

  **Result:** The process noise matrix R.

  **Call shape [`kalman_get_observation_process_noise`](../../docs/core_catalog/bindings/math.lm2#L1802):**

  ```lm2
  math.filter\fixkalman\kalman_get_observation_process_noise(input_kfm)
  ```

  **Implementation in header:** [fixkalman.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-382) · [LMX adapter: math.lm2:1795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1795)

  Source: [fixkalman.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-376) · [LMX adapter: math.lm2:1795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1795) · [fixkalman.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-382) · [LMX adapter: math.lm2:1795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1795)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_eb3263a178f10571).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:382 (fixkalman: kalman_get_observation_process_noise)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-382) · [LMX adapter: math.lm2:1795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1795)

- [`math.filter\kalman_get_input_covariance`](../../docs/core_catalog/bindings/math.lm2#L1842)

  Gets a pointer to the input covariance matrix P.

  **Result:** The input covariance matrix.

  **Call shape [`kalman_get_input_covariance`](../../docs/core_catalog/bindings/math.lm2#L1842):**

  ```lm2
  math.filter\fixkalman\kalman_get_input_covariance(input_kf)
  ```

  **Implementation in header:** [fixkalman.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-333) · [LMX adapter: math.lm2:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1835)

  Source: [fixkalman.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-327) · [LMX adapter: math.lm2:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1835) · [fixkalman.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-333) · [LMX adapter: math.lm2:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1835)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_5cac032959d295bc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:333 (fixkalman: kalman_get_input_covariance)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-333) · [LMX adapter: math.lm2:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1835)

- [`math.filter\kalman_get_input_transition`](../../docs/core_catalog/bindings/math.lm2#L1849)

  Gets a pointer to the input transition matrix B.

  **Result:** The input transition matrix B.

  **Call shape [`kalman_get_input_transition`](../../docs/core_catalog/bindings/math.lm2#L1849):**

  ```lm2
  math.filter\fixkalman\kalman_get_input_transition(input_kf)
  ```

  **Implementation in header:** [fixkalman.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-322) · [LMX adapter: math.lm2:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1835)

  Source: [fixkalman.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-316) · [LMX adapter: math.lm2:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1835) · [fixkalman.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-322) · [LMX adapter: math.lm2:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1835)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_0be482e1702e9ed3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:322 (fixkalman: kalman_get_input_transition)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-322) · [LMX adapter: math.lm2:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1835)

- [`math.filter\kalman_get_input_vector`](../../docs/core_catalog/bindings/math.lm2#L1856)

  Gets a pointer to the input vector u.

  **Result:** The input vector u.

  **Call shape [`kalman_get_input_vector`](../../docs/core_catalog/bindings/math.lm2#L1856):**

  ```lm2
  math.filter\fixkalman\kalman_get_input_vector(input_kf)
  ```

  <a id="worked-capi_dc9d63e9766d5445"></a>
  **LMX example · `kalman_get_input_vector`**

  Save the address returned by `kalman_get_input_vector` and check it before accessing the data.

  ```lm2
  @math.filter\fixkalman\LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16: address := math.filter\fixkalman\kalman_get_input_vector(kf)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **Implementation in header:** [fixkalman.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-311) · [LMX adapter: math.lm2:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1835)

  Source: [fixkalman.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-305) · [LMX adapter: math.lm2:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1835) · [fixkalman.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-311) · [LMX adapter: math.lm2:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1835)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_dc9d63e9766d5445).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:311 (fixkalman: kalman_get_input_vector)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-311) · [LMX adapter: math.lm2:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1835)

- [`math.filter\kalman_get_observation_transformation`](../../docs/core_catalog/bindings/math.lm2#L1820)

  Gets a pointer to the measurement transformation matrix H.

  **Result:** The measurement transformation matrix H.

  **Call shape [`kalman_get_observation_transformation`](../../docs/core_catalog/bindings/math.lm2#L1820):**

  ```lm2
  math.filter\fixkalman\kalman_get_observation_transformation(input_kfm)
  ```

  **Implementation in header:** [fixkalman.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-371) · [LMX adapter: math.lm2:1813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1813)

  Source: [fixkalman.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-365) · [LMX adapter: math.lm2:1813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1813) · [fixkalman.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-371) · [LMX adapter: math.lm2:1813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1813)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_5db71cdc219d6f46).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:371 (fixkalman: kalman_get_observation_transformation)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-371) · [LMX adapter: math.lm2:1813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1813)

- [`math.filter\kalman_get_observation_vector`](../../docs/core_catalog/bindings/math.lm2#L1809)

  Gets a pointer to the measurement vector z.

  **Result:** The measurement vector z.

  **Call shape [`kalman_get_observation_vector`](../../docs/core_catalog/bindings/math.lm2#L1809):**

  ```lm2
  math.filter\fixkalman\kalman_get_observation_vector(input_kfm)
  ```

  **Implementation in header:** [fixkalman.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-360) · [LMX adapter: math.lm2:1795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1795)

  Source: [fixkalman.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-354) · [LMX adapter: math.lm2:1795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1795) · [fixkalman.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-360) · [LMX adapter: math.lm2:1795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1795)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_50c7ac983bcc3772).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:360 (fixkalman: kalman_get_observation_vector)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-360) · [LMX adapter: math.lm2:1795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1795)

- [`math.filter\kalman_get_state_transition`](../../docs/core_catalog/bindings/math.lm2#L1863)

  Gets a pointer to the state transition matrix A.

  **Result:** The state transition matrix A.

  **Call shape [`kalman_get_state_transition`](../../docs/core_catalog/bindings/math.lm2#L1863):**

  ```lm2
  math.filter\fixkalman\kalman_get_state_transition(input_kf)
  ```

  **Implementation in header:** [fixkalman.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-289) · [LMX adapter: math.lm2:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1835)

  Source: [fixkalman.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-283) · [LMX adapter: math.lm2:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1835) · [fixkalman.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-289) · [LMX adapter: math.lm2:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1835)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_91cfaad17e702608).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:289 (fixkalman: kalman_get_state_transition)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-289) · [LMX adapter: math.lm2:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1835)

- [`math.filter\kalman_get_state_transition_uc`](../../docs/core_catalog/bindings/math.lm2#L1903)

  Gets a pointer to the state transition matrix A.

  **Result:** The state transition matrix A.

  **Call shape [`kalman_get_state_transition_uc`](../../docs/core_catalog/bindings/math.lm2#L1903):**

  ```lm2
  math.filter\fixkalman\kalman_get_state_transition_uc(input_kf)
  ```

  **Implementation in header:** [fixkalman.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-573) · [LMX adapter: math.lm2:1896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1896)

  Source: [fixkalman.h:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-567) · [LMX adapter: math.lm2:1896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1896) · [fixkalman.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-573) · [LMX adapter: math.lm2:1896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1896)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_9bd284fa14da9058).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:573 (fixkalman: kalman_get_state_transition_uc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-573) · [LMX adapter: math.lm2:1896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1896)

- [`math.filter\kalman_get_state_vector`](../../docs/core_catalog/bindings/math.lm2#L1870)

  Gets a pointer to the state vector x.

  **Result:** The state vector x.

  **Call shape [`kalman_get_state_vector`](../../docs/core_catalog/bindings/math.lm2#L1870):**

  ```lm2
  math.filter\fixkalman\kalman_get_state_vector(input_kf)
  ```

  **Implementation in header:** [fixkalman.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-278) · [LMX adapter: math.lm2:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1835)

  Source: [fixkalman.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-272) · [LMX adapter: math.lm2:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1835) · [fixkalman.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-278) · [LMX adapter: math.lm2:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1835)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_a9346de9013bf90a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:278 (fixkalman: kalman_get_state_vector)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-278) · [LMX adapter: math.lm2:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1835)

- [`math.filter\kalman_get_state_vector_uc`](../../docs/core_catalog/bindings/math.lm2#L1910)

  Gets a pointer to the state vector x.

  **Result:** The state vector x.

  **Call shape [`kalman_get_state_vector_uc`](../../docs/core_catalog/bindings/math.lm2#L1910):**

  ```lm2
  math.filter\fixkalman\kalman_get_state_vector_uc(input_kf)
  ```

  **Implementation in header:** [fixkalman.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-562) · [LMX adapter: math.lm2:1896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1896)

  Source: [fixkalman.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-556) · [LMX adapter: math.lm2:1896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1896) · [fixkalman.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-562) · [LMX adapter: math.lm2:1896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1896)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_5a3c64675543ae11).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:562 (fixkalman: kalman_get_state_vector_uc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-562) · [LMX adapter: math.lm2:1896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1896)

- [`math.filter\kalman_get_system_covariance`](../../docs/core_catalog/bindings/math.lm2#L1881)

  Gets a pointer to the system covariance matrix P.

  **Result:** The system covariance matrix.

  **Call shape [`kalman_get_system_covariance`](../../docs/core_catalog/bindings/math.lm2#L1881):**

  ```lm2
  math.filter\fixkalman\kalman_get_system_covariance(input_kf)
  ```

  **Implementation in header:** [fixkalman.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-300) · [LMX adapter: math.lm2:1874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1874)

  Source: [fixkalman.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-294) · [LMX adapter: math.lm2:1874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1874) · [fixkalman.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-300) · [LMX adapter: math.lm2:1874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1874)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_d2e869bc22b8ffa1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:300 (fixkalman: kalman_get_system_covariance)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-300) · [LMX adapter: math.lm2:1874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1874)

- [`math.filter\kalman_get_system_covariance_uc`](../../docs/core_catalog/bindings/math.lm2#L1921)

  Gets a pointer to the system covariance matrix P.

  **Result:** The system covariance matrix.

  **Call shape [`kalman_get_system_covariance_uc`](../../docs/core_catalog/bindings/math.lm2#L1921):**

  ```lm2
  math.filter\fixkalman\kalman_get_system_covariance_uc(input_kf)
  ```

  **Implementation in header:** [fixkalman.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-584) · [LMX adapter: math.lm2:1914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1914)

  Source: [fixkalman.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-578) · [LMX adapter: math.lm2:1914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1914) · [fixkalman.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-584) · [LMX adapter: math.lm2:1914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1914)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_479e4bfcdc8e514b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter) · [C source: fixkalman.h:584 (fixkalman: kalman_get_system_covariance_uc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=en#line-584) · [LMX adapter: math.lm2:1914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1914)

<a id="example-capi_a9346de9013bf90a"></a>
### LMX example · `kalman_get_state_vector`

A Kalman filter tracks two quantities such as position and velocity. Both estimates start at zero.

```lm2
CurrentEstimate:
    @math.filter\fixkalman\kalman16_t: filter
    return: @math.filter\fixkalman\LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16
    run:
        return: math.filter\fixkalman\kalman_get_state_vector(filter)
```

The result points to a two-element column inside the filter. Keep the filter alive while reading it. Copy the values to preserve an earlier estimate.

[`kalman_get_state_vector`](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#method-capi_a9346de9013bf90a) · [Reference inputs](../../docs/core_catalog/bindings/control_extra_fixkalman.help.lm2#L63) · [Call check](../../docs/core_catalog/bindings/control_extra_fixkalman.help.lm2#L119)

**Practical examples**

- [A scalar Kalman measurement update](../../docs/core_catalog/bindings/help/control_extra_fixkalman.md#scenario-more_science_scalar_measurement_update)
