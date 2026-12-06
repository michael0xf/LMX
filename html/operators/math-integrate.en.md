# Numerical integration

Numerical integration — the CQUADPACK, Sparse Grid HW and Stroud Rule libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\integrate`.

Choose the integration region and weight before selecting a quadrature rule or adaptive algorithm. Nodes and weights define a weighted sum of function values; an adaptive method also refines the partition using an error estimate.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| CQUADPACK | [Help](../../docs/core_catalog/bindings/base_cquadpack.help.lm2) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L2704) | Numerical integration with adaptive subdivision and weight functions. |
| Sparse Grid HW | [Help](../../docs/core_catalog/bindings/base_sparse_grid_hw.help.lm2) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L3610) | Clenshaw-Curtis and other sparse-grid rules for multivariate quadrature. |
| Stroud Rule | [Help](../../docs/core_catalog/bindings/base_stroud_rule.help.lm2) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L4410) | Multidimensional numerical integration and region volumes. |

## Contents

- [Regions with weight functions](#purpose-weighted-regions)
- [Polygons and polyhedra](#purpose-polygons)
- [One-dimensional and composite quadratures](#purpose-quadrature)
- [Spheres, balls and ellipsoids](#purpose-sphere-ball)
- [Simplexes, triangles and tetrahedra](#purpose-simplex)
- [Rectangular regions](#purpose-box)
- [Disks, annuli, cones and tori](#purpose-round-regions)
- [Quadrature rules, nodes and weights](#purpose-gauss)
- [Sparse grids](#purpose-sparse)
- [Adaptive integration](#purpose-adaptive)
- [Moments, monomials and exact integrals](#purpose-moments)
- [Numeric support operations](#purpose-utilities)

<a id="purpose-weighted-regions"></a>
## Regions with weight functions

The weight is part of the integral's definition. Use a rule and region designed for the selected exponential or other specified weight.

| Arguments | Meaning and use |
| --- | --- |
| `n`, `o` | Domain dimension and quadrature node count. |
| `x`, `w` | Output nodes (n coordinates per node) and o weights. |
| `alpha`, `beta`, `option` | Weight-function parameters and quadrature-rule variant. |
| `expon` | Monomial exponent array for the n coordinates. |

- [`math\integrate\lmx_stroud_cn_geg_00_1`](../../docs/core_catalog/bindings/math.lm2#L6443)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_geg_00_1(n := input_n; alpha := input_alpha; o := input_o; x := input_x; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_e69f21b031d76d1d).

- [`math\integrate\lmx_stroud_cn_geg_00_1_size`](../../docs/core_catalog/bindings/math.lm2#L6180)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_geg_00_1_size(n := input_n; alpha := input_alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_14b5bd5cc7148e3e).

- [`math\integrate\lmx_stroud_cn_geg_01_1`](../../docs/core_catalog/bindings/math.lm2#L6452)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_geg_01_1(n := input_n; alpha := input_alpha; o := input_o; x := input_x; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_792c48473feaf000).

- [`math\integrate\lmx_stroud_cn_geg_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L6186)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_geg_01_1_size(n := input_n; alpha := input_alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_f26c435625cf9050).

- [`math\integrate\lmx_stroud_cn_geg_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L6461)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_geg_02_xiu(n := input_n; alpha := input_alpha; o := input_o; x := input_x; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_71c7da98339021d0).

- [`math\integrate\lmx_stroud_cn_geg_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L6192)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_geg_02_xiu_size(n := input_n; alpha := input_alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_6098b458c3e91061).

- [`math\integrate\lmx_stroud_cn_geg_03_xiu`](../../docs/core_catalog/bindings/math.lm2#L6470)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_geg_03_xiu(n := input_n; alpha := input_alpha; o := input_o; x := input_x; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_f96b3e082d5727d6).

- [`math\integrate\lmx_stroud_cn_geg_03_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L6198)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_geg_03_xiu_size(n := input_n; alpha := input_alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_61c8765f2641491f).

- [`math\integrate\lmx_stroud_cn_geg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L6247)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_geg_monomial_integral(n := input_n; alpha := input_alpha; expon := input_expon)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_ea9c2af2fcfcb492).

- [`math\integrate\lmx_stroud_cn_jac_00_1`](../../docs/core_catalog/bindings/math.lm2#L6406)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_jac_00_1(n := input_n; alpha := input_alpha; beta := input_beta; o := input_o; x := input_x; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_f3b9239df41014be).

- [`math\integrate\lmx_stroud_cn_jac_00_1_size`](../../docs/core_catalog/bindings/math.lm2#L6294)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_jac_00_1_size(n := input_n; alpha := input_alpha; beta := input_beta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_058f59116bd7ae10).

- [`math\integrate\lmx_stroud_cn_jac_01_1`](../../docs/core_catalog/bindings/math.lm2#L6416)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_jac_01_1(n := input_n; alpha := input_alpha; beta := input_beta; o := input_o; x := input_x; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L64)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_a1e6f8e1b55e5e1c).

- [`math\integrate\lmx_stroud_cn_jac_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L6301)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_jac_01_1_size(n := input_n; alpha := input_alpha; beta := input_beta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_0440c5b309b2d4ef).

- [`math\integrate\lmx_stroud_cn_jac_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L6426)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_jac_02_xiu(n := input_n; alpha := input_alpha; beta := input_beta; o := input_o; x := input_x; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_e68e2b611bd16758).

- [`math\integrate\lmx_stroud_cn_jac_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L6308)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_jac_02_xiu_size(n := input_n; alpha := input_alpha; beta := input_beta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_89f2f4dee6a03815).

- [`math\integrate\lmx_stroud_cn_jac_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L6371)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_jac_monomial_integral(n := input_n; alpha := input_alpha; beta := input_beta; expon := input_expon)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_49f70a3a7bfc106c).

- [`math\integrate\lmx_stroud_cn_leg_01_1`](../../docs/core_catalog/bindings/math.lm2#L6512)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_leg_01_1(n := input_n; o := input_o; x := input_x; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_b776effc8a3c2eeb).

- [`math\integrate\lmx_stroud_cn_leg_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L4869)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_leg_01_1_size(n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_6bb91a01010280b8).

- [`math\integrate\lmx_stroud_cn_leg_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L6520)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_leg_02_xiu(n := input_n; o := input_o; x := input_x; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_cbe61848e0d74b3f).

- [`math\integrate\lmx_stroud_cn_leg_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L4874)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_leg_02_xiu_size(n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_d4362c8c29e61711).

- [`math\integrate\lmx_stroud_cn_leg_03_1`](../../docs/core_catalog/bindings/math.lm2#L6528)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_leg_03_1(n := input_n; o := input_o; x := input_x; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_0d2b38adde2fa606).

- [`math\integrate\lmx_stroud_cn_leg_03_1_size`](../../docs/core_catalog/bindings/math.lm2#L4879)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_leg_03_1_size(n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_9ab55009c97ace03).

- [`math\integrate\lmx_stroud_cn_leg_03_xiu`](../../docs/core_catalog/bindings/math.lm2#L6536)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_leg_03_xiu(n := input_n; o := input_o; x := input_x; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_1cad0adb909f1205).

- [`math\integrate\lmx_stroud_cn_leg_03_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L4884)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_leg_03_xiu_size(n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L79)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_f91b7a26995db3a1).

- [`math\integrate\lmx_stroud_cn_leg_05_1`](../../docs/core_catalog/bindings/math.lm2#L6816)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_leg_05_1(n := input_n; option := input_option; o := input_o; x := input_x; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_b9557d07e5b3d1a1).

- [`math\integrate\lmx_stroud_cn_leg_05_1_size`](../../docs/core_catalog/bindings/math.lm2#L4889)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_leg_05_1_size(n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_773ea8b4868cba1b).

- [`math\integrate\lmx_stroud_cn_leg_05_2`](../../docs/core_catalog/bindings/math.lm2#L6544)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_leg_05_2(n := input_n; o := input_o; x := input_x; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_9ef9a454ae21c815).

- [`math\integrate\lmx_stroud_cn_leg_05_2_size`](../../docs/core_catalog/bindings/math.lm2#L4894)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_leg_05_2_size(n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_4ba8b64fe66829fa).

- [`math\integrate\lmx_stroud_cn_leg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L6064)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_leg_monomial_integral(n := input_n; expon := input_expon)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_47f8576b21f5750a).

- [`math\integrate\lmx_stroud_en_r2_01_1`](../../docs/core_catalog/bindings/math.lm2#L6552)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_01_1(n := input_n; o := input_o; x := input_x; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_17888aa5a879320f).

- [`math\integrate\lmx_stroud_en_r2_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L4899)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_01_1_size(n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L98)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_69e6e1d6ee7836de).

- [`math\integrate\lmx_stroud_en_r2_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L6560)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_02_xiu(n := input_n; o := input_o; x := input_x; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L101)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_c567f3e65d243d98).

- [`math\integrate\lmx_stroud_en_r2_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L4904)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_02_xiu_size(n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_66643105b2f99693).

- [`math\integrate\lmx_stroud_en_r2_03_1`](../../docs/core_catalog/bindings/math.lm2#L6568)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_03_1(n := input_n; o := input_o; x := input_x; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_98a32c2f5121d91a).

- [`math\integrate\lmx_stroud_en_r2_03_1_size`](../../docs/core_catalog/bindings/math.lm2#L4909)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_03_1_size(n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_c64c3f7c9569ad5d).

- [`math\integrate\lmx_stroud_en_r2_03_2`](../../docs/core_catalog/bindings/math.lm2#L6576)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_03_2(n := input_n; o := input_o; x := input_x; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L105)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_52647cba0eabab94).

- [`math\integrate\lmx_stroud_en_r2_03_2_size`](../../docs/core_catalog/bindings/math.lm2#L4914)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_03_2_size(n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_3624c52ef1c6345f).

- [`math\integrate\lmx_stroud_en_r2_03_xiu`](../../docs/core_catalog/bindings/math.lm2#L6584)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_03_xiu(n := input_n; o := input_o; x := input_x; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L106)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_f6f5e2bc311479f6).

- [`math\integrate\lmx_stroud_en_r2_03_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L4919)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_03_xiu_size(n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_63f3037f3b547b7c).

- [`math\integrate\lmx_stroud_en_r2_05_1`](../../docs/core_catalog/bindings/math.lm2#L6825)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_05_1(n := input_n; option := input_option; o := input_o; x := input_x; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L109)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_8ccec4fb63a43774).

- [`math\integrate\lmx_stroud_en_r2_05_1_size`](../../docs/core_catalog/bindings/math.lm2#L4924)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_05_1_size(n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_638308d5b8f5843a).

- [`math\integrate\lmx_stroud_en_r2_05_2`](../../docs/core_catalog/bindings/math.lm2#L6592)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_05_2(n := input_n; o := input_o; x := input_x; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L111)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_148bc8672ed345c8).

- [`math\integrate\lmx_stroud_en_r2_05_2_size`](../../docs/core_catalog/bindings/math.lm2#L4929)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_05_2_size(n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_8c8d0718769b0286).

- [`math\integrate\lmx_stroud_en_r2_05_3`](../../docs/core_catalog/bindings/math.lm2#L6600)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_05_3(n := input_n; o := input_o; x := input_x; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L113)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_24535b1adbda406e).

- [`math\integrate\lmx_stroud_en_r2_05_3_size`](../../docs/core_catalog/bindings/math.lm2#L4934)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_05_3_size(n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L112)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_7af75b64601b26aa).

- [`math\integrate\lmx_stroud_en_r2_05_4`](../../docs/core_catalog/bindings/math.lm2#L6608)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_05_4(n := input_n; o := input_o; x := input_x; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L115)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_8afeefe2beb54ab2).

- [`math\integrate\lmx_stroud_en_r2_05_4_size`](../../docs/core_catalog/bindings/math.lm2#L4939)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_05_4_size(n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_9c9b47f9bce50b38).

- [`math\integrate\lmx_stroud_en_r2_05_5`](../../docs/core_catalog/bindings/math.lm2#L6616)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_05_5(n := input_n; o := input_o; x := input_x; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L117)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_6d92c734d6d36a58).

- [`math\integrate\lmx_stroud_en_r2_05_5_size`](../../docs/core_catalog/bindings/math.lm2#L4944)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_05_5_size(n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L116)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_711539856ebe7055).

- [`math\integrate\lmx_stroud_en_r2_05_6`](../../docs/core_catalog/bindings/math.lm2#L6624)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_05_6(n := input_n; o := input_o; x := input_x; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_4771dc46dacec44a).

- [`math\integrate\lmx_stroud_en_r2_05_6_size`](../../docs/core_catalog/bindings/math.lm2#L4949)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_05_6_size(n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_5e6799fe509d509b).

- [`math\integrate\lmx_stroud_en_r2_07_1`](../../docs/core_catalog/bindings/math.lm2#L6834)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_07_1(n := input_n; option := input_option; o := input_o; x := input_x; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_906238075cd2e91c).

- [`math\integrate\lmx_stroud_en_r2_07_1_size`](../../docs/core_catalog/bindings/math.lm2#L4954)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_07_1_size(n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L120)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_f44cedbb0e53b6aa).

- [`math\integrate\lmx_stroud_en_r2_07_2`](../../docs/core_catalog/bindings/math.lm2#L6632)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_07_2(n := input_n; o := input_o; x := input_x; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L123)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_cc261d05297fb562).

- [`math\integrate\lmx_stroud_en_r2_07_2_size`](../../docs/core_catalog/bindings/math.lm2#L4959)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_07_2_size(n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_8ce2d02c52774653).

- [`math\integrate\lmx_stroud_en_r2_07_3`](../../docs/core_catalog/bindings/math.lm2#L6843)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_07_3(n := input_n; option := input_option; o := input_o; x := input_x; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L125)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_c3ed75496d716a88).

- [`math\integrate\lmx_stroud_en_r2_07_3_size`](../../docs/core_catalog/bindings/math.lm2#L4964)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_07_3_size(n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L124)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_4a28ab7452a942d8).

- [`math\integrate\lmx_stroud_en_r2_09_1`](../../docs/core_catalog/bindings/math.lm2#L6852)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_09_1(n := input_n; option := input_option; o := input_o; x := input_x; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_81b97906a7509ec2).

- [`math\integrate\lmx_stroud_en_r2_09_1_size`](../../docs/core_catalog/bindings/math.lm2#L4969)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_09_1_size(n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_7af94166149cd83d).

- [`math\integrate\lmx_stroud_en_r2_11_1`](../../docs/core_catalog/bindings/math.lm2#L6861)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_11_1(n := input_n; option := input_option; o := input_o; x := input_x; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L129)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_c6701baf8424a524).

- [`math\integrate\lmx_stroud_en_r2_11_1_size`](../../docs/core_catalog/bindings/math.lm2#L4974)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_11_1_size(n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L128)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_47247b31203b552f).

- [`math\integrate\lmx_stroud_en_r2_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L6053)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_monomial_integral(n := input_n; alpha := input_alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_a23250b88bb97457).

- [`math\integrate\lmx_stroud_epn_glg_00_1`](../../docs/core_catalog/bindings/math.lm2#L6479)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_epn_glg_00_1(n := input_n; alpha := input_alpha; o := input_o; x := input_x; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L133)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_d687654142b67731).

- [`math\integrate\lmx_stroud_epn_glg_00_1_size`](../../docs/core_catalog/bindings/math.lm2#L6204)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_epn_glg_00_1_size(n := input_n; alpha := input_alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_04676ed7c50d81b5).

- [`math\integrate\lmx_stroud_epn_glg_01_1`](../../docs/core_catalog/bindings/math.lm2#L6488)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_epn_glg_01_1(n := input_n; alpha := input_alpha; o := input_o; x := input_x; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_c2c387d25b1e8a37).

- [`math\integrate\lmx_stroud_epn_glg_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L6210)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_epn_glg_01_1_size(n := input_n; alpha := input_alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L136)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_d491621c48e71016).

- [`math\integrate\lmx_stroud_epn_glg_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L6497)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_epn_glg_02_xiu(n := input_n; alpha := input_alpha; o := input_o; x := input_x; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L137)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_9ac5c1040a023ff1).

- [`math\integrate\lmx_stroud_epn_glg_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L6216)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_epn_glg_02_xiu_size(n := input_n; alpha := input_alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_6179eacb9bf67af0).

- [`math\integrate\lmx_stroud_epn_glg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L6116)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_epn_glg_monomial_integral(n := input_n; expon := input_expon; alpha := input_alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L139)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_4833be718d34293e).

- [`math\integrate\lmx_stroud_epn_lag_00_1`](../../docs/core_catalog/bindings/math.lm2#L6640)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_epn_lag_00_1(n := input_n; o := input_o; x := input_x; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_50fda1e14f50a70f).

- [`math\integrate\lmx_stroud_epn_lag_00_1_size`](../../docs/core_catalog/bindings/math.lm2#L4979)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_epn_lag_00_1_size(n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L141)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_0ae0895581218962).

- [`math\integrate\lmx_stroud_epn_lag_01_1`](../../docs/core_catalog/bindings/math.lm2#L6648)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_epn_lag_01_1(n := input_n; o := input_o; x := input_x; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L142)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_c09ff87ac4bdb54f).

- [`math\integrate\lmx_stroud_epn_lag_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L4984)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_epn_lag_01_1_size(n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L143)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_9e7c38d44f7e35a8).

- [`math\integrate\lmx_stroud_epn_lag_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L6656)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_epn_lag_02_xiu(n := input_n; o := input_o; x := input_x; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L144)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_6fe157419b928b12).

- [`math\integrate\lmx_stroud_epn_lag_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L4989)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_epn_lag_02_xiu_size(n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_78bc9c4a16e01b94).

- [`math\integrate\lmx_stroud_epn_lag_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L6070)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_epn_lag_monomial_integral(n := input_n; expon := input_expon)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L146)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_dd81d3b068254bfe).

- [`math\integrate\lmx_stroud_gw_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L6799)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_gw_02_xiu(n := input_n; o := input_o; gamma0 := input_gamma0; delta0 := input_delta0; c1 := input_c1; volume_1d := input_volume_1d; x := input_x; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L147)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_0e8382774b43c3a0).

- [`math\integrate\lmx_stroud_gw_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L4994)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_gw_02_xiu_size(n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L149)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_f4de8928e99cfac6).

<a id="purpose-polygons"></a>
## Polygons and polyhedra

| Arguments | Meaning and use |
| --- | --- |
| `func` | Synchronous integrand callback evaluating the supplied point. |
| `n` | Integration-domain dimension. |
| `order`, `rule` | Node count, rule number or subdivision count for composite quadrature. |
| `x`, `y`, `center` | Domain vertex or center coordinates. |
| `r`, `h` | Radii, height or domain bounds in the coordinate system’s units. |
| `xtab`, `ytab`, `weight` | Node-coordinate and weight arrays; setup fills them and sum applies them to the function. |

- [`math\integrate\lmx_stroud_hexagon_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4576)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_hexagon_area_2d(r := input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L150)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_c76c47c23ddadf36).

- [`math\integrate\lmx_stroud_hexagon_sum`](../../docs/core_catalog/bindings/math.lm2#L5304)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_hexagon_sum(func := input_func; center := input_center; r := input_r; order := input_order; xtab := input_xtab; ytab := input_ytab; weight := input_weight)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_1a913caf6954ba3d).

- [`math\integrate\lmx_stroud_hexagon_unit_area_2d`](../../docs/core_catalog/bindings/math.lm2#L6940)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_hexagon_unit_area_2d()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [lmx_stroud.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L153)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_cff0bee98231bf5e).

- [`math\integrate\lmx_stroud_hexagon_unit_set`](../../docs/core_catalog/bindings/math.lm2#L6698)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_hexagon_unit_set(rule := input_rule; order := input_order; xtab := input_xtab; ytab := input_ytab; weight := input_weight)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L154)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_91a9f7639092519d).

- [`math\integrate\lmx_stroud_hexagon_unit_size`](../../docs/core_catalog/bindings/math.lm2#L5087)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_hexagon_unit_size(rule := input_rule)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L156)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_efe95e54e83b627b).

- [`math\integrate\lmx_stroud_polygon_1_2d`](../../docs/core_catalog/bindings/math.lm2#L5940)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_polygon_1_2d(n := input_n; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L178)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_231bbb7d10dc87a6).

- [`math\integrate\lmx_stroud_polygon_x_2d`](../../docs/core_catalog/bindings/math.lm2#L5947)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_polygon_x_2d(n := input_n; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L179)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_41634e90b2cc5f99).

- [`math\integrate\lmx_stroud_polygon_xx_2d`](../../docs/core_catalog/bindings/math.lm2#L5954)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_polygon_xx_2d(n := input_n; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L180)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_a86e0cfa2f39a577).

- [`math\integrate\lmx_stroud_polygon_xy_2d`](../../docs/core_catalog/bindings/math.lm2#L5961)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_polygon_xy_2d(n := input_n; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L181)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_1b8c9cb3a4110e5c).

- [`math\integrate\lmx_stroud_polygon_y_2d`](../../docs/core_catalog/bindings/math.lm2#L5968)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_polygon_y_2d(n := input_n; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L182)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_28164b187a8b5a70).

- [`math\integrate\lmx_stroud_polygon_yy_2d`](../../docs/core_catalog/bindings/math.lm2#L5975)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_polygon_yy_2d(n := input_n; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L183)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_560f1d80c8ae6ecc).

- [`math\integrate\lmx_stroud_pyramid_unit_monomial_3d`](../../docs/core_catalog/bindings/math.lm2#L4800)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_pyramid_unit_monomial_3d(alpha := input_alpha; beta := input_beta; gamma := input_gamma)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L194)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_2862f92b6a919883).

- [`math\integrate\lmx_stroud_pyramid_unit_o01_3d`](../../docs/core_catalog/bindings/math.lm2#L4476)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o01_3d(func := input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L184)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_b754b34389ee17f3).

- [`math\integrate\lmx_stroud_pyramid_unit_o05_3d`](../../docs/core_catalog/bindings/math.lm2#L4481)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o05_3d(func := input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L185)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_64711bbda706d308).

- [`math\integrate\lmx_stroud_pyramid_unit_o06_3d`](../../docs/core_catalog/bindings/math.lm2#L4486)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o06_3d(func := input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L186)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_daec2873563bffa7).

- [`math\integrate\lmx_stroud_pyramid_unit_o08_3d`](../../docs/core_catalog/bindings/math.lm2#L4491)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o08_3d(func := input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L187)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_23726ee6f65dcb20).

- [`math\integrate\lmx_stroud_pyramid_unit_o08b_3d`](../../docs/core_catalog/bindings/math.lm2#L4496)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o08b_3d(func := input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L188)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_311c62b98ae4404f).

- [`math\integrate\lmx_stroud_pyramid_unit_o09_3d`](../../docs/core_catalog/bindings/math.lm2#L4501)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o09_3d(func := input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L189)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_df9f4d7e26f96214).

- [`math\integrate\lmx_stroud_pyramid_unit_o13_3d`](../../docs/core_catalog/bindings/math.lm2#L4506)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o13_3d(func := input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L190)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_74de34f117fb6478).

- [`math\integrate\lmx_stroud_pyramid_unit_o18_3d`](../../docs/core_catalog/bindings/math.lm2#L4511)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o18_3d(func := input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L191)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_66bd758422c2ceaf).

- [`math\integrate\lmx_stroud_pyramid_unit_o27_3d`](../../docs/core_catalog/bindings/math.lm2#L4516)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o27_3d(func := input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L192)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_0a9fb039e4efcc89).

- [`math\integrate\lmx_stroud_pyramid_unit_o48_3d`](../../docs/core_catalog/bindings/math.lm2#L4521)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o48_3d(func := input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L193)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_846ce70db78c96ee).

- [`math\integrate\lmx_stroud_pyramid_unit_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L6945)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_pyramid_unit_volume_3d()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [lmx_stroud.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L195)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_825a9f718ccc554b).

- [`math\integrate\lmx_stroud_pyramid_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4733)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_pyramid_volume_3d(r := input_r; h := input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L196)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_2ddb6f4bcca9dbfc).

<a id="purpose-quadrature"></a>
## One-dimensional and composite quadratures

| Arguments | Meaning and use |
| --- | --- |
| `func` | Synchronous integrand callback evaluating the supplied point. |
| `n` | Integration-domain dimension. |
| `order`, `nt` | Node count, rule number or subdivision count for composite quadrature. |
| `r`, `a`, `b` | Radii, height or domain bounds in the coordinate system’s units. |
| `theta1`, `theta2` | Sector start/end angles in radians. |
| `xtab`, `weight` | Node-coordinate and weight arrays; setup fills them and sum applies them to the function. |

- [`math\integrate\lmx_stroud_legendre_set`](../../docs/core_catalog/bindings/math.lm2#L5987)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_legendre_set(order := input_order; xtab := input_xtab; weight := input_weight)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_437361ec9b788f1a).

- [`math\integrate\lmx_stroud_legendre_set_x1`](../../docs/core_catalog/bindings/math.lm2#L5994)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_legendre_set_x1(order := input_order; xtab := input_xtab; weight := input_weight)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L166)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_3b68b120f764242d).

- [`math\integrate\lmx_stroud_legendre_set_x2`](../../docs/core_catalog/bindings/math.lm2#L6001)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_legendre_set_x2(order := input_order; xtab := input_xtab; weight := input_weight)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L167)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_6e9bb3a75ea5d683).

- [`math\integrate\lmx_stroud_qmult_1d`](../../docs/core_catalog/bindings/math.lm2#L5146)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_qmult_1d(func := input_func; a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L198)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_0d077bca53284fc9).

- [`math\integrate\lmx_stroud_qmult_2d`](../../docs/core_catalog/bindings/math.lm2#L5401)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_qmult_2d(func := input_func; a := input_a; b := input_b; fup := input_fup; flo := input_flo)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L199)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_eb2606fb3163c367).

- [`math\integrate\lmx_stroud_qmult_3d`](../../docs/core_catalog/bindings/math.lm2#L5565)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_qmult_3d(func := input_func; a := input_a; b := input_b; fup1 := input_fup1; flo1 := input_flo1; fup2 := input_fup2; flo2 := input_flo2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L201)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_b156f6c65a98dbd2).

- [`math\integrate\lmx_stroud_sin_power_int`](../../docs/core_catalog/bindings/math.lm2#L5849)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sin_power_int(a := input_a; b := input_b; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L235)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_f741d67df8d64840).

- [`math\integrate\lmx_stroud_sphere_monomial_int_nd`](../../docs/core_catalog/bindings/math.lm2#L6260)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_monomial_int_nd(n := input_n; r := input_r; e := input_e)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L249)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_92a76218d04791e6).

- [`math\integrate\lmx_stroud_tvec_even`](../../docs/core_catalog/bindings/math.lm2#L5063)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_tvec_even(nt := input_nt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L331)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_53c913ac511ebbec).

- [`math\integrate\lmx_stroud_tvec_even2`](../../docs/core_catalog/bindings/math.lm2#L5068)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_tvec_even2(nt := input_nt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L332)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_b961159c5b0d5022).

- [`math\integrate\lmx_stroud_tvec_even3`](../../docs/core_catalog/bindings/math.lm2#L5073)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_tvec_even3(nt := input_nt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L333)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_c04d0a8f01ab0803).

- [`math\integrate\lmx_stroud_tvec_even_bracket`](../../docs/core_catalog/bindings/math.lm2#L6341)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_tvec_even_bracket(nt := input_nt; theta1 := input_theta1; theta2 := input_theta2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L334)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_692f4b29891587f9).

- [`math\integrate\lmx_stroud_tvec_even_bracket2`](../../docs/core_catalog/bindings/math.lm2#L6348)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_tvec_even_bracket2(nt := input_nt; theta1 := input_theta1; theta2 := input_theta2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L335)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_0422b1d89e5a14c9).

- [`math\integrate\lmx_stroud_tvec_even_bracket3`](../../docs/core_catalog/bindings/math.lm2#L6355)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_tvec_even_bracket3(nt := input_nt; theta1 := input_theta1; theta2 := input_theta2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L336)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_fa87ef4031b567f2).

<a id="purpose-sphere-ball"></a>
## Spheres, balls and ellipsoids

| Arguments | Meaning and use |
| --- | --- |
| `func` | Synchronous integrand callback evaluating the supplied point. |
| `n`, `dim_num` | Integration-domain dimension. |
| `center` | Domain vertex or center coordinates. |
| `r`, `r1`, `r2`, `r3`, `h` | Radii, height or domain bounds in the coordinate system’s units. |

- [`math\integrate\lmx_stroud_ball_f1_nd`](../../docs/core_catalog/bindings/math.lm2#L5760)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ball_f1_nd(func := input_func; n := input_n; center := input_center; r := input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L8)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_dd7e63da60204428).

- [`math\integrate\lmx_stroud_ball_f3_nd`](../../docs/core_catalog/bindings/math.lm2#L5768)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ball_f3_nd(func := input_func; n := input_n; center := input_center; r := input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:10](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L10)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_98a0cbc63989ff6b).

- [`math\integrate\lmx_stroud_ball_monomial_nd`](../../docs/core_catalog/bindings/math.lm2#L6129)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ball_monomial_nd(n := input_n; p := input_p; r := input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L12)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_0d3dd27267a1c095).

- [`math\integrate\lmx_stroud_ball_unit_07_3d`](../../docs/core_catalog/bindings/math.lm2#L4451)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ball_unit_07_3d(func := input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_fa293bef8e8da13c).

- [`math\integrate\lmx_stroud_ball_unit_14_3d`](../../docs/core_catalog/bindings/math.lm2#L4456)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ball_unit_14_3d(func := input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L14)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_3b973aabd259539f).

- [`math\integrate\lmx_stroud_ball_unit_15_3d`](../../docs/core_catalog/bindings/math.lm2#L4461)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ball_unit_15_3d(func := input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L15)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_9504484a69cb4842).

- [`math\integrate\lmx_stroud_ball_unit_f1_nd`](../../docs/core_catalog/bindings/math.lm2#L5640)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ball_unit_f1_nd(func := input_func; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L16)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_ecd70706460ff447).

- [`math\integrate\lmx_stroud_ball_unit_f3_nd`](../../docs/core_catalog/bindings/math.lm2#L5646)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ball_unit_f3_nd(func := input_func; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_a6fb7da4f2653517).

- [`math\integrate\lmx_stroud_ball_unit_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L6935)

  **LMX example:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ball_unit_volume_3d()
  ```

  Source-grounded example from the component help. Expected result: 4.1887902047863905. Execution: NOT_RUN.

  Source: [lmx_stroud.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_2b4c9c5c84be171a).

- [`math\integrate\lmx_stroud_ball_unit_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L5013)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ball_unit_volume_nd(n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_50f15f82b50d24fb).

- [`math\integrate\lmx_stroud_ball_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4566)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ball_volume_3d(r := input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_cf2e9df10c3e64ab).

- [`math\integrate\lmx_stroud_ball_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6227)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ball_volume_nd(n := input_n; r := input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_72f369207abfc050).

- [`math\integrate\lmx_stroud_cube_shell_nd`](../../docs/core_catalog/bindings/math.lm2#L5800)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cube_shell_nd(func := input_func; n := input_n; r1 := input_r1; r2 := input_r2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_db7fddc183a5a1aa).

- [`math\integrate\lmx_stroud_cube_shell_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6321)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cube_shell_volume_nd(n := input_n; r1 := input_r1; r2 := input_r2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_3ad2d3904aa03331).

- [`math\integrate\lmx_stroud_ellipsoid_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4651)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ellipsoid_volume_3d(r1 := input_r1; r2 := input_r2; r3 := input_r3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_0f2da83b17aa628c).

- [`math\integrate\lmx_stroud_sphere_05_nd`](../../docs/core_catalog/bindings/math.lm2#L5776)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_05_nd(func := input_func; n := input_n; center := input_center; r := input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L236)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_f6d68dd0260c559b).

- [`math\integrate\lmx_stroud_sphere_07_1_nd`](../../docs/core_catalog/bindings/math.lm2#L5784)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_07_1_nd(func := input_func; n := input_n; center := input_center; r := input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L238)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_6258ae52432076ba).

- [`math\integrate\lmx_stroud_sphere_area_3d`](../../docs/core_catalog/bindings/math.lm2#L4581)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_area_3d(r := input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L240)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_20f9091bcc02157d).

- [`math\integrate\lmx_stroud_sphere_area_nd`](../../docs/core_catalog/bindings/math.lm2#L6233)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_area_nd(n := input_n; r := input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L241)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_56ce6b37a0fcb9ac).

- [`math\integrate\lmx_stroud_sphere_cap_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4739)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_cap_area_2d(r := input_r; h := input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L242)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_dfd9ab89bdd8c37e).

- [`math\integrate\lmx_stroud_sphere_cap_area_3d`](../../docs/core_catalog/bindings/math.lm2#L4745)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_cap_area_3d(r := input_r; h := input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L243)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_cdba077df56ae8f6).

- [`math\integrate\lmx_stroud_sphere_cap_area_nd`](../../docs/core_catalog/bindings/math.lm2#L6274)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_cap_area_nd(dim_num := input_dim_num; r := input_r; h := input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L244)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_0bcae6515d3cd37d).

- [`math\integrate\lmx_stroud_sphere_cap_volume_2d`](../../docs/core_catalog/bindings/math.lm2#L4751)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_cap_volume_2d(r := input_r; h := input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L245)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_d64fe6462b34a6a8).

- [`math\integrate\lmx_stroud_sphere_cap_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4757)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_cap_volume_3d(r := input_r; h := input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L246)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_e0310a682ecdf295).

- [`math\integrate\lmx_stroud_sphere_cap_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6281)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_cap_volume_nd(dim_num := input_dim_num; r := input_r; h := input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L247)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_46e051d0c7410440).

- [`math\integrate\lmx_stroud_sphere_k`](../../docs/core_catalog/bindings/math.lm2#L5038)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_k(n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L248)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_fe859a2408942225).

- [`math\integrate\lmx_stroud_sphere_shell_03_nd`](../../docs/core_catalog/bindings/math.lm2#L5730)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_shell_03_nd(func := input_func; n := input_n; center := input_center; r1 := input_r1; r2 := input_r2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L250)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_fcda054ab246c9c9).

- [`math\integrate\lmx_stroud_sphere_shell_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6328)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_shell_volume_nd(n := input_n; r1 := input_r1; r2 := input_r2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L252)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_3ca30e418d302981).

- [`math\integrate\lmx_stroud_sphere_unit_03_nd`](../../docs/core_catalog/bindings/math.lm2#L5682)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_03_nd(func := input_func; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L253)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_c50d53e96bf97df7).

- [`math\integrate\lmx_stroud_sphere_unit_04_nd`](../../docs/core_catalog/bindings/math.lm2#L5688)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_04_nd(func := input_func; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L254)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_c7c6da63ea9848c9).

- [`math\integrate\lmx_stroud_sphere_unit_05_nd`](../../docs/core_catalog/bindings/math.lm2#L5694)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_05_nd(func := input_func; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L255)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_1423c40ad1d67950).

- [`math\integrate\lmx_stroud_sphere_unit_07_1_nd`](../../docs/core_catalog/bindings/math.lm2#L5700)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_07_1_nd(func := input_func; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L257)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_a6ca06bb237fd880).

- [`math\integrate\lmx_stroud_sphere_unit_07_2_nd`](../../docs/core_catalog/bindings/math.lm2#L5706)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_07_2_nd(func := input_func; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L258)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_575bbaa38ca64ab5).

- [`math\integrate\lmx_stroud_sphere_unit_07_3d`](../../docs/core_catalog/bindings/math.lm2#L4526)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_07_3d(func := input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L256)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_3dac4e9fdca2523f).

- [`math\integrate\lmx_stroud_sphere_unit_11_3d`](../../docs/core_catalog/bindings/math.lm2#L4531)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_11_3d(func := input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L259)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_0c8ec1c4811ba231).

- [`math\integrate\lmx_stroud_sphere_unit_11_nd`](../../docs/core_catalog/bindings/math.lm2#L5712)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_11_nd(func := input_func; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L260)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_7f99ba9f88c2a9e6).

- [`math\integrate\lmx_stroud_sphere_unit_14_3d`](../../docs/core_catalog/bindings/math.lm2#L4536)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_14_3d(func := input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L261)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_26d176bf0a272d2d).

- [`math\integrate\lmx_stroud_sphere_unit_15_3d`](../../docs/core_catalog/bindings/math.lm2#L4541)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_15_3d(func := input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L262)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_cece0dc1fde58636).

- [`math\integrate\lmx_stroud_sphere_unit_area_3d`](../../docs/core_catalog/bindings/math.lm2#L6950)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_area_3d()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [lmx_stroud.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L263)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_d931db6581491aa1).

- [`math\integrate\lmx_stroud_sphere_unit_area_nd`](../../docs/core_catalog/bindings/math.lm2#L5043)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_area_nd(n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L264)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_54f14aebc41f176f).

- [`math\integrate\lmx_stroud_sphere_unit_area_values`](../../docs/core_catalog/bindings/math.lm2#L6914)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_area_values(n_data := input_n_data; n := input_n; area := input_area)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L265)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_8bb4df016378959e).

- [`math\integrate\lmx_stroud_sphere_unit_monomial_nd`](../../docs/core_catalog/bindings/math.lm2#L6102)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_monomial_nd(n := input_n; p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L266)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_5068d79d710a9bac).

- [`math\integrate\lmx_stroud_sphere_unit_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L4809)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_volume_nd(dim_num := input_dim_num)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L267)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_686734ce6906027f).

- [`math\integrate\lmx_stroud_sphere_unit_volume_values`](../../docs/core_catalog/bindings/math.lm2#L6926)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_volume_values(n_data := input_n_data; n := input_n; volume := input_volume)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L268)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_63d6ed83ea9d4736).

- [`math\integrate\lmx_stroud_sphere_volume_2d`](../../docs/core_catalog/bindings/math.lm2#L4586)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_volume_2d(r := input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L269)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_26031916c88d5fff).

- [`math\integrate\lmx_stroud_sphere_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4591)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_volume_3d(r := input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L270)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_519591a25f865f06).

- [`math\integrate\lmx_stroud_sphere_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6158)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_volume_nd(dim_num := input_dim_num; r := input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L271)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_6d9280d2623df6ef).

<a id="example-capi_2b4c9c5c84be171a"></a>
### Example: `math\integrate\lmx_stroud_ball_unit_volume_3d`

Compute the volume of the three-dimensional unit ball.

```lm2
Examples:
    usage:
        return: double
        run:
            return: math\integrate\lmx_stroud_ball_unit_volume_3d()
```

With these initialized values, the call in CODE is:

```lm2
C99Help_base_stroud_rule\Examples\usage\run()
```

The check expects the native result: `4.1887902047863905 ± 0.000000000001`.

[LMX example](../../docs/core_catalog/bindings/base_stroud_rule.help.lm2#L40) · [LMX test](../../docs/core_catalog/bindings/base_stroud_rule.help.lm2#L52)

Test execution status: `NOT_RUN`.

<a id="purpose-simplex"></a>
## Simplexes, triangles and tetrahedra

| Arguments | Meaning and use |
| --- | --- |
| `func` | Synchronous integrand callback evaluating the supplied point. |
| `n` | Integration-domain dimension. |
| `order`, `rule`, `nsub` | Node count, rule number or subdivision count for composite quadrature. |
| `x`, `y`, `z`, `v`, `xval`, `yval` | Domain vertex or center coordinates. |
| `r` | Radii, height or domain bounds in the coordinate system’s units. |
| `theta1`, `theta2` | Sector start/end angles in radians. |
| `xtab`, `ytab`, `ztab`, `weight` | Node-coordinate and weight arrays; setup fills them and sum applies them to the function. |

- [`math\integrate\lmx_stroud_circle_triangle_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4671)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_triangle_area_2d(r := input_r; theta1 := input_theta1; theta2 := input_theta2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_c5434ef19de85a68).

- [`math\integrate\lmx_stroud_simplex_nd`](../../docs/core_catalog/bindings/math.lm2#L5744)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_simplex_nd(func := input_func; n := input_n; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L228)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_638bc8fd28783e1b).

- [`math\integrate\lmx_stroud_simplex_unit_01_nd`](../../docs/core_catalog/bindings/math.lm2#L5658)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_simplex_unit_01_nd(func := input_func; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L229)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_9bcf273291216dd1).

- [`math\integrate\lmx_stroud_simplex_unit_03_nd`](../../docs/core_catalog/bindings/math.lm2#L5664)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_simplex_unit_03_nd(func := input_func; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L230)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_7c167de3555ea3ab).

- [`math\integrate\lmx_stroud_simplex_unit_05_2_nd`](../../docs/core_catalog/bindings/math.lm2#L5670)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_simplex_unit_05_2_nd(func := input_func; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L232)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_50f44660c03a5bbe).

- [`math\integrate\lmx_stroud_simplex_unit_05_nd`](../../docs/core_catalog/bindings/math.lm2#L5676)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_simplex_unit_05_nd(func := input_func; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L231)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_087efc5f0be7edfa).

- [`math\integrate\lmx_stroud_simplex_unit_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L5033)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_simplex_unit_volume_nd(n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L233)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_1cade9a6934b73dd).

- [`math\integrate\lmx_stroud_simplex_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L5913)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_simplex_volume_nd(n := input_n; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L234)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_d86937e6bd9efc46).

- [`math\integrate\lmx_stroud_tetra_07`](../../docs/core_catalog/bindings/math.lm2#L5529)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_tetra_07(func := input_func; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L280)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_34093cdb29fe3e68).

- [`math\integrate\lmx_stroud_tetra_sum`](../../docs/core_catalog/bindings/math.lm2#L5591)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_tetra_sum(func := input_func; x := input_x; y := input_y; z := input_z; order := input_order; xtab := input_xtab; ytab := input_ytab; ztab := input_ztab; weight := input_weight)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L282)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_d7f8213cbca89d4b).

- [`math\integrate\lmx_stroud_tetra_tproduct`](../../docs/core_catalog/bindings/math.lm2#L5513)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_tetra_tproduct(func := input_func; order := input_order; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L285)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_fff4421576ecd1d0).

- [`math\integrate\lmx_stroud_tetra_unit_set`](../../docs/core_catalog/bindings/math.lm2#L6744)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_tetra_unit_set(rule := input_rule; order := input_order; xtab := input_xtab; ytab := input_ytab; ztab := input_ztab; weight := input_weight)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L288)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_228cc93902b1a2d5).

- [`math\integrate\lmx_stroud_tetra_unit_size`](../../docs/core_catalog/bindings/math.lm2#L5097)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_tetra_unit_size(rule := input_rule)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L287)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_17bdfe1fcdbaefee).

- [`math\integrate\lmx_stroud_tetra_unit_sum`](../../docs/core_catalog/bindings/math.lm2#L5611)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_tetra_unit_sum(func := input_func; order := input_order; xtab := input_xtab; ytab := input_ytab; ztab := input_ztab; weight := input_weight)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L290)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_d6594da25572b01a).

- [`math\integrate\lmx_stroud_tetra_unit_volume`](../../docs/core_catalog/bindings/math.lm2#L6955)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_tetra_unit_volume()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [lmx_stroud.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L292)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_9fcfb641ec13ff33).

- [`math\integrate\lmx_stroud_tetra_volume`](../../docs/core_catalog/bindings/math.lm2#L4441)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_tetra_volume(x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L293)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_0a6bdeb3a26cdad1).

- [`math\integrate\lmx_stroud_triangle_rule_adjust`](../../docs/core_catalog/bindings/math.lm2#L5132)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_triangle_rule_adjust(xval := input_xval; yval := input_yval; order := input_order; xtab := input_xtab; ytab := input_ytab; weight := input_weight; xtab2 := input_xtab2; ytab2 := input_ytab2; weight2 := input_weight2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L310)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_b6d422f34e77a568).

- [`math\integrate\lmx_stroud_triangle_sub`](../../docs/core_catalog/bindings/math.lm2#L5383)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_triangle_sub(func := input_func; xval := input_xval; yval := input_yval; nsub := input_nsub; order := input_order; xtab := input_xtab; ytab := input_ytab; weight := input_weight)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L313)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_34b7a4f599c158a3).

- [`math\integrate\lmx_stroud_triangle_sum`](../../docs/core_catalog/bindings/math.lm2#L5168)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_triangle_sum(func := input_func; xval := input_xval; yval := input_yval; order := input_order; xtab := input_xtab; ytab := input_ytab; weight := input_weight)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L316)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_ec049ef3a0729dca).

- [`math\integrate\lmx_stroud_triangle_sum_adjusted`](../../docs/core_catalog/bindings/math.lm2#L5428)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_triangle_sum_adjusted(func := input_func; order := input_order; xtab := input_xtab; ytab := input_ytab; weight := input_weight)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L319)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_8b1f78284e0ef887).

- [`math\integrate\lmx_stroud_triangle_unit_product_set`](../../docs/core_catalog/bindings/math.lm2#L6716)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_triangle_unit_product_set(rule := input_rule; order := input_order; xtab := input_xtab; ytab := input_ytab; weight := input_weight)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L321)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_bfdfcb41539082bd).

- [`math\integrate\lmx_stroud_triangle_unit_product_size`](../../docs/core_catalog/bindings/math.lm2#L5102)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_triangle_unit_product_size(rule := input_rule)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L323)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_815d8b0d1fb82cd7).

- [`math\integrate\lmx_stroud_triangle_unit_set`](../../docs/core_catalog/bindings/math.lm2#L6725)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_triangle_unit_set(rule := input_rule; order := input_order; xtab := input_xtab; ytab := input_ytab; weight := input_weight)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L324)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_1220b55eedb438ac).

- [`math\integrate\lmx_stroud_triangle_unit_size`](../../docs/core_catalog/bindings/math.lm2#L5107)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_triangle_unit_size(rule := input_rule)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L326)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_aa91749e92415a8e).

- [`math\integrate\lmx_stroud_triangle_unit_sum`](../../docs/core_catalog/bindings/math.lm2#L5437)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_triangle_unit_sum(func := input_func; order := input_order; xtab := input_xtab; ytab := input_ytab; weight := input_weight)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L327)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_76ff4808627daff9).

- [`math\integrate\lmx_stroud_triangle_unit_volume`](../../docs/core_catalog/bindings/math.lm2#L6960)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_triangle_unit_volume()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [lmx_stroud.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L329)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_df9cad8b7a94296e).

- [`math\integrate\lmx_stroud_triangle_volume`](../../docs/core_catalog/bindings/math.lm2#L4420)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_triangle_volume(x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L330)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_ba67fe1070d93816).

<a id="purpose-box"></a>
## Rectangular regions

| Arguments | Meaning and use |
| --- | --- |
| `func` | Synchronous integrand callback evaluating the supplied point. |
| `n` | Integration-domain dimension. |
| `order`, `rule`, `nsub` | Node count, rule number or subdivision count for composite quadrature. |
| `xval`, `yval`, `center` | Domain vertex or center coordinates. |
| `r`, `r1`, `r2`, `a`, `b` | Radii, height or domain bounds in the coordinate system’s units. |
| `xtab`, `ytab`, `weight` | Node-coordinate and weight arrays; setup fills them and sum applies them to the function. |

- [`math\integrate\lmx_stroud_cube_unit_3d`](../../docs/core_catalog/bindings/math.lm2#L4471)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cube_unit_3d(func := input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_c8c34e0e241c1059).

- [`math\integrate\lmx_stroud_cube_unit_nd`](../../docs/core_catalog/bindings/math.lm2#L5628)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cube_unit_nd(func := input_func; qa := input_qa; qb := input_qb; n := input_n; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_908f661e789c0d11).

- [`math\integrate\lmx_stroud_cube_unit_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L5018)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cube_unit_volume_nd(n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L93)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_a050f42cffbcd016).

- [`math\integrate\lmx_stroud_rectangle_3d`](../../docs/core_catalog/bindings/math.lm2#L5543)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_rectangle_3d(func := input_func; a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L220)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_cc8e623267a53e7a).

- [`math\integrate\lmx_stroud_rectangle_sub_2d`](../../docs/core_catalog/bindings/math.lm2#L5271)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_rectangle_sub_2d(func := input_func; xval := input_xval; yval := input_yval; nsub := input_nsub; order := input_order; xtab := input_xtab; ytab := input_ytab; weight := input_weight)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L222)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_7886309de41437ad).

- [`math\integrate\lmx_stroud_square_sum`](../../docs/core_catalog/bindings/math.lm2#L5315)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_square_sum(func := input_func; center := input_center; r := input_r; order := input_order; xtab := input_xtab; ytab := input_ytab; weight := input_weight)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L272)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_513cecbaf69d35f0).

- [`math\integrate\lmx_stroud_square_unit_set`](../../docs/core_catalog/bindings/math.lm2#L6707)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_square_unit_set(rule := input_rule; order := input_order; xtab := input_xtab; ytab := input_ytab; weight := input_weight)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L274)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_c36fd3100a8ccda2).

- [`math\integrate\lmx_stroud_square_unit_size`](../../docs/core_catalog/bindings/math.lm2#L5092)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_square_unit_size(rule := input_rule)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L276)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_4cdb1c8af4b16393).

- [`math\integrate\lmx_stroud_square_unit_sum`](../../docs/core_catalog/bindings/math.lm2#L5419)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_square_unit_sum(func := input_func; order := input_order; xtab := input_xtab; ytab := input_ytab; weight := input_weight)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L277)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_fd3bffe810130ae9).

- [`math\integrate\lmx_stroud_torus_square_14c`](../../docs/core_catalog/bindings/math.lm2#L5472)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_torus_square_14c(func := input_func; r1 := input_r1; r2 := input_r2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L303)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_b5a1f00e7c2d3b84).

- [`math\integrate\lmx_stroud_torus_square_5c2`](../../docs/core_catalog/bindings/math.lm2#L5479)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_torus_square_5c2(func := input_func; r1 := input_r1; r2 := input_r2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L305)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_898ca0376dff73c3).

- [`math\integrate\lmx_stroud_torus_square_area_3d`](../../docs/core_catalog/bindings/math.lm2#L4626)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_torus_square_area_3d(r1 := input_r1; r2 := input_r2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L307)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_053e897b2ea2ce93).

- [`math\integrate\lmx_stroud_torus_square_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4632)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_torus_square_volume_3d(r1 := input_r1; r2 := input_r2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L308)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_51aeec639df46f93).

<a id="purpose-round-regions"></a>
## Disks, annuli, cones and tori

| Arguments | Meaning and use |
| --- | --- |
| `func` | Synchronous integrand callback evaluating the supplied point. |
| `n` | Integration-domain dimension. |
| `order`, `rule`, `nt`, `nr` | Node count, rule number or subdivision count for composite quadrature. |
| `center` | Domain vertex or center coordinates. |
| `r`, `r1`, `r2`, `radius`, `radius1`, `radius2`, `h` | Radii, height or domain bounds in the coordinate system’s units. |
| `theta1`, `theta2` | Sector start/end angles in radians. |
| `xtab`, `ytab`, `weight`, `ra`, `rw`, `ta`, `tw` | Node-coordinate and weight arrays; setup fills them and sum applies them to the function. |

- [`math\integrate\lmx_stroud_circle_annulus`](../../docs/core_catalog/bindings/math.lm2#L5247)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_annulus(func := input_func; center := input_center; radius1 := input_radius1; radius2 := input_radius2; nr := input_nr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_2d12d70a31307ab8).

- [`math\integrate\lmx_stroud_circle_annulus_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4689)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_annulus_area_2d(radius1 := input_radius1; radius2 := input_radius2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_c2f66fb8690d7d00).

- [`math\integrate\lmx_stroud_circle_annulus_sector`](../../docs/core_catalog/bindings/math.lm2#L5229)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_annulus_sector(func := input_func; center := input_center; radius1 := input_radius1; radius2 := input_radius2; theta1 := input_theta1; theta2 := input_theta2; nr := input_nr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L28)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_f97c252d46251905).

- [`math\integrate\lmx_stroud_circle_annulus_sector_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4704)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_annulus_sector_area_2d(radius1 := input_radius1; radius2 := input_radius2; theta1 := input_theta1; theta2 := input_theta2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_38cf4392d684cba6).

- [`math\integrate\lmx_stroud_circle_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4571)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_area_2d(r := input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_a3dc068ea23ecc18).

- [`math\integrate\lmx_stroud_circle_cap_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4715)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_cap_area_2d(r := input_r; h := input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_44d81b678a05c09b).

- [`math\integrate\lmx_stroud_circle_cum`](../../docs/core_catalog/bindings/math.lm2#L5331)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_cum(func := input_func; center := input_center; radius := input_radius; order := input_order)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_22716804c9d869b6).

- [`math\integrate\lmx_stroud_circle_rt_set`](../../docs/core_catalog/bindings/math.lm2#L6886)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_rt_set(rule := input_rule; nr := input_nr; nt := input_nt; nc := input_nc; ra := input_ra; rw := input_rw; ta := input_ta; tw := input_tw; cw := input_cw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_f2a82be6f69e6472).

- [`math\integrate\lmx_stroud_circle_rt_size`](../../docs/core_catalog/bindings/math.lm2#L6901)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_rt_size(rule := input_rule; nr := input_nr; nt := input_nt; nc := input_nc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_2f7d3d83a39965f4).

- [`math\integrate\lmx_stroud_circle_rt_sum`](../../docs/core_catalog/bindings/math.lm2#L5359)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_rt_sum(func := input_func; center := input_center; radius := input_radius; nr := input_nr; ra := input_ra; rw := input_rw; nt := input_nt; ta := input_ta; tw := input_tw; zw := input_zw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_fe4463ccaba2852f).

- [`math\integrate\lmx_stroud_circle_sector`](../../docs/core_catalog/bindings/math.lm2#L5207)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_sector(func := input_func; center := input_center; radius := input_radius; theta1 := input_theta1; theta2 := input_theta2; nr := input_nr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_23aced4951d3a3e5).

- [`math\integrate\lmx_stroud_circle_sector_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4664)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_sector_area_2d(r := input_r; theta1 := input_theta1; theta2 := input_theta2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_dc2bf4584b255c2b).

- [`math\integrate\lmx_stroud_circle_xy_set`](../../docs/core_catalog/bindings/math.lm2#L6689)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_xy_set(rule := input_rule; order := input_order; xtab := input_xtab; ytab := input_ytab; weight := input_weight)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_609bf4e9a98107e9).

- [`math\integrate\lmx_stroud_circle_xy_size`](../../docs/core_catalog/bindings/math.lm2#L5082)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_xy_size(rule := input_rule)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_b2cf54c765dbd05c).

- [`math\integrate\lmx_stroud_circle_xy_sum`](../../docs/core_catalog/bindings/math.lm2#L5293)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_xy_sum(func := input_func; center := input_center; r := input_r; order := input_order; xtab := input_xtab; ytab := input_ytab; weight := input_weight)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_1b6cf91ad3eba4fc).

- [`math\integrate\lmx_stroud_cone_unit_3d`](../../docs/core_catalog/bindings/math.lm2#L4466)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cone_unit_3d(func := input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_fb8d50ab928dedf6).

- [`math\integrate\lmx_stroud_cone_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4721)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cone_volume_3d(r := input_r; h := input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_572cf84ee3cf5792).

- [`math\integrate\lmx_stroud_torus_1`](../../docs/core_catalog/bindings/math.lm2#L5495)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_torus_1(func := input_func; r1 := input_r1; r2 := input_r2; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L294)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_c913fc611506bfef).

- [`math\integrate\lmx_stroud_torus_14s`](../../docs/core_catalog/bindings/math.lm2#L5451)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_torus_14s(func := input_func; r1 := input_r1; r2 := input_r2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L296)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_0574f5136588a64a).

- [`math\integrate\lmx_stroud_torus_5s2`](../../docs/core_catalog/bindings/math.lm2#L5458)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_torus_5s2(func := input_func; r1 := input_r1; r2 := input_r2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L298)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_fca3c2110183fe58).

- [`math\integrate\lmx_stroud_torus_6s2`](../../docs/core_catalog/bindings/math.lm2#L5465)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_torus_6s2(func := input_func; r1 := input_r1; r2 := input_r2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L300)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_fe5bd0d78b5a7ca5).

- [`math\integrate\lmx_stroud_torus_area_3d`](../../docs/core_catalog/bindings/math.lm2#L4620)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_torus_area_3d(r1 := input_r1; r2 := input_r2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L302)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_edbef63f63cdb301).

- [`math\integrate\lmx_stroud_torus_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4638)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_torus_volume_3d(r1 := input_r1; r2 := input_r2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L309)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_7285e9a2c0927a6b).

<a id="purpose-gauss"></a>
## Quadrature rules, nodes and weights

Gauss–Kronrod rules calculate an integral and error estimate on an interval. Other methods in this section generate or sort nodes and weights for subsequent summation.

| Arguments | Meaning and use |
| --- | --- |
| `f`, `user_data` | Integrand and its user data. |
| `a`, `b` | Integration-interval bounds. |
| `abserr`, `resabs`, `resasc` | Outputs: error estimate, integral of absolute value and deviation-from-mean estimate. |
| `x`, `w`, `n`, `l` | For rule generators: nodes, weights, their count and rule level. |
| `boun`, `inf` | Finite bound and direction of an infinite interval. |

- [`math\integrate\lmx_quadpack_G_K15`](../../docs/core_catalog/bindings/math.lm2#L3302)

  Gauss-Kronrod for integration over finite range.

  **Call shape:**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_G_K15(f := input_f; a := input_a; b := input_b; abserr := input_abserr; resabs := input_resabs; resasc := input_resasc; user_data := input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_quadpack.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L11) · [lmx_quadpack.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L12)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_503910d32201e417).

- [`math\integrate\lmx_quadpack_G_K15I`](../../docs/core_catalog/bindings/math.lm2#L3410)

  Gauss-Kronrod for integration over infinite range.

  **Call shape:**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_G_K15I(f := input_f; boun := input_boun; inf := input_inf; a := input_a; b := input_b; abserr := input_abserr; resabs := input_resabs; resasc := input_resasc; user_data := input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_quadpack.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L25) · [lmx_quadpack.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_4ad1d122c9cf0e29).

- [`math\integrate\lmx_quadpack_G_K15W`](../../docs/core_catalog/bindings/math.lm2#L2828)

  Gauss-Kronrod for integration of weighted function.

  **Call shape:**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_G_K15W(f := input_f; w := input_w; p1 := input_p1; p2 := input_p2; p3 := input_p3; p4 := input_p4; kp := input_kp; a := input_a; b := input_b; abserr := input_abserr; resabs := input_resabs; resasc := input_resasc; user_data := input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_quadpack.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L29) · [lmx_quadpack.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_e8c5411c6cf317f1).

- [`math\integrate\lmx_quadpack_G_K21`](../../docs/core_catalog/bindings/math.lm2#L3313)

  **Call shape:**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_G_K21(f := input_f; a := input_a; b := input_b; abserr := input_abserr; resabs := input_resabs; resasc := input_resasc; user_data := input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_quadpack.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L14)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_2e6d36976c9173b7).

- [`math\integrate\lmx_quadpack_G_K31`](../../docs/core_catalog/bindings/math.lm2#L3324)

  **Call shape:**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_G_K31(f := input_f; a := input_a; b := input_b; abserr := input_abserr; resabs := input_resabs; resasc := input_resasc; user_data := input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_quadpack.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L16)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_eec263c026e1be57).

- [`math\integrate\lmx_quadpack_G_K41`](../../docs/core_catalog/bindings/math.lm2#L3335)

  **Call shape:**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_G_K41(f := input_f; a := input_a; b := input_b; abserr := input_abserr; resabs := input_resabs; resasc := input_resasc; user_data := input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_quadpack.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_64922beb7488b62e).

- [`math\integrate\lmx_quadpack_G_K51`](../../docs/core_catalog/bindings/math.lm2#L3346)

  **Call shape:**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_G_K51(f := input_f; a := input_a; b := input_b; abserr := input_abserr; resabs := input_resabs; resasc := input_resasc; user_data := input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_quadpack.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_dba2592ecfa43e3e).

- [`math\integrate\lmx_quadpack_G_K61`](../../docs/core_catalog/bindings/math.lm2#L3357)

  **Call shape:**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_G_K61(f := input_f; a := input_a; b := input_b; abserr := input_abserr; resabs := input_resabs; resasc := input_resasc; user_data := input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_quadpack.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L22)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_eb980b36bb702032).

- [`math\integrate\lmx_sparse_cc`](../../docs/core_catalog/bindings/math.lm2#L3876)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_cc(n := input_n; x := input_x; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L11)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_fa156a7169e8f8e5).

- [`math\integrate\lmx_sparse_cce_order`](../../docs/core_catalog/bindings/math.lm2#L3682)

  **LMX example:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_cce_order(3)
  ```

  Source-grounded example from the component help. Expected result: 5. Execution: NOT_RUN.

  Source: [lmx_sparse_grid_hw.h:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L8)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_3f328afa80aba66f).

- [`math\integrate\lmx_sparse_ccl_order`](../../docs/core_catalog/bindings/math.lm2#L3687)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_ccl_order(l := input_l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:9](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L9)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_0bb0caf1568caef1).

- [`math\integrate\lmx_sparse_ccs_order`](../../docs/core_catalog/bindings/math.lm2#L3692)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_ccs_order(l := input_l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:10](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L10)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_a03526b6db4d8f63).

- [`math\integrate\lmx_sparse_gqn`](../../docs/core_catalog/bindings/math.lm2#L3883)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_gqn(n := input_n; x := input_x; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_054f664d7cc7334b).

- [`math\integrate\lmx_sparse_gqn2_order`](../../docs/core_catalog/bindings/math.lm2#L3697)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_gqn2_order(l := input_l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_ae2124eb7d074bc9).

- [`math\integrate\lmx_sparse_gqn_order`](../../docs/core_catalog/bindings/math.lm2#L3702)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_gqn_order(l := input_l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_f71b55cd3e6f56bf).

- [`math\integrate\lmx_sparse_gqu`](../../docs/core_catalog/bindings/math.lm2#L3890)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_gqu(n := input_n; x := input_x; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_71a0683b022c6735).

- [`math\integrate\lmx_sparse_gqu_order`](../../docs/core_catalog/bindings/math.lm2#L3707)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_gqu_order(l := input_l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_bdbbee1ccb7cb112).

- [`math\integrate\lmx_sparse_kpn`](../../docs/core_catalog/bindings/math.lm2#L3897)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_kpn(n := input_n; x := input_x; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_a1aab498d4e8cea6).

- [`math\integrate\lmx_sparse_kpn_order`](../../docs/core_catalog/bindings/math.lm2#L3712)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_kpn_order(l := input_l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_f756b6934fee4c63).

- [`math\integrate\lmx_sparse_kpu`](../../docs/core_catalog/bindings/math.lm2#L3904)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_kpu(n := input_n; x := input_x; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_de3c2cb2f132d4a4).

- [`math\integrate\lmx_sparse_kpu_order`](../../docs/core_catalog/bindings/math.lm2#L3717)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_kpu_order(l := input_l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_36c3d264245cd136).

- [`math\integrate\lmx_sparse_quad_rule_print`](../../docs/core_catalog/bindings/math.lm2#L4114)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_quad_rule_print(m := input_m; n := input_n; x := input_x; w := input_w; title := input_title)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_4d71ee1acfcfe636).

- [`math\integrate\lmx_sparse_rule_adjust`](../../docs/core_catalog/bindings/math.lm2#L3801)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_rule_adjust(a := input_a; b := input_b; c := input_c; d := input_d; n := input_n; x := input_x; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_b9402640310133f9).

- [`math\integrate\lmx_sparse_rule_sort`](../../docs/core_catalog/bindings/math.lm2#L4097)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_rule_sort(m := input_m; n := input_n; x := input_x; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_f9361a2476db9801).

- [`math\integrate\lmx_stroud_rule_adjust`](../../docs/core_catalog/bindings/math.lm2#L5835)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_rule_adjust(a := input_a; b := input_b; c := input_c; d := input_d; order := input_order; x := input_x; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L225)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_6b1e9ebcdcbfdfc7).

<a id="example-capi_3f328afa80aba66f"></a>
### Example: `math\integrate\lmx_sparse_cce_order`

Compute the Clenshaw-Curtis exponential rule order at level 3.

```lm2
Examples:
    usage:
        int: l 3
        return: int
        run:
            return: math\integrate\lmx_sparse_cce_order(l := l)
```

With these initialized values, the call in CODE is:

```lm2
C99Help_base_sparse_grid_hw\Examples\usage\run()
```

The check expects the native result: `5`.

[LMX example](../../docs/core_catalog/bindings/base_sparse_grid_hw.help.lm2#L41) · [LMX test](../../docs/core_catalog/bindings/base_sparse_grid_hw.help.lm2#L53)

Test execution status: `NOT_RUN`.

The source checks cover these cases:

| Arguments | Result |
| --- | --- |
| `l := 3` | `5` |
| `l := 1` | `1` |

<a id="purpose-sparse"></a>
## Sparse grids

Dimension and level define a sparse grid. Determine the output size before obtaining its points and weights in prepared arrays.

| Arguments | Meaning and use |
| --- | --- |
| `dim`, `d`, `m` | Grid/matrix dimension as used by the function. |
| `k`, `n`, `nr`, `mn` | Sparse-grid level and point/element counts. |
| `x`, `a` | Node coordinates or the numeric array being processed. |
| `seed` | Mutable random-generator state in auxiliary operations. |
| `roff`, `i`, `j`, `i1`, `i2`, `ilo`, `jlo`, `ihi`, `jhi` | Offset/indices and bounds of the selected array region. |

- [`math\integrate\lmx_sparse_fn_integral`](../../docs/core_catalog/bindings/math.lm2#L3631)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_fn_integral(d := input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L12)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_d9a08dbbd164a0cd).

- [`math\integrate\lmx_sparse_fn_value`](../../docs/core_catalog/bindings/math.lm2#L4075)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_fn_value(d := input_d; n := input_n; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_243072d639cc1dc5).

- [`math\integrate\lmx_sparse_fu_integral`](../../docs/core_catalog/bindings/math.lm2#L3636)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_fu_integral(d := input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L14)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_f5494d257c69f42e).

- [`math\integrate\lmx_sparse_fu_value`](../../docs/core_catalog/bindings/math.lm2#L4082)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_fu_value(d := input_d; n := input_n; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L15)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_f034acd3ce33d027).

- [`math\integrate\lmx_sparse_get_seq`](../../docs/core_catalog/bindings/math.lm2#L3622)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_get_seq(d := input_d; norm := input_norm; seq_num := input_seq_num)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L16)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_825e28996303e99b).

- [`math\integrate\lmx_sparse_i4_choose`](../../docs/core_catalog/bindings/math.lm2#L3737)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_i4_choose(n := input_n; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L22)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_32d2ef686613e5ab).

- [`math\integrate\lmx_sparse_i4_factorial2`](../../docs/core_catalog/bindings/math.lm2#L3726)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_i4_factorial2(n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L23)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_6a4ebd4d5476d844).

- [`math\integrate\lmx_sparse_i4_max`](../../docs/core_catalog/bindings/math.lm2#L3656)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_i4_max(i1 := input_i1; i2 := input_i2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_f1098ad99975f5bd).

- [`math\integrate\lmx_sparse_i4_min`](../../docs/core_catalog/bindings/math.lm2#L3662)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_i4_min(i1 := input_i1; i2 := input_i2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_35f0ec3f3cabee4a).

- [`math\integrate\lmx_sparse_i4_mop`](../../docs/core_catalog/bindings/math.lm2#L3645)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_i4_mop(i := input_i)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_af88064caed3e68e).

- [`math\integrate\lmx_sparse_i4_power`](../../docs/core_catalog/bindings/math.lm2#L3673)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_i4_power(i := input_i; j := input_j)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_f2d8ab7c06fde24b).

- [`math\integrate\lmx_sparse_i4mat_print`](../../docs/core_catalog/bindings/math.lm2#L4243)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_i4mat_print(m := input_m; n := input_n; a := input_a; title := input_title)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L28)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_b748b42163c8afa5).

- [`math\integrate\lmx_sparse_i4mat_print_some`](../../docs/core_catalog/bindings/math.lm2#L4228)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_i4mat_print_some(m := input_m; n := input_n; a := input_a; ilo := input_ilo; jlo := input_jlo; ihi := input_ihi; jhi := input_jhi; title := input_title)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_b34539324294eec9).

- [`math\integrate\lmx_sparse_i4vec_cum0_new`](../../docs/core_catalog/bindings/math.lm2#L4018)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_i4vec_cum0_new(n := input_n; a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_1d0abb9cdf9922b3).

- [`math\integrate\lmx_sparse_i4vec_print`](../../docs/core_catalog/bindings/math.lm2#L4054)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_i4vec_print(n := input_n; a := input_a; title := input_title)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_23a5d0bfa4e94e7d).

- [`math\integrate\lmx_sparse_i4vec_product`](../../docs/core_catalog/bindings/math.lm2#L4001)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_i4vec_product(n := input_n; a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_c206b04bde242206).

- [`math\integrate\lmx_sparse_i4vec_sum`](../../docs/core_catalog/bindings/math.lm2#L4007)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_i4vec_sum(n := input_n; a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_dc74f509b3ff66a9).

- [`math\integrate\lmx_sparse_i4vec_transpose_print`](../../docs/core_catalog/bindings/math.lm2#L4061)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_i4vec_transpose_print(n := input_n; a := input_a; title := input_title)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_39df382874b79cad).

- [`math\integrate\lmx_sparse_num_seq`](../../docs/core_catalog/bindings/math.lm2#L3743)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_num_seq(n := input_n; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_131b799265049547).

- [`math\integrate\lmx_sparse_nwspgr`](../../docs/core_catalog/bindings/math.lm2#L3780)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_nwspgr(rule := input_rule; rule_order := input_rule_order; dim := input_dim; k := input_k; r_size := input_r_size; s_size := input_s_size; nodes := input_nodes; weights := input_weights)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_8ef60fba332a9c76).

- [`math\integrate\lmx_sparse_nwspgr_size`](../../docs/core_catalog/bindings/math.lm2#L3757)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_nwspgr_size(rule_order := input_rule_order; dim := input_dim; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_40334215c1498655).

- [`math\integrate\lmx_sparse_r8_uniform_01`](../../docs/core_catalog/bindings/math.lm2#L4309)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8_uniform_01(seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_dfc10c309502fbe4).

- [`math\integrate\lmx_sparse_r8cvv_offset`](../../docs/core_catalog/bindings/math.lm2#L3990)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8cvv_offset(m := input_m; nr := input_nr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_dded2b400a27c4fb).

- [`math\integrate\lmx_sparse_r8cvv_print`](../../docs/core_catalog/bindings/math.lm2#L3958)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8cvv_print(mn := input_mn; a := input_a; m := input_m; roff := input_roff; title := input_title)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_b7e47b9e7be4a1b6).

- [`math\integrate\lmx_sparse_r8cvv_rget_new`](../../docs/core_catalog/bindings/math.lm2#L3941)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8cvv_rget_new(mn := input_mn; a := input_a; m := input_m; roff := input_roff; i := input_i)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_8d6e703a8830ddf7).

- [`math\integrate\lmx_sparse_r8cvv_rset`](../../docs/core_catalog/bindings/math.lm2#L3923)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8cvv_rset(mn := input_mn; a := input_a; m := input_m; roff := input_roff; i := input_i; ai := input_ai)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_87e59a5c74bba415).

- [`math\integrate\lmx_sparse_r8mat_normal_01_new`](../../docs/core_catalog/bindings/math.lm2#L4257)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8mat_normal_01_new(m := input_m; n := input_n; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_d69cc6c96f475a19).

- [`math\integrate\lmx_sparse_r8mat_transpose_print`](../../docs/core_catalog/bindings/math.lm2#L4205)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8mat_transpose_print(m := input_m; n := input_n; a := input_a; title := input_title)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_4a168f806e29c712).

- [`math\integrate\lmx_sparse_r8mat_transpose_print_some`](../../docs/core_catalog/bindings/math.lm2#L4190)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8mat_transpose_print_some(m := input_m; n := input_n; a := input_a; ilo := input_ilo; jlo := input_jlo; ihi := input_ihi; jhi := input_jhi; title := input_title)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_26cf9f010176a88f).

- [`math\integrate\lmx_sparse_r8mat_uniform_01_new`](../../docs/core_catalog/bindings/math.lm2#L4264)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8mat_uniform_01_new(m := input_m; n := input_n; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_79507666fe5f37b4).

- [`math\integrate\lmx_sparse_r8vec_copy`](../../docs/core_catalog/bindings/math.lm2#L3864)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8vec_copy(n := input_n; a1 := input_a1; a2 := input_a2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_2d856230c5e48b71).

- [`math\integrate\lmx_sparse_r8vec_direct_product`](../../docs/core_catalog/bindings/math.lm2#L4167)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8vec_direct_product(factor_index := input_factor_index; factor_order := input_factor_order; factor_value := input_factor_value; factor_num := input_factor_num; point_num := input_point_num; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_70a197e5934a0973).

- [`math\integrate\lmx_sparse_r8vec_direct_product2`](../../docs/core_catalog/bindings/math.lm2#L4149)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8vec_direct_product2(factor_index := input_factor_index; factor_order := input_factor_order; factor_value := input_factor_value; factor_num := input_factor_num; point_num := input_point_num; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_c51bfc183c00966c).

- [`math\integrate\lmx_sparse_r8vec_dot_product`](../../docs/core_catalog/bindings/math.lm2#L3852)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8vec_dot_product(n := input_n; a1 := input_a1; a2 := input_a2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_9ac12f74d9bc8647).

- [`math\integrate\lmx_sparse_r8vec_normal_01_new`](../../docs/core_catalog/bindings/math.lm2#L4276)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8vec_normal_01_new(n := input_n; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_df9e8b5ad8dfe5d4).

- [`math\integrate\lmx_sparse_r8vec_print`](../../docs/core_catalog/bindings/math.lm2#L3971)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8vec_print(n := input_n; a := input_a; title := input_title)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_59e36911b4825f45).

- [`math\integrate\lmx_sparse_r8vec_sum`](../../docs/core_catalog/bindings/math.lm2#L3813)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8vec_sum(n := input_n; a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L64)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_1e1fc2a0f21cba3a).

- [`math\integrate\lmx_sparse_r8vec_transpose_print`](../../docs/core_catalog/bindings/math.lm2#L3978)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8vec_transpose_print(n := input_n; a := input_a; title := input_title)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_c275a9d34f8ccf4a).

- [`math\integrate\lmx_sparse_r8vec_uniform_01_new`](../../docs/core_catalog/bindings/math.lm2#L4282)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8vec_uniform_01_new(n := input_n; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_b451e74d53563739).

- [`math\integrate\lmx_sparse_sort_heap_external`](../../docs/core_catalog/bindings/math.lm2#L4299)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_sort_heap_external(n := input_n; indx := input_indx; i := input_i; j := input_j; isgn := input_isgn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_2e76b0db8c0f4d12).

- [`math\integrate\lmx_sparse_symmetric_sparse_size`](../../docs/core_catalog/bindings/math.lm2#L4130)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_symmetric_sparse_size(nr := input_nr; dim := input_dim; nodes := input_nodes; x0 := input_x0)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_aef59598771a4dfc).

- [`math\integrate\lmx_sparse_tensor_product`](../../docs/core_catalog/bindings/math.lm2#L4041)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_tensor_product(d := input_d; order1d := input_order1d; n1d := input_n1d; x1d := input_x1d; w1d := input_w1d; n := input_n; xnd := input_xnd; wnd := input_wnd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_2e10068388e92b71).

- [`math\integrate\lmx_sparse_tensor_product_cell`](../../docs/core_catalog/bindings/math.lm2#L3838)

  **Call shape:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_tensor_product_cell(nc := input_nc; xc := input_xc; wc := input_wc; dim := input_dim; nr := input_nr; roff := input_roff; np := input_np; xp := input_xp; wp := input_wp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sparse_grid_hw.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_05de92f1b3ab9f8d).

<a id="purpose-adaptive"></a>
## Adaptive integration

The integrand method synchronously returns a value at the requested point. Bounds and absolute and relative tolerances define the problem; the returned error estimate helps assess the result.

| Arguments | Meaning and use |
| --- | --- |
| `f`, `func`, `user_data` | Synchronous integrand and its user data. |
| `a`, `b` | Integration bounds. |
| `epsabs`, `epsrel` | Requested absolute and relative error tolerances. |
| `abserr`, `neval`, `ier` | Estimated error, function-evaluation count and completion code. |
| `omega`, `integr`, `alfa`, `beta`, `c` | Weight/singularity parameters: oscillation frequency, weight type, endpoint powers or Cauchy-singularity position. |
| `chebmo`, `maxp1` | Work table of Chebyshev moments and its size. |

- [`math\integrate\c99_quad_dqagi`](../../docs/core_catalog/bindings/math.lm2#L2774)

  inf=1: [bound,+infinity); inf=-1: (-infinity,bound]; inf=2: entire real line.

  **Call shape:**

  ```lm2
  math\integrate\cquadpack\c99_quad_dqagi(func := input_func; bound := input_bound; inf := input_inf; epsabs := input_epsabs; epsrel := input_epsrel; abserr := input_abserr; neval := input_neval; ier := input_ier)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [c99_quad.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_quad.h#L22) · [c99_quad.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_quad.h#L23)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_7b935e9c40a7af12).

- [`math\integrate\c99_quad_dqags`](../../docs/core_catalog/bindings/math.lm2#L2728)

  Simple callbacks matching the proposed interface; use lmx_quadpack_* when a callback needs userdata. Invalid arguments return NAN and ier=6 when supplied.

  **Call shape:**

  ```lm2
  math\integrate\cquadpack\c99_quad_dqags(func := input_func; a := input_a; b := input_b; epsabs := input_epsabs; epsrel := input_epsrel; abserr := input_abserr; neval := input_neval; ier := input_ier)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [c99_quad.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_quad.h#L17) · [c99_quad.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_quad.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_38c8a21c4af2c115).

- [`math\integrate\c99_quad_dqk21`](../../docs/core_catalog/bindings/math.lm2#L2749)

  CQUADPACK's native 21-point routine is named G_K21, not dqk21.

  **Call shape:**

  ```lm2
  math\integrate\cquadpack\c99_quad_dqk21(func := input_func; a := input_a; b := input_b; abserr := input_abserr; resabs := input_resabs; resasc := input_resasc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [c99_quad.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_quad.h#L25) · [c99_quad.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_quad.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_54d41e5bca757aee).

- [`math\integrate\c99_quad_qmc_sobol`](../../docs/core_catalog/bindings/math.lm2#L2793)

  Deterministic Sobol quadrature on [0,1]^dim; no probabilistic error estimate. This convenient wrapper intentionally limits dim to 40; native Sobol supports up to 1111. Invalid arguments/nonfinite integrand results return NAN. The first sample is the all-zero point, so endpoint singularities need care.

  **Call shape:**

  ```lm2
  math\integrate\cquadpack\c99_quad_qmc_sobol(func := input_func; dim := input_dim; num_samples := input_num_samples; userdata := input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [c99_quad.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_quad.h#L29) · [c99_quad.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_quad.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_bfe184924f58ef50).

- [`math\integrate\lmx_quadpack_dqag`](../../docs/core_catalog/bindings/math.lm2#L2968)

  **Call shape:**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqag(f := input_f; a := input_a; b := input_b; epsabs := input_epsabs; epsrel := input_epsrel; irule := input_irule; abserr := input_abserr; neval := input_neval; ier := input_ier; user_data := input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_quadpack.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_a382b3fa4037ba3e).

- [`math\integrate\lmx_quadpack_dqage`](../../docs/core_catalog/bindings/math.lm2#L2940)

  **Call shape:**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqage(f := input_f; a := input_a; b := input_b; epsabs := input_epsabs; epsrel := input_epsrel; irule := input_irule; abserr := input_abserr; neval := input_neval; ier := input_ier; last := input_last; user_data := input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_quadpack.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_219e355f12062827).

- [`math\integrate\lmx_quadpack_dqagi`](../../docs/core_catalog/bindings/math.lm2#L3383)

  **Call shape:**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqagi(f := input_f; bound := input_bound; inf := input_inf; epsabs := input_epsabs; epsrel := input_epsrel; abserr := input_abserr; neval := input_neval; ier := input_ier; user_data := input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_quadpack.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_9389898cca6fcde1).

- [`math\integrate\lmx_quadpack_dqagp`](../../docs/core_catalog/bindings/math.lm2#L3279)

  **Call shape:**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqagp(f := input_f; a := input_a; b := input_b; npts2 := input_npts2; points := input_points; epsabs := input_epsabs; epsrel := input_epsrel; abserr := input_abserr; neval := input_neval; ier := input_ier; user_data := input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_quadpack.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_72153020ea6b03ef).

- [`math\integrate\lmx_quadpack_dqags`](../../docs/core_catalog/bindings/math.lm2#L3042)

  **Call shape:**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqags(f := input_f; a := input_a; b := input_b; epsabs := input_epsabs; epsrel := input_epsrel; abserr := input_abserr; neval := input_neval; ier := input_ier; user_data := input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_quadpack.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_81215fa712490452).

- [`math\integrate\lmx_quadpack_dqawc`](../../docs/core_catalog/bindings/math.lm2#L2856)

  **Call shape:**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqawc(f := input_f; a := input_a; b := input_b; c := input_c; epsabs := input_epsabs; epsrel := input_epsrel; abserr := input_abserr; neval := input_neval; ier := input_ier; user_data := input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_quadpack.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_440b608fb8f9d7e0).

- [`math\integrate\lmx_quadpack_dqawce`](../../docs/core_catalog/bindings/math.lm2#L2870)

  **Call shape:**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqawce(f := input_f; a := input_a; b := input_b; c := input_c; epsabs := input_epsabs; epsrel := input_epsrel; abserr := input_abserr; neval := input_neval; ier := input_ier; user_data := input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_quadpack.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_0f4ff5e7194ca835).

- [`math\integrate\lmx_quadpack_dqawf`](../../docs/core_catalog/bindings/math.lm2#L3249)

  **Call shape:**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqawf(f := input_f; a := input_a; omega := input_omega; integr := input_integr; epsabs := input_epsabs; abserr := input_abserr; neval := input_neval; ier := input_ier; user_data := input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_quadpack.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_1fbd99f93a607102).

- [`math\integrate\lmx_quadpack_dqawfe`](../../docs/core_catalog/bindings/math.lm2#L3223)

  **Call shape:**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqawfe(f := input_f; a := input_a; omega := input_omega; integr := input_integr; epsabs := input_epsabs; limlst := input_limlst; maxp1 := input_maxp1; abserr := input_abserr; neval := input_neval; ier := input_ier; rslst := input_rslst; erlist := input_erlist; ierlst := input_ierlst; chebmo := input_chebmo; user_data := input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_quadpack.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_aafa8fef1ef45378).

- [`math\integrate\lmx_quadpack_dqawo`](../../docs/core_catalog/bindings/math.lm2#L3085)

  **Call shape:**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqawo(f := input_f; a := input_a; b := input_b; omega := input_omega; integr := input_integr; epsabs := input_epsabs; epsrel := input_epsrel; abserr := input_abserr; neval := input_neval; ier := input_ier; user_data := input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_quadpack.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_e6e672d3c4396ba9).

- [`math\integrate\lmx_quadpack_dqaws`](../../docs/core_catalog/bindings/math.lm2#L3000)

  **Call shape:**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqaws(f := input_f; a := input_a; b := input_b; alfa := input_alfa; beta := input_beta; wgtfunc := input_wgtfunc; epsabs := input_epsabs; epsrel := input_epsrel; abserr := input_abserr; neval := input_neval; ier := input_ier; user_data := input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_quadpack.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_a4952e18580db977).

- [`math\integrate\lmx_quadpack_dqawse`](../../docs/core_catalog/bindings/math.lm2#L3016)

  **Call shape:**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqawse(f := input_f; a := input_a; b := input_b; alfa := input_alfa; beta := input_beta; wgtfunc := input_wgtfunc; epsabs := input_epsabs; epsrel := input_epsrel; abserr := input_abserr; neval := input_neval; ier := input_ier; user_data := input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_quadpack.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_b02dabc0d587e44b).

- [`math\integrate\lmx_quadpack_dqc25c`](../../docs/core_catalog/bindings/math.lm2#L3185)

  **Call shape:**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqc25c(f := input_f; a := input_a; b := input_b; c := input_c; abserr := input_abserr; krul := input_krul; neval := input_neval; user_data := input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_quadpack.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_cd789348e974e9da).

- [`math\integrate\lmx_quadpack_dqc25o`](../../docs/core_catalog/bindings/math.lm2#L3161)

  **Call shape:**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqc25o(f := input_f; a := input_a; b := input_b; omega := input_omega; integr := input_integr; nrmom := input_nrmom; maxp1 := input_maxp1; ksave := input_ksave; abserr := input_abserr; neval := input_neval; resabs := input_resabs; resasc := input_resasc; momcom := input_momcom; chebmo := input_chebmo; user_data := input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_quadpack.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_7aa5e37a0eea92f0).

- [`math\integrate\lmx_quadpack_dqc25s`](../../docs/core_catalog/bindings/math.lm2#L2910)

  **Call shape:**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqc25s(f := input_f; a := input_a; b := input_b; bl := input_bl; br := input_br; alfa := input_alfa; beta := input_beta; ri := input_ri; rj := input_rj; rg := input_rg; rh := input_rh; abserr := input_abserr; resasc := input_resasc; wgtfunc := input_wgtfunc; nev := input_nev; user_data := input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_quadpack.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_ac5d8c554e2f2dc9).

- [`math\integrate\lmx_quadpack_dqcheb`](../../docs/core_catalog/bindings/math.lm2#L3543)

  **Call shape:**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqcheb(x := input_x; fval := input_fval; cheb12 := input_cheb12; cheb24 := input_cheb24)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_quadpack.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_cc67f6ee532b4a27).

- [`math\integrate\lmx_quadpack_dqext`](../../docs/core_catalog/bindings/math.lm2#L3528)

  **Call shape:**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqext(n := input_n; epstab := input_epstab; abserr := input_abserr; res3la := input_res3la; nres := input_nres)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_quadpack.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_77bfb95c3e90f9c8).

- [`math\integrate\lmx_quadpack_dqfour`](../../docs/core_catalog/bindings/math.lm2#L3123)

  **Call shape:**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqfour(f := input_f; a := input_a; b := input_b; omega := input_omega; integr := input_integr; epsabs := input_epsabs; epsrel := input_epsrel; icall := input_icall; maxp1 := input_maxp1; abserr := input_abserr; neval := input_neval; ier := input_ier; momcom := input_momcom; chebmo := input_chebmo; user_data := input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_quadpack.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_09e8995e5e6c6360).

- [`math\integrate\lmx_quadpack_dqmomo`](../../docs/core_catalog/bindings/math.lm2#L3431)

  **Call shape:**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqmomo(alfa := input_alfa; beta := input_beta; ri := input_ri; rj := input_rj; rg := input_rg; rh := input_rh; wgtfunc := input_wgtfunc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_quadpack.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_02c064fd694cb0a5).

- [`math\integrate\lmx_quadpack_dqng`](../../docs/core_catalog/bindings/math.lm2#L3055)

  **Call shape:**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqng(f := input_f; a := input_a; b := input_b; epsabs := input_epsabs; epsrel := input_epsrel; abserr := input_abserr; neval := input_neval; ier := input_ier; user_data := input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_quadpack.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_aae7fd6985114d60).

- [`math\integrate\lmx_quadpack_dqsort`](../../docs/core_catalog/bindings/math.lm2#L3510)

  **Call shape:**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqsort(limit := input_limit; last := input_last; maxerr := input_maxerr; ermax := input_ermax; elist := input_elist; iord := input_iord; nrmax := input_nrmax)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_quadpack.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_60c93f9fa0e1d57b).

- [`math\integrate\lmx_quadpack_dqwgtc`](../../docs/core_catalog/bindings/math.lm2#L3470)

  **LMX example:**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqwgtc(3.0; 1.0; 0.0; 0.0; 0.0; 0)
  ```

  Source-grounded example from the component help. Expected result: 0.5. Execution: NOT_RUN.

  Source: [lmx_quadpack.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_1ac1cfcc2ebda39f).

- [`math\integrate\lmx_quadpack_dqwgto`](../../docs/core_catalog/bindings/math.lm2#L3489)

  **Call shape:**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqwgto(x := input_x; omega := input_omega; p2 := input_p2; p3 := input_p3; p4 := input_p4; integr := input_integr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_quadpack.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_fd00fcd6e99cabca).

- [`math\integrate\lmx_quadpack_dqwgts`](../../docs/core_catalog/bindings/math.lm2#L3451)

  **Call shape:**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqwgts(x := input_x; a := input_a; b := input_b; alpha := input_alpha; beta := input_beta; integr := input_integr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_quadpack.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_33fa07ad58d3ad1a).

<a id="example-capi_1ac1cfcc2ebda39f"></a>
### Example: `math\integrate\lmx_quadpack_dqwgtc`

Evaluate the Cauchy weight 1/(x-c) at x=3 and c=1.

```lm2
Examples:
    usage:
        double: x 3.0
        double: c 1.0
        double: p2 0.0
        double: p3 0.0
        double: p4 0.0
        int: kp 0
        return: double
        run:
            return: math\integrate\lmx_quadpack_dqwgtc(x := x; c := c; p2 := p2; p3 := p3; p4 := p4; kp := kp)
```

With these initialized values, the call in CODE is:

```lm2
C99Help_base_cquadpack\Examples\usage\run()
```

The check expects the native result: `0.5`.

[LMX example](../../docs/core_catalog/bindings/base_cquadpack.help.lm2#L46) · [LMX test](../../docs/core_catalog/bindings/base_cquadpack.help.lm2#L58)

Test execution status: `NOT_RUN`.

<a id="purpose-moments"></a>
## Moments, monomials and exact integrals

Exact monomial integrals and region volumes allow numerical rules to be checked against functions with known results.

| Arguments | Meaning and use |
| --- | --- |
| `expon`, `dim_num`, `n` | Coordinate exponents of the monomial and domain dimension. |
| `x`, `y`, `z`, `v`, `point_num` | Evaluation points and their count, or domain vertices. |
| `alpha`, `beta`, `r`, `r1`, `r2`, `theta1`, `theta2`, `h` | Weight and geometry parameters; sector angles are in radians. |

- [`math\integrate\lmx_stroud_c1_geg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L5874)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_c1_geg_monomial_integral(alpha := input_alpha; expon := input_expon)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L22)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_d30265383ff5ca27).

- [`math\integrate\lmx_stroud_c1_jac_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L5862)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_c1_jac_monomial_integral(alpha := input_alpha; beta := input_beta; expon := input_expon)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L23)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_1bdab8dbd676df1f).

- [`math\integrate\lmx_stroud_c1_leg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L4818)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_c1_leg_monomial_integral(expon := input_expon)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_cf09a54c2f25b567).

- [`math\integrate\lmx_stroud_ellipse_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4602)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ellipse_area_2d(r1 := input_r1; r2 := input_r2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L94)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_b6d5faaaa754c9b1).

- [`math\integrate\lmx_stroud_ep1_glg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L6169)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ep1_glg_monomial_integral(expon := input_expon; alpha := input_alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_832770604fa2bd8d).

- [`math\integrate\lmx_stroud_ep1_lag_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L4823)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ep1_lag_monomial_integral(expon := input_expon)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L132)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_46d810aa43eb3a4b).

- [`math\integrate\lmx_stroud_lens_half_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4678)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_lens_half_area_2d(r := input_r; theta1 := input_theta1; theta2 := input_theta2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L170)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_135a24308bbb4716).

- [`math\integrate\lmx_stroud_lens_half_h_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4727)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_lens_half_h_area_2d(r := input_r; h := input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L171)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_354fd849422721c6).

- [`math\integrate\lmx_stroud_lens_half_w_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4768)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_lens_half_w_area_2d(r := input_r; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L172)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_176d780814271bbe).

- [`math\integrate\lmx_stroud_monomial_value`](../../docs/core_catalog/bindings/math.lm2#L6672)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_monomial_value(dim_num := input_dim_num; point_num := input_point_num; x := input_x; expon := input_expon)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L173)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_9a3a7e6df36aa051).

- [`math\integrate\lmx_stroud_octahedron_unit_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L5023)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_octahedron_unit_volume_nd(n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_8c758c9e35d8c67a).

- [`math\integrate\lmx_stroud_parallelipiped_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4434)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_parallelipiped_volume_3d(x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L176)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_3dffc84cf54a6eda).

- [`math\integrate\lmx_stroud_parallelipiped_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L5907)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_parallelipiped_volume_nd(n := input_n; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L177)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_e1fc1a8b15d4f862).

<a id="purpose-utilities"></a>
## Numeric support operations

| Arguments | Meaning and use |
| --- | --- |
| `a`, `x`, `y`, `n` | Numeric arrays/vectors and their size. |
| `i`, `j`, `i1`, `i2`, `k`, `in`, `iout` | Indices, bounds or indices of elements being permuted. |
| `pivot`, `more` | Pivot permutation and iteration-continuation state. |
| `func`, `center`, `r`, `theta1` | Function callback and geometric evaluation parameters. |

- [`math\integrate\lmx_stroud_ellipse_circumference_2d`](../../docs/core_catalog/bindings/math.lm2#L4608)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ellipse_circumference_2d(r1 := input_r1; r2 := input_r2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_1d7a5a3499cf6da3).

- [`math\integrate\lmx_stroud_ellipse_eccentricity_2d`](../../docs/core_catalog/bindings/math.lm2#L4614)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ellipse_eccentricity_2d(r1 := input_r1; r2 := input_r2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L96)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_98e3616312addd46).

- [`math\integrate\lmx_stroud_i4_factorial`](../../docs/core_catalog/bindings/math.lm2#L4999)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_i4_factorial(n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L157)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_55c7d37256505edc).

- [`math\integrate\lmx_stroud_i4_factorial2`](../../docs/core_catalog/bindings/math.lm2#L5004)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_i4_factorial2(n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L158)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_686766daeca40dcd).

- [`math\integrate\lmx_stroud_i4_max`](../../docs/core_catalog/bindings/math.lm2#L4834)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_i4_max(i1 := input_i1; i2 := input_i2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L159)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_ec4b8edab8b710f0).

- [`math\integrate\lmx_stroud_i4_min`](../../docs/core_catalog/bindings/math.lm2#L4840)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_i4_min(i1 := input_i1; i2 := input_i2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L160)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_6da25bda5604ac78).

- [`math\integrate\lmx_stroud_i4_power`](../../docs/core_catalog/bindings/math.lm2#L4860)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_i4_power(i := input_i; j := input_j)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_79b18c5f020905a4).

- [`math\integrate\lmx_stroud_i4vec_sum`](../../docs/core_catalog/bindings/math.lm2#L6081)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_i4vec_sum(n := input_n; a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L162)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_70de51bb5a33c4ea).

- [`math\integrate\lmx_stroud_i4vec_zero`](../../docs/core_catalog/bindings/math.lm2#L6091)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_i4vec_zero(n := input_n; a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L163)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_dbf365fb3b64ed62).

- [`math\integrate\lmx_stroud_ksub_next2`](../../docs/core_catalog/bindings/math.lm2#L6776)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ksub_next2(n := input_n; k := input_k; a := input_a; in := input_in; iout := input_iout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L164)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_98eb53ce6a889d55).

- [`math\integrate\lmx_stroud_lens_half_2d`](../../docs/core_catalog/bindings/math.lm2#L5188)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_lens_half_2d(func := input_func; center := input_center; r := input_r; theta1 := input_theta1; theta2 := input_theta2; order := input_order)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L168)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_688a31987eff7ef5).

- [`math\integrate\lmx_stroud_octahedron_unit_nd`](../../docs/core_catalog/bindings/math.lm2#L5652)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_octahedron_unit_nd(func := input_func; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L174)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_2fac9c4d461dade6).

- [`math\integrate\lmx_stroud_qmdpt`](../../docs/core_catalog/bindings/math.lm2#L5814)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_qmdpt(func := input_func; n := input_n; nsub := input_nsub)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L197)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_91fbaec1439513f6).

- [`math\integrate\lmx_stroud_r8_asin`](../../docs/core_catalog/bindings/math.lm2#L4777)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8_asin(s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L204)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_06d730f60840ade4).

- [`math\integrate\lmx_stroud_r8_choose`](../../docs/core_catalog/bindings/math.lm2#L5054)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8_choose(n := input_n; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L205)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_dafb17e3da67d36c).

- [`math\integrate\lmx_stroud_r8_factorial`](../../docs/core_catalog/bindings/math.lm2#L5028)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8_factorial(n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L206)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_878fdb997abdcda7).

- [`math\integrate\lmx_stroud_r8_hyper_2f1`](../../docs/core_catalog/bindings/math.lm2#L4557)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8_hyper_2f1(a := input_a; b := input_b; c := input_c; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L207)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_df817a91b497b93a).

- [`math\integrate\lmx_stroud_r8_mop`](../../docs/core_catalog/bindings/math.lm2#L4849)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8_mop(i := input_i)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L208)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_a8f58ed01db375c3).

- [`math\integrate\lmx_stroud_r8_psi`](../../docs/core_catalog/bindings/math.lm2#L4786)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8_psi(xx := input_xx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L209)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_594e080715f4c13e).

- [`math\integrate\lmx_stroud_r8_swap`](../../docs/core_catalog/bindings/math.lm2#L6981)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8_swap(x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L210)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_fe1904e4d45e6e4a).

- [`math\integrate\lmx_stroud_r8_swap3`](../../docs/core_catalog/bindings/math.lm2#L6993)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8_swap3(x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L211)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_b372d6b809fb2caf).

- [`math\integrate\lmx_stroud_r8_uniform_01`](../../docs/core_catalog/bindings/math.lm2#L7003)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8_uniform_01(seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L212)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_113be0e0bd81cd96).

- [`math\integrate\lmx_stroud_r8ge_det`](../../docs/core_catalog/bindings/math.lm2#L6015)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8ge_det(n := input_n; a_lu := input_a_lu; pivot := input_pivot)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L213)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_78311f7283ee1eaa).

- [`math\integrate\lmx_stroud_r8ge_fa`](../../docs/core_catalog/bindings/math.lm2#L6028)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8ge_fa(n := input_n; a := input_a; pivot := input_pivot)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L214)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_3654498da42fab71).

- [`math\integrate\lmx_stroud_r8vec_dot_product`](../../docs/core_catalog/bindings/math.lm2#L5927)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8vec_dot_product(n := input_n; a1 := input_a1; a2 := input_a2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L215)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_291939d55f6b2d0d).

- [`math\integrate\lmx_stroud_r8vec_even_select`](../../docs/core_catalog/bindings/math.lm2#L6387)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8vec_even_select(n := input_n; xlo := input_xlo; xhi := input_xhi; ival := input_ival)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L216)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_a83af54682d689ff).

- [`math\integrate\lmx_stroud_r8vec_mirror_next`](../../docs/core_catalog/bindings/math.lm2#L5886)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8vec_mirror_next(n := input_n; a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L217)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_7385b5e6bc48357d).

- [`math\integrate\lmx_stroud_r8vec_print`](../../docs/core_catalog/bindings/math.lm2#L6041)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8vec_print(n := input_n; a := input_a; title := input_title)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L218)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_03e5a330d4dbcb28).

- [`math\integrate\lmx_stroud_r8vec_zero`](../../docs/core_catalog/bindings/math.lm2#L5896)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8vec_zero(n := input_n; a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L219)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_fe3874572f45b73b).

- [`math\integrate\lmx_stroud_s_len_trim`](../../docs/core_catalog/bindings/math.lm2#L6970)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_s_len_trim(s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L227)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_2db24fdd5bc2ff0a).

- [`math\integrate\lmx_stroud_subset_gray_next`](../../docs/core_catalog/bindings/math.lm2#L6146)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_subset_gray_next(n := input_n; a := input_a; more := input_more; ncard := input_ncard; iadd := input_iadd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L279)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_db077263fe2bcc74).

- [`math\integrate\lmx_stroud_vec_lex_next`](../../docs/core_catalog/bindings/math.lm2#L6759)

  **Call shape:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_vec_lex_next(dim_num := input_dim_num; base := input_base; a := input_a; more := input_more)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_stroud.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L337)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_c132bc5496d5f0bb).

[All operator groups](../operators.en.md)
