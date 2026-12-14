# Numerical integration

Numerical integration — the CQUADPACK, Sparse Grid HW and Stroud Rule libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math.integrate`.

Choose the integration region and weight before selecting a quadrature rule or adaptive algorithm. Nodes and weights define a weighted sum of function values; an adaptive method also refines the partition using an error estimate.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| CQUADPACK | [Help](../../docs/core_catalog/bindings/base_cquadpack.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_cquadpack.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L2926) | Numerical integration with adaptive subdivision and weight functions. |
| Sparse Grid HW | [Help](../../docs/core_catalog/bindings/base_sparse_grid_hw.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L3782) | Clenshaw-Curtis and other sparse-grid rules for multivariate quadrature. |
| Stroud Rule | [Help](../../docs/core_catalog/bindings/base_stroud_rule.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_stroud_rule.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L4595) | Multidimensional numerical integration and region volumes. |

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

- [`math.integrate\lmx_stroud_cn_geg_00_1`](../../docs/core_catalog/bindings/math.lm2#L6838)

  **Call shape [`lmx_stroud_cn_geg_00_1`](../../docs/core_catalog/bindings/math.lm2#L6838):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_cn_geg_00_1(input_n input_alpha input_o input_x input_w)
  ```

  **C implementation:** [stroud_rule.c:3543 (cn_geg_00_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3543)

  Source: [lmx_stroud.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-52) · [LMX adapter: math.lm2:6827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6827) · [stroud_rule.c:3579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3579)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_e69f21b031d76d1d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_cn_geg_00_1_size`](../../docs/core_catalog/bindings/math.lm2#L6399)

  **Call shape [`lmx_stroud_cn_geg_00_1_size`](../../docs/core_catalog/bindings/math.lm2#L6399):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_cn_geg_00_1_size(input_n input_alpha)
  ```

  **C implementation:** [stroud_rule.c:3620 (cn_geg_00_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3620)

  Source: [lmx_stroud.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-53) · [LMX adapter: math.lm2:6392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6392) · [stroud_rule.c:3656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3656)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_14b5bd5cc7148e3e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_cn_geg_01_1`](../../docs/core_catalog/bindings/math.lm2#L6847)

  **Call shape [`lmx_stroud_cn_geg_01_1`](../../docs/core_catalog/bindings/math.lm2#L6847):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_cn_geg_01_1(input_n input_alpha input_o input_x input_w)
  ```

  **C implementation:** [stroud_rule.c:3680 (cn_geg_01_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3680)

  Source: [lmx_stroud.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-54) · [LMX adapter: math.lm2:6827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6827) · [stroud_rule.c:3716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3716)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_792c48473feaf000).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_cn_geg_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L6405)

  **Call shape [`lmx_stroud_cn_geg_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L6405):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_cn_geg_01_1_size(input_n input_alpha)
  ```

  **C implementation:** [stroud_rule.c:3767 (cn_geg_01_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3767)

  Source: [lmx_stroud.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-55) · [LMX adapter: math.lm2:6392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6392) · [stroud_rule.c:3803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3803)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_f26c435625cf9050).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_cn_geg_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L6856)

  **Call shape [`lmx_stroud_cn_geg_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L6856):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_cn_geg_02_xiu(input_n input_alpha input_o input_x input_w)
  ```

  **C implementation:** [stroud_rule.c:3827 (cn_geg_02_xiu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3827)

  Source: [lmx_stroud.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-56) · [LMX adapter: math.lm2:6827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6827) · [stroud_rule.c:3872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3872)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_71c7da98339021d0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_cn_geg_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L6411)

  **Call shape [`lmx_stroud_cn_geg_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L6411):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_cn_geg_02_xiu_size(input_n input_alpha)
  ```

  **C implementation:** [stroud_rule.c:3948 (cn_geg_02_xiu_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3948)

  Source: [lmx_stroud.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-57) · [LMX adapter: math.lm2:6392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6392) · [stroud_rule.c:3993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3993)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_6098b458c3e91061).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_cn_geg_03_xiu`](../../docs/core_catalog/bindings/math.lm2#L6865)

  **Call shape [`lmx_stroud_cn_geg_03_xiu`](../../docs/core_catalog/bindings/math.lm2#L6865):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_cn_geg_03_xiu(input_n input_alpha input_o input_x input_w)
  ```

  **C implementation:** [stroud_rule.c:4017 (cn_geg_03_xiu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4017)

  Source: [lmx_stroud.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-58) · [LMX adapter: math.lm2:6827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6827) · [stroud_rule.c:4062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4062)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_f96b3e082d5727d6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_cn_geg_03_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L6417)

  **Call shape [`lmx_stroud_cn_geg_03_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L6417):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_cn_geg_03_xiu_size(input_n input_alpha)
  ```

  **C implementation:** [stroud_rule.c:4127 (cn_geg_03_xiu_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4127)

  Source: [lmx_stroud.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-59) · [LMX adapter: math.lm2:6392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6392) · [stroud_rule.c:4172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4172)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_61c8765f2641491f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_cn_geg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L6809)

  **Call shape [`lmx_stroud_cn_geg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L6809):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_cn_geg_monomial_integral(input_n input_alpha input_expon)
  ```

  **C implementation:** [stroud_rule.c:4196 (cn_geg_monomial_integral)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4196)

  Source: [lmx_stroud.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-60) · [LMX adapter: math.lm2:6800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6800) · [stroud_rule.c:4231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4231)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_ea9c2af2fcfcb492).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_cn_jac_00_1`](../../docs/core_catalog/bindings/math.lm2#L6773)

  **Call shape [`lmx_stroud_cn_jac_00_1`](../../docs/core_catalog/bindings/math.lm2#L6773):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_cn_jac_00_1(input_n input_alpha input_beta input_o input_x input_w)
  ```

  **C implementation:** [stroud_rule.c:4264 (cn_jac_00_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4264)

  Source: [lmx_stroud.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-61) · [LMX adapter: math.lm2:6760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6760) · [stroud_rule.c:4301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4301)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_f3b9239df41014be).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_cn_jac_00_1_size`](../../docs/core_catalog/bindings/math.lm2#L6661)

  **Call shape [`lmx_stroud_cn_jac_00_1_size`](../../docs/core_catalog/bindings/math.lm2#L6661):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_cn_jac_00_1_size(input_n input_alpha input_beta)
  ```

  **C implementation:** [stroud_rule.c:4350 (cn_jac_00_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4350)

  Source: [lmx_stroud.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-63) · [LMX adapter: math.lm2:6652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6652) · [stroud_rule.c:4386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4386)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_058f59116bd7ae10).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_cn_jac_01_1`](../../docs/core_catalog/bindings/math.lm2#L6784)

  **Call shape [`lmx_stroud_cn_jac_01_1`](../../docs/core_catalog/bindings/math.lm2#L6784):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_cn_jac_01_1(input_n input_alpha input_beta input_o input_x input_w)
  ```

  **C implementation:** [stroud_rule.c:4418 (cn_jac_01_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4418)

  Source: [lmx_stroud.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-64) · [LMX adapter: math.lm2:6760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6760) · [stroud_rule.c:4455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4455)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_a1e6f8e1b55e5e1c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_cn_jac_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L6669)

  **Call shape [`lmx_stroud_cn_jac_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L6669):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_cn_jac_01_1_size(input_n input_alpha input_beta)
  ```

  **C implementation:** [stroud_rule.c:4514 (cn_jac_01_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4514)

  Source: [lmx_stroud.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-66) · [LMX adapter: math.lm2:6652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6652) · [stroud_rule.c:4550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4550)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_0440c5b309b2d4ef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_cn_jac_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L6795)

  **Call shape [`lmx_stroud_cn_jac_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L6795):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_cn_jac_02_xiu(input_n input_alpha input_beta input_o input_x input_w)
  ```

  **C implementation:** [stroud_rule.c:4582 (cn_jac_02_xiu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4582)

  Source: [lmx_stroud.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-69) · [LMX adapter: math.lm2:6760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6760) · [stroud_rule.c:4628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4628)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_e68e2b611bd16758).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_cn_jac_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L6677)

  **Call shape [`lmx_stroud_cn_jac_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L6677):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_cn_jac_02_xiu_size(input_n input_alpha input_beta)
  ```

  **C implementation:** [stroud_rule.c:4713 (cn_jac_02_xiu_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4713)

  Source: [lmx_stroud.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-71) · [LMX adapter: math.lm2:6652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6652) · [stroud_rule.c:4758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4758)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_89f2f4dee6a03815).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_cn_jac_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L6755)

  **Call shape [`lmx_stroud_cn_jac_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L6755):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_cn_jac_monomial_integral(input_n input_alpha input_beta input_expon)
  ```

  **C implementation:** [stroud_rule.c:4790 (cn_jac_monomial_integral)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4790)

  Source: [lmx_stroud.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-67) · [LMX adapter: math.lm2:6745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6745) · [stroud_rule.c:4820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4820)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_49f70a3a7bfc106c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_cn_leg_01_1`](../../docs/core_catalog/bindings/math.lm2#L7011)

  **Call shape [`lmx_stroud_cn_leg_01_1`](../../docs/core_catalog/bindings/math.lm2#L7011):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_cn_leg_01_1(input_n input_o input_x input_w)
  ```

  **C implementation:** [stroud_rule.c:4846 (cn_leg_01_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4846)

  Source: [lmx_stroud.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-72) · [LMX adapter: math.lm2:7003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7003) · [stroud_rule.c:4878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4878)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_b776effc8a3c2eeb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_cn_leg_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L4963)

  **Call shape [`lmx_stroud_cn_leg_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L4963):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_cn_leg_01_1_size(input_n)
  ```

  **C implementation:** [stroud_rule.c:4910 (cn_leg_01_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4910)

  Source: [lmx_stroud.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-73) · [LMX adapter: math.lm2:4958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:4942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4942)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_6bb91a01010280b8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_cn_leg_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L7019)

  **Call shape [`lmx_stroud_cn_leg_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L7019):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_cn_leg_02_xiu(input_n input_o input_x input_w)
  ```

  **C implementation:** [stroud_rule.c:4957 (cn_leg_02_xiu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4957)

  Source: [lmx_stroud.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-74) · [LMX adapter: math.lm2:7003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7003) · [stroud_rule.c:4998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4998)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_cbe61848e0d74b3f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_cn_leg_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L4968)

  **Call shape [`lmx_stroud_cn_leg_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L4968):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_cn_leg_02_xiu_size(input_n)
  ```

  **C implementation:** [stroud_rule.c:5066 (cn_leg_02_xiu_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5066)

  Source: [lmx_stroud.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-75) · [LMX adapter: math.lm2:4958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:5107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5107)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_d4362c8c29e61711).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_cn_leg_03_1`](../../docs/core_catalog/bindings/math.lm2#L7027)

  **Call shape [`lmx_stroud_cn_leg_03_1`](../../docs/core_catalog/bindings/math.lm2#L7027):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_cn_leg_03_1(input_n input_o input_x input_w)
  ```

  **C implementation:** [stroud_rule.c:5122 (cn_leg_03_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5122)

  Source: [lmx_stroud.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-76) · [LMX adapter: math.lm2:7003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7003) · [stroud_rule.c:5167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5167)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_0d2b38adde2fa606).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

  <a id="scenario-more_science_square_energy_integral"></a>
  **Squared-distance integral over a square**

  A four-point Stroud rule integrates polynomials through degree three on [−1,1]². Integrate x²+y², reading both coordinates of one node before moving to the next.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"

  SquareEnergyIntegral:
      return: int
      run:
          [8]double: nodes
          [4]double: weights
          double:
              integral := 0
              mass := 0
          Standard\assert(math.integrate\lmx_stroud_cn_leg_03_1_size(2) = 4)
          math.integrate\lmx_stroud_cn_leg_03_1(2 4 @nodes[0] @weights[0])
          int: i := 0
          while: i < 4
              double:
                  x := nodes[2 * i]
                  y := nodes[2 * i + 1]
              integral := integral + weights[i] * (x * x + y * y)
              mass := mass + weights[i]
              i := i + 1
          Standard\assert(math.fabs(mass - 4) < 1e-12)
          Standard\assert(math.fabs(integral - 8.0 / 3.0) < 1e-12)
          Standard\puts("square area = 4; integral (x^2+y^2) = 8/3")
          return: 0
  ```

  The weights sum to area 4 and the integral is 8/3 within 10⁻¹². Checking the area guards against an incorrect weight normalization.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_square_energy_integral.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_square_energy_integral.lm3&lang=en&ref=main#line-1)

- [`math.integrate\lmx_stroud_cn_leg_03_1_size`](../../docs/core_catalog/bindings/math.lm2#L4973)

  **Call shape [`lmx_stroud_cn_leg_03_1_size`](../../docs/core_catalog/bindings/math.lm2#L4973):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_cn_leg_03_1_size(input_n)
  ```

  **C implementation:** [stroud_rule.c:5227 (cn_leg_03_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5227)

  Source: [lmx_stroud.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-77) · [LMX adapter: math.lm2:4958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:5269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5269)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_9ab55009c97ace03).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_cn_leg_03_xiu`](../../docs/core_catalog/bindings/math.lm2#L7035)

  **Call shape [`lmx_stroud_cn_leg_03_xiu`](../../docs/core_catalog/bindings/math.lm2#L7035):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_cn_leg_03_xiu(input_n input_o input_x input_w)
  ```

  **C implementation:** [stroud_rule.c:5284 (cn_leg_03_xiu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5284)

  Source: [lmx_stroud.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-78) · [LMX adapter: math.lm2:7003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7003) · [stroud_rule.c:5325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5325)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_1cad0adb909f1205).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_cn_leg_03_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L4978)

  **Call shape [`lmx_stroud_cn_leg_03_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L4978):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_cn_leg_03_xiu_size(input_n)
  ```

  **C implementation:** [stroud_rule.c:5383 (cn_leg_03_xiu_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5383)

  Source: [lmx_stroud.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-79) · [LMX adapter: math.lm2:4958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:5424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5424)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_f91b7a26995db3a1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_cn_leg_05_1`](../../docs/core_catalog/bindings/math.lm2#L7309)

  **Call shape [`lmx_stroud_cn_leg_05_1`](../../docs/core_catalog/bindings/math.lm2#L7309):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_cn_leg_05_1(input_n input_option input_o input_x input_w)
  ```

  **C implementation:** [stroud_rule.c:5439 (cn_leg_05_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5439)

  Source: [lmx_stroud.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-80) · [LMX adapter: math.lm2:7299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7299) · [stroud_rule.c:5481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5481)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_b9557d07e5b3d1a1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_cn_leg_05_1_size`](../../docs/core_catalog/bindings/math.lm2#L4983)

  **Call shape [`lmx_stroud_cn_leg_05_1_size`](../../docs/core_catalog/bindings/math.lm2#L4983):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_cn_leg_05_1_size(input_n)
  ```

  **C implementation:** [stroud_rule.c:5662 (cn_leg_05_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5662)

  Source: [lmx_stroud.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-81) · [LMX adapter: math.lm2:4958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:5704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5704)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_773ea8b4868cba1b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_cn_leg_05_2`](../../docs/core_catalog/bindings/math.lm2#L7043)

  **Call shape [`lmx_stroud_cn_leg_05_2`](../../docs/core_catalog/bindings/math.lm2#L7043):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_cn_leg_05_2(input_n input_o input_x input_w)
  ```

  **C implementation:** [stroud_rule.c:5719 (cn_leg_05_2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5719)

  Source: [lmx_stroud.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-82) · [LMX adapter: math.lm2:7003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7003) · [stroud_rule.c:5761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5761)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_9ef9a454ae21c815).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_cn_leg_05_2_size`](../../docs/core_catalog/bindings/math.lm2#L4988)

  **Call shape [`lmx_stroud_cn_leg_05_2_size`](../../docs/core_catalog/bindings/math.lm2#L4988):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_cn_leg_05_2_size(input_n)
  ```

  **C implementation:** [stroud_rule.c:5875 (cn_leg_05_2_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5875)

  Source: [lmx_stroud.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-83) · [LMX adapter: math.lm2:4958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:5917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5917)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_4ba8b64fe66829fa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_cn_leg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L6915)

  **Call shape [`lmx_stroud_cn_leg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L6915):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_cn_leg_monomial_integral(input_n input_expon)
  ```

  **C implementation:** [stroud_rule.c:5932 (cn_leg_monomial_integral)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5932)

  Source: [lmx_stroud.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-84) · [LMX adapter: math.lm2:6908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6908) · [stroud_rule.c:5964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5964)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_47f8576b21f5750a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_en_r2_01_1`](../../docs/core_catalog/bindings/math.lm2#L7051)

  **Call shape [`lmx_stroud_en_r2_01_1`](../../docs/core_catalog/bindings/math.lm2#L7051):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_en_r2_01_1(input_n input_o input_x input_w)
  ```

  **C implementation:** [stroud_rule.c:6856 (en_r2_01_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6856)

  Source: [lmx_stroud.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-99) · [LMX adapter: math.lm2:7003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7003) · [stroud_rule.c:6896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6896)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_17888aa5a879320f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_en_r2_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L4993)

  **Call shape [`lmx_stroud_en_r2_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L4993):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_en_r2_01_1_size(input_n)
  ```

  **C implementation:** [stroud_rule.c:6925 (en_r2_01_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6925)

  Source: [lmx_stroud.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-98) · [LMX adapter: math.lm2:4958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:6959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6959)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_69e6e1d6ee7836de).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_en_r2_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L7059)

  **Call shape [`lmx_stroud_en_r2_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L7059):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_en_r2_02_xiu(input_n input_o input_x input_w)
  ```

  **C implementation:** [stroud_rule.c:6974 (en_r2_02_xiu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6974)

  Source: [lmx_stroud.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-101) · [LMX adapter: math.lm2:7003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7003) · [stroud_rule.c:7015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7015)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_c567f3e65d243d98).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_en_r2_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L4998)

  **Call shape [`lmx_stroud_en_r2_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L4998):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_en_r2_02_xiu_size(input_n)
  ```

  **C implementation:** [stroud_rule.c:7081 (en_r2_02_xiu_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7081)

  Source: [lmx_stroud.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-100) · [LMX adapter: math.lm2:4958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:7114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7114)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_66643105b2f99693).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_en_r2_03_1`](../../docs/core_catalog/bindings/math.lm2#L7067)

  **Call shape [`lmx_stroud_en_r2_03_1`](../../docs/core_catalog/bindings/math.lm2#L7067):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_en_r2_03_1(input_n input_o input_x input_w)
  ```

  **C implementation:** [stroud_rule.c:7129 (en_r2_03_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7129)

  Source: [lmx_stroud.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-103) · [LMX adapter: math.lm2:7003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7003) · [stroud_rule.c:7169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7169)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_98a32c2f5121d91a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_en_r2_03_1_size`](../../docs/core_catalog/bindings/math.lm2#L5003)

  **Call shape [`lmx_stroud_en_r2_03_1_size`](../../docs/core_catalog/bindings/math.lm2#L5003):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_en_r2_03_1_size(input_n)
  ```

  **C implementation:** [stroud_rule.c:7212 (en_r2_03_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7212)

  Source: [lmx_stroud.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-102) · [LMX adapter: math.lm2:4958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:7246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7246)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_c64c3f7c9569ad5d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_en_r2_03_2`](../../docs/core_catalog/bindings/math.lm2#L7075)

  **Call shape [`lmx_stroud_en_r2_03_2`](../../docs/core_catalog/bindings/math.lm2#L7075):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_en_r2_03_2(input_n input_o input_x input_w)
  ```

  **C implementation:** [stroud_rule.c:7261 (en_r2_03_2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7261)

  Source: [lmx_stroud.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-105) · [LMX adapter: math.lm2:7003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7003) · [stroud_rule.c:7301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7301)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_52647cba0eabab94).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_en_r2_03_2_size`](../../docs/core_catalog/bindings/math.lm2#L5008)

  **Call shape [`lmx_stroud_en_r2_03_2_size`](../../docs/core_catalog/bindings/math.lm2#L5008):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_en_r2_03_2_size(input_n)
  ```

  **C implementation:** [stroud_rule.c:7367 (en_r2_03_2_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7367)

  Source: [lmx_stroud.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-104) · [LMX adapter: math.lm2:4958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:7401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7401)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_3624c52ef1c6345f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_en_r2_03_xiu`](../../docs/core_catalog/bindings/math.lm2#L7083)

  **Call shape [`lmx_stroud_en_r2_03_xiu`](../../docs/core_catalog/bindings/math.lm2#L7083):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_en_r2_03_xiu(input_n input_o input_x input_w)
  ```

  **C implementation:** [stroud_rule.c:7416 (en_r2_03_xiu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7416)

  Source: [lmx_stroud.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-106) · [LMX adapter: math.lm2:7003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7003) · [stroud_rule.c:7457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7457)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_f6f5e2bc311479f6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_en_r2_03_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L5013)

  **Call shape [`lmx_stroud_en_r2_03_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L5013):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_en_r2_03_xiu_size(input_n)
  ```

  **C implementation:** [stroud_rule.c:7507 (en_r2_03_xiu_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7507)

  Source: [lmx_stroud.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-107) · [LMX adapter: math.lm2:4958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:7548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7548)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_63f3037f3b547b7c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_en_r2_05_1`](../../docs/core_catalog/bindings/math.lm2#L7318)

  **Call shape [`lmx_stroud_en_r2_05_1`](../../docs/core_catalog/bindings/math.lm2#L7318):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_en_r2_05_1(input_n input_option input_o input_x input_w)
  ```

  **C implementation:** [stroud_rule.c:7563 (en_r2_05_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7563)

  Source: [lmx_stroud.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-109) · [LMX adapter: math.lm2:7299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7299) · [stroud_rule.c:7614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7614)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_8ccec4fb63a43774).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_en_r2_05_1_size`](../../docs/core_catalog/bindings/math.lm2#L5018)

  **Call shape [`lmx_stroud_en_r2_05_1_size`](../../docs/core_catalog/bindings/math.lm2#L5018):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_en_r2_05_1_size(input_n)
  ```

  **C implementation:** [stroud_rule.c:7842 (en_r2_05_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7842)

  Source: [lmx_stroud.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-108) · [LMX adapter: math.lm2:4958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:7876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7876)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_638308d5b8f5843a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_en_r2_05_2`](../../docs/core_catalog/bindings/math.lm2#L7091)

  **Call shape [`lmx_stroud_en_r2_05_2`](../../docs/core_catalog/bindings/math.lm2#L7091):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_en_r2_05_2(input_n input_o input_x input_w)
  ```

  **C implementation:** [stroud_rule.c:7891 (en_r2_05_2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7891)

  Source: [lmx_stroud.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-111) · [LMX adapter: math.lm2:7003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7003) · [stroud_rule.c:7931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7931)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_148bc8672ed345c8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_en_r2_05_2_size`](../../docs/core_catalog/bindings/math.lm2#L5023)

  **Call shape [`lmx_stroud_en_r2_05_2_size`](../../docs/core_catalog/bindings/math.lm2#L5023):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_en_r2_05_2_size(input_n)
  ```

  **C implementation:** [stroud_rule.c:8012 (en_r2_05_2_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8012)

  Source: [lmx_stroud.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-110) · [LMX adapter: math.lm2:4958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:8046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8046)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_8c8d0718769b0286).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_en_r2_05_3`](../../docs/core_catalog/bindings/math.lm2#L7099)

  **Call shape [`lmx_stroud_en_r2_05_3`](../../docs/core_catalog/bindings/math.lm2#L7099):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_en_r2_05_3(input_n input_o input_x input_w)
  ```

  **C implementation:** [stroud_rule.c:8061 (en_r2_05_3)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8061)

  Source: [lmx_stroud.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-113) · [LMX adapter: math.lm2:7003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7003) · [stroud_rule.c:8103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8103)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_24535b1adbda406e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_en_r2_05_3_size`](../../docs/core_catalog/bindings/math.lm2#L5028)

  **Call shape [`lmx_stroud_en_r2_05_3_size`](../../docs/core_catalog/bindings/math.lm2#L5028):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_en_r2_05_3_size(input_n)
  ```

  **C implementation:** [stroud_rule.c:8194 (en_r2_05_3_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8194)

  Source: [lmx_stroud.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-112) · [LMX adapter: math.lm2:4958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:8228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8228)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_7af75b64601b26aa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_en_r2_05_4`](../../docs/core_catalog/bindings/math.lm2#L7107)

  **Call shape [`lmx_stroud_en_r2_05_4`](../../docs/core_catalog/bindings/math.lm2#L7107):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_en_r2_05_4(input_n input_o input_x input_w)
  ```

  **C implementation:** [stroud_rule.c:8243 (en_r2_05_4)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8243)

  Source: [lmx_stroud.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-115) · [LMX adapter: math.lm2:7003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7003) · [stroud_rule.c:8283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8283)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_8afeefe2beb54ab2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_en_r2_05_4_size`](../../docs/core_catalog/bindings/math.lm2#L5033)

  **Call shape [`lmx_stroud_en_r2_05_4_size`](../../docs/core_catalog/bindings/math.lm2#L5033):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_en_r2_05_4_size(input_n)
  ```

  **C implementation:** [stroud_rule.c:8364 (en_r2_05_4_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8364)

  Source: [lmx_stroud.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-114) · [LMX adapter: math.lm2:4958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:8398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8398)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_9c9b47f9bce50b38).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_en_r2_05_5`](../../docs/core_catalog/bindings/math.lm2#L7115)

  **Call shape [`lmx_stroud_en_r2_05_5`](../../docs/core_catalog/bindings/math.lm2#L7115):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_en_r2_05_5(input_n input_o input_x input_w)
  ```

  **C implementation:** [stroud_rule.c:8413 (en_r2_05_5)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8413)

  Source: [lmx_stroud.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-117) · [LMX adapter: math.lm2:7003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7003) · [stroud_rule.c:8456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8456)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_6d92c734d6d36a58).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_en_r2_05_5_size`](../../docs/core_catalog/bindings/math.lm2#L5038)

  **Call shape [`lmx_stroud_en_r2_05_5_size`](../../docs/core_catalog/bindings/math.lm2#L5038):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_en_r2_05_5_size(input_n)
  ```

  **C implementation:** [stroud_rule.c:8561 (en_r2_05_5_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8561)

  Source: [lmx_stroud.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-116) · [LMX adapter: math.lm2:4958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:8595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8595)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_711539856ebe7055).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_en_r2_05_6`](../../docs/core_catalog/bindings/math.lm2#L7123)

  **Call shape [`lmx_stroud_en_r2_05_6`](../../docs/core_catalog/bindings/math.lm2#L7123):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_en_r2_05_6(input_n input_o input_x input_w)
  ```

  **C implementation:** [stroud_rule.c:8610 (en_r2_05_6)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8610)

  Source: [lmx_stroud.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-119) · [LMX adapter: math.lm2:7003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7003) · [stroud_rule.c:8652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8652)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_4771dc46dacec44a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_en_r2_05_6_size`](../../docs/core_catalog/bindings/math.lm2#L5043)

  **Call shape [`lmx_stroud_en_r2_05_6_size`](../../docs/core_catalog/bindings/math.lm2#L5043):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_en_r2_05_6_size(input_n)
  ```

  **C implementation:** [stroud_rule.c:8778 (en_r2_05_6_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8778)

  Source: [lmx_stroud.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-118) · [LMX adapter: math.lm2:4958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:8812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8812)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_5e6799fe509d509b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_en_r2_07_1`](../../docs/core_catalog/bindings/math.lm2#L7327)

  **Call shape [`lmx_stroud_en_r2_07_1`](../../docs/core_catalog/bindings/math.lm2#L7327):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_en_r2_07_1(input_n input_option input_o input_x input_w)
  ```

  **C implementation:** [stroud_rule.c:8827 (en_r2_07_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8827)

  Source: [lmx_stroud.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-121) · [LMX adapter: math.lm2:7299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7299) · [stroud_rule.c:8873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8873)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_906238075cd2e91c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_en_r2_07_1_size`](../../docs/core_catalog/bindings/math.lm2#L5048)

  **Call shape [`lmx_stroud_en_r2_07_1_size`](../../docs/core_catalog/bindings/math.lm2#L5048):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_en_r2_07_1_size(input_n)
  ```

  **C implementation:** [stroud_rule.c:9044 (en_r2_07_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-9044)

  Source: [lmx_stroud.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-120) · [LMX adapter: math.lm2:4958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:9078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-9078)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_f44cedbb0e53b6aa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_en_r2_07_2`](../../docs/core_catalog/bindings/math.lm2#L7131)

  **Call shape [`lmx_stroud_en_r2_07_2`](../../docs/core_catalog/bindings/math.lm2#L7131):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_en_r2_07_2(input_n input_o input_x input_w)
  ```

  **C implementation:** [stroud_rule.c:9093 (en_r2_07_2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-9093)

  Source: [lmx_stroud.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-123) · [LMX adapter: math.lm2:7003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7003) · [stroud_rule.c:9144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-9144)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_cc261d05297fb562).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_en_r2_07_2_size`](../../docs/core_catalog/bindings/math.lm2#L5053)

  **Call shape [`lmx_stroud_en_r2_07_2_size`](../../docs/core_catalog/bindings/math.lm2#L5053):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_en_r2_07_2_size(input_n)
  ```

  **C implementation:** [stroud_rule.c:9320 (en_r2_07_2_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-9320)

  Source: [lmx_stroud.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-122) · [LMX adapter: math.lm2:4958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:9354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-9354)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_8ce2d02c52774653).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_en_r2_07_3`](../../docs/core_catalog/bindings/math.lm2#L7336)

  **Call shape [`lmx_stroud_en_r2_07_3`](../../docs/core_catalog/bindings/math.lm2#L7336):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_en_r2_07_3(input_n input_option input_o input_x input_w)
  ```

  **C implementation:** [stroud_rule.c:9369 (en_r2_07_3)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-9369)

  Source: [lmx_stroud.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-125) · [LMX adapter: math.lm2:7299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7299) · [stroud_rule.c:9430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-9430)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_c3ed75496d716a88).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_en_r2_07_3_size`](../../docs/core_catalog/bindings/math.lm2#L5058)

  **Call shape [`lmx_stroud_en_r2_07_3_size`](../../docs/core_catalog/bindings/math.lm2#L5058):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_en_r2_07_3_size(input_n)
  ```

  **C implementation:** [stroud_rule.c:9700 (en_r2_07_3_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-9700)

  Source: [lmx_stroud.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-124) · [LMX adapter: math.lm2:4958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:9734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-9734)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_4a28ab7452a942d8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_en_r2_09_1`](../../docs/core_catalog/bindings/math.lm2#L7345)

  **Call shape [`lmx_stroud_en_r2_09_1`](../../docs/core_catalog/bindings/math.lm2#L7345):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_en_r2_09_1(input_n input_option input_o input_x input_w)
  ```

  **C implementation:** [stroud_rule.c:9749 (en_r2_09_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-9749)

  Source: [lmx_stroud.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-127) · [LMX adapter: math.lm2:7299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7299) · [stroud_rule.c:9802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-9802)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_81b97906a7509ec2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_en_r2_09_1_size`](../../docs/core_catalog/bindings/math.lm2#L5063)

  **Call shape [`lmx_stroud_en_r2_09_1_size`](../../docs/core_catalog/bindings/math.lm2#L5063):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_en_r2_09_1_size(input_n)
  ```

  **C implementation:** [stroud_rule.c:10290 (en_r2_09_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-10290)

  Source: [lmx_stroud.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-126) · [LMX adapter: math.lm2:4958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:10324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-10324)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_7af94166149cd83d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_en_r2_11_1`](../../docs/core_catalog/bindings/math.lm2#L7354)

  **Call shape [`lmx_stroud_en_r2_11_1`](../../docs/core_catalog/bindings/math.lm2#L7354):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_en_r2_11_1(input_n input_option input_o input_x input_w)
  ```

  **C implementation:** [stroud_rule.c:10343 (en_r2_11_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-10343)

  Source: [lmx_stroud.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-129) · [LMX adapter: math.lm2:7299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7299) · [stroud_rule.c:10397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-10397)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_c6701baf8424a524).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_en_r2_11_1_size`](../../docs/core_catalog/bindings/math.lm2#L5068)

  **Call shape [`lmx_stroud_en_r2_11_1_size`](../../docs/core_catalog/bindings/math.lm2#L5068):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_en_r2_11_1_size(input_n)
  ```

  **C implementation:** [stroud_rule.c:11547 (en_r2_11_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11547)

  Source: [lmx_stroud.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-128) · [LMX adapter: math.lm2:4958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:11582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11582)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_47247b31203b552f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_en_r2_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L6904)

  **Call shape [`lmx_stroud_en_r2_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L6904):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_en_r2_monomial_integral(input_n input_alpha)
  ```

  **C implementation:** [stroud_rule.c:11602 (en_r2_monomial_integral)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11602)

  Source: [lmx_stroud.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-130) · [LMX adapter: math.lm2:6897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6897) · [stroud_rule.c:11647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11647)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_a23250b88bb97457).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_epn_glg_00_1`](../../docs/core_catalog/bindings/math.lm2#L6874)

  **Call shape [`lmx_stroud_epn_glg_00_1`](../../docs/core_catalog/bindings/math.lm2#L6874):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_epn_glg_00_1(input_n input_alpha input_o input_x input_w)
  ```

  **C implementation:** [stroud_rule.c:11787 (epn_glg_00_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11787)

  Source: [lmx_stroud.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-133) · [LMX adapter: math.lm2:6827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6827) · [stroud_rule.c:11822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11822)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_d687654142b67731).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_epn_glg_00_1_size`](../../docs/core_catalog/bindings/math.lm2#L6423)

  **Call shape [`lmx_stroud_epn_glg_00_1_size`](../../docs/core_catalog/bindings/math.lm2#L6423):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_epn_glg_00_1_size(input_n input_alpha)
  ```

  **C implementation:** [stroud_rule.c:11868 (epn_glg_00_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11868)

  Source: [lmx_stroud.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-134) · [LMX adapter: math.lm2:6392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6392) · [stroud_rule.c:11903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11903)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_04676ed7c50d81b5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_epn_glg_01_1`](../../docs/core_catalog/bindings/math.lm2#L6883)

  **Call shape [`lmx_stroud_epn_glg_01_1`](../../docs/core_catalog/bindings/math.lm2#L6883):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_epn_glg_01_1(input_n input_alpha input_o input_x input_w)
  ```

  **C implementation:** [stroud_rule.c:11927 (epn_glg_01_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11927)

  Source: [lmx_stroud.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-135) · [LMX adapter: math.lm2:6827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6827) · [stroud_rule.c:11962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11962)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_c2c387d25b1e8a37).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_epn_glg_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L6429)

  **Call shape [`lmx_stroud_epn_glg_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L6429):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_epn_glg_01_1_size(input_n input_alpha)
  ```

  **C implementation:** [stroud_rule.c:12013 (epn_glg_01_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12013)

  Source: [lmx_stroud.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-136) · [LMX adapter: math.lm2:6392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6392) · [stroud_rule.c:12048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12048)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_d491621c48e71016).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_epn_glg_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L6892)

  **Call shape [`lmx_stroud_epn_glg_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L6892):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_epn_glg_02_xiu(input_n input_alpha input_o input_x input_w)
  ```

  **C implementation:** [stroud_rule.c:12072 (epn_glg_02_xiu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12072)

  Source: [lmx_stroud.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-137) · [LMX adapter: math.lm2:6827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6827) · [stroud_rule.c:12116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12116)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_9ac5c1040a023ff1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_epn_glg_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L6435)

  **Call shape [`lmx_stroud_epn_glg_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L6435):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_epn_glg_02_xiu_size(input_n input_alpha)
  ```

  **C implementation:** [stroud_rule.c:12193 (epn_glg_02_xiu_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12193)

  Source: [lmx_stroud.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-138) · [LMX adapter: math.lm2:6392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6392) · [stroud_rule.c:12237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12237)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_6179eacb9bf67af0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_epn_glg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L6967)

  **Call shape [`lmx_stroud_epn_glg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L6967):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_epn_glg_monomial_integral(input_n input_expon input_alpha)
  ```

  **C implementation:** [stroud_rule.c:12261 (epn_glg_monomial_integral)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12261)

  Source: [lmx_stroud.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-139) · [LMX adapter: math.lm2:6958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6958) · [stroud_rule.c:12297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12297)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_4833be718d34293e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_epn_lag_00_1`](../../docs/core_catalog/bindings/math.lm2#L7139)

  **Call shape [`lmx_stroud_epn_lag_00_1`](../../docs/core_catalog/bindings/math.lm2#L7139):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_epn_lag_00_1(input_n input_o input_x input_w)
  ```

  **C implementation:** [stroud_rule.c:12320 (epn_lag_00_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12320)

  Source: [lmx_stroud.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-140) · [LMX adapter: math.lm2:7003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7003) · [stroud_rule.c:12353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12353)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_50fda1e14f50a70f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_epn_lag_00_1_size`](../../docs/core_catalog/bindings/math.lm2#L5073)

  **Call shape [`lmx_stroud_epn_lag_00_1_size`](../../docs/core_catalog/bindings/math.lm2#L5073):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_epn_lag_00_1_size(input_n)
  ```

  **C implementation:** [stroud_rule.c:12390 (epn_lag_00_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12390)

  Source: [lmx_stroud.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-141) · [LMX adapter: math.lm2:4958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:12423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12423)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_0ae0895581218962).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_epn_lag_01_1`](../../docs/core_catalog/bindings/math.lm2#L7147)

  **Call shape [`lmx_stroud_epn_lag_01_1`](../../docs/core_catalog/bindings/math.lm2#L7147):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_epn_lag_01_1(input_n input_o input_x input_w)
  ```

  **C implementation:** [stroud_rule.c:12438 (epn_lag_01_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12438)

  Source: [lmx_stroud.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-142) · [LMX adapter: math.lm2:7003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7003) · [stroud_rule.c:12471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12471)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_c09ff87ac4bdb54f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_epn_lag_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L5078)

  **Call shape [`lmx_stroud_epn_lag_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L5078):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_epn_lag_01_1_size(input_n)
  ```

  **C implementation:** [stroud_rule.c:12513 (epn_lag_01_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12513)

  Source: [lmx_stroud.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-143) · [LMX adapter: math.lm2:4958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:12546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12546)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_9e7c38d44f7e35a8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_epn_lag_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L7155)

  **Call shape [`lmx_stroud_epn_lag_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L7155):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_epn_lag_02_xiu(input_n input_o input_x input_w)
  ```

  **C implementation:** [stroud_rule.c:12561 (epn_lag_02_xiu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12561)

  Source: [lmx_stroud.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-144) · [LMX adapter: math.lm2:7003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7003) · [stroud_rule.c:12603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12603)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_6fe157419b928b12).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_epn_lag_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L5083)

  **Call shape [`lmx_stroud_epn_lag_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L5083):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_epn_lag_02_xiu_size(input_n)
  ```

  **C implementation:** [stroud_rule.c:12670 (epn_lag_02_xiu_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12670)

  Source: [lmx_stroud.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-145) · [LMX adapter: math.lm2:4958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:12712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12712)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_78bc9c4a16e01b94).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_epn_lag_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L6921)

  **Call shape [`lmx_stroud_epn_lag_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L6921):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_epn_lag_monomial_integral(input_n input_expon)
  ```

  **C implementation:** [stroud_rule.c:12727 (epn_lag_monomial_integral)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12727)

  Source: [lmx_stroud.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-146) · [LMX adapter: math.lm2:6908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6908) · [stroud_rule.c:12761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12761)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_dd81d3b068254bfe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_gw_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L7263)

  **Call shape [`lmx_stroud_gw_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L7263):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_gw_02_xiu(input_n input_o input_gamma0 input_delta0 input_c1 input_volume_1d input_x input_w)
  ```

  **C implementation:** [stroud_rule.c:12783 (gw_02_xiu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12783)

  Source: [lmx_stroud.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-147) · [LMX adapter: math.lm2:7250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7250) · [stroud_rule.c:12942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12942)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_0e8382774b43c3a0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_gw_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L5088)

  **Call shape [`lmx_stroud_gw_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L5088):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_gw_02_xiu_size(input_n)
  ```

  <a id="worked-capi_f4de8928e99cfac6"></a>
  **LMX example · `lmx_stroud_gw_02_xiu_size`**

  Compare the result of `lmx_stroud_gw_02_xiu_size` with a threshold of 16, including the boundary.

  ```lm2
  int:
      measured := math.integrate\stroud_rule\lmx_stroud_gw_02_xiu_size(n)
      atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [stroud_rule.c:12999 (gw_02_xiu_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12999)

  Source: [lmx_stroud.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-149) · [LMX adapter: math.lm2:4958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:13032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13032)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_f4de8928e99cfac6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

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

- [`math.integrate\lmx_stroud_hexagon_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4629)

  **Call shape [`lmx_stroud_hexagon_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4629):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_hexagon_area_2d(input_r)
  ```

  <a id="worked-capi_c76c47c23ddadf36"></a>
  **LMX example · `lmx_stroud_hexagon_area_2d`**

  Measure how far the result of `lmx_stroud_hexagon_area_2d` lies from `reference`.

  ```lm2
  double:
      observed := math.integrate\stroud_rule\lmx_stroud_hexagon_area_2d(r)
      difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **C implementation:** [stroud_rule.c:13047 (hexagon_area_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13047)

  Source: [lmx_stroud.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-150) · [LMX adapter: math.lm2:4614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4614) · [stroud_rule.c:13075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13075)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_c76c47c23ddadf36).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_hexagon_sum`](../../docs/core_catalog/bindings/math.lm2#L7533)

  **Call shape [`lmx_stroud_hexagon_sum`](../../docs/core_catalog/bindings/math.lm2#L7533):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_hexagon_sum(input_func input_center input_r input_order input_xtab input_ytab input_weight)
  ```

  **C implementation:** [stroud_rule.c:13090 (hexagon_sum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13090)

  Source: [lmx_stroud.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-151) · [LMX adapter: math.lm2:7517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7517) · [stroud_rule.c:13136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13136)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_1a913caf6954ba3d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_hexagon_unit_area_2d`](../../docs/core_catalog/bindings/math.lm2#L7950)

  **Call shape [`lmx_stroud_hexagon_unit_area_2d`](../../docs/core_catalog/bindings/math.lm2#L7950):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_hexagon_unit_area_2d()
  ```

  **C implementation:** [stroud_rule.c:13173 (hexagon_unit_area_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13173)

  Source: [lmx_stroud.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-153) · [LMX adapter: math.lm2:7940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7940)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_cff0bee98231bf5e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_hexagon_unit_set`](../../docs/core_catalog/bindings/math.lm2#L7201)

  **Call shape [`lmx_stroud_hexagon_unit_set`](../../docs/core_catalog/bindings/math.lm2#L7201):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_hexagon_unit_set(input_rule input_order input_xtab input_ytab input_weight)
  ```

  **C implementation:** [stroud_rule.c:13220 (hexagon_unit_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13220)

  Source: [lmx_stroud.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-154) · [LMX adapter: math.lm2:7178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7178) · [stroud_rule.c:13277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13277)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_91a9f7639092519d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_hexagon_unit_size`](../../docs/core_catalog/bindings/math.lm2#L5187)

  **Call shape [`lmx_stroud_hexagon_unit_size`](../../docs/core_catalog/bindings/math.lm2#L5187):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_hexagon_unit_size(input_rule)
  ```

  **C implementation:** [stroud_rule.c:13407 (hexagon_unit_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13407)

  Source: [lmx_stroud.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-156) · [LMX adapter: math.lm2:5172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5172) · [stroud_rule.c:13457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13457)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_efe95e54e83b627b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_polygon_1_2d`](../../docs/core_catalog/bindings/math.lm2#L6518)

  **Call shape [`lmx_stroud_polygon_1_2d`](../../docs/core_catalog/bindings/math.lm2#L6518):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_polygon_1_2d(input_n input_x input_y)
  ```

  **C implementation:** [stroud_rule.c:17491 (polygon_1_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17491)

  Source: [lmx_stroud.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-178) · [LMX adapter: math.lm2:6508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6508) · [stroud_rule.c:17535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17535)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_231bbb7d10dc87a6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_polygon_x_2d`](../../docs/core_catalog/bindings/math.lm2#L6527)

  **Call shape [`lmx_stroud_polygon_x_2d`](../../docs/core_catalog/bindings/math.lm2#L6527):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_polygon_x_2d(input_n input_x input_y)
  ```

  **C implementation:** [stroud_rule.c:17577 (polygon_x_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17577)

  Source: [lmx_stroud.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-179) · [LMX adapter: math.lm2:6508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6508) · [stroud_rule.c:17617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17617)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_41634e90b2cc5f99).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_polygon_xx_2d`](../../docs/core_catalog/bindings/math.lm2#L6536)

  **Call shape [`lmx_stroud_polygon_xx_2d`](../../docs/core_catalog/bindings/math.lm2#L6536):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_polygon_xx_2d(input_n input_x input_y)
  ```

  **C implementation:** [stroud_rule.c:17663 (polygon_xx_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17663)

  Source: [lmx_stroud.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-180) · [LMX adapter: math.lm2:6508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6508) · [stroud_rule.c:17704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17704)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_a86e0cfa2f39a577).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_polygon_xy_2d`](../../docs/core_catalog/bindings/math.lm2#L6545)

  **Call shape [`lmx_stroud_polygon_xy_2d`](../../docs/core_catalog/bindings/math.lm2#L6545):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_polygon_xy_2d(input_n input_x input_y)
  ```

  **C implementation:** [stroud_rule.c:17753 (polygon_xy_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17753)

  Source: [lmx_stroud.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-181) · [LMX adapter: math.lm2:6508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6508) · [stroud_rule.c:17795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17795)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_1b8c9cb3a4110e5c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_polygon_y_2d`](../../docs/core_catalog/bindings/math.lm2#L6554)

  **Call shape [`lmx_stroud_polygon_y_2d`](../../docs/core_catalog/bindings/math.lm2#L6554):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_polygon_y_2d(input_n input_x input_y)
  ```

  **C implementation:** [stroud_rule.c:17845 (polygon_y_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17845)

  Source: [lmx_stroud.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-182) · [LMX adapter: math.lm2:6508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6508) · [stroud_rule.c:17885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17885)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_28164b187a8b5a70).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_polygon_yy_2d`](../../docs/core_catalog/bindings/math.lm2#L6563)

  **Call shape [`lmx_stroud_polygon_yy_2d`](../../docs/core_catalog/bindings/math.lm2#L6563):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_polygon_yy_2d(input_n input_x input_y)
  ```

  **C implementation:** [stroud_rule.c:17933 (polygon_yy_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17933)

  Source: [lmx_stroud.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-183) · [LMX adapter: math.lm2:6508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6508) · [stroud_rule.c:17974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17974)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_560f1d80c8ae6ecc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_pyramid_unit_monomial_3d`](../../docs/core_catalog/bindings/math.lm2#L4896)

  **Call shape [`lmx_stroud_pyramid_unit_monomial_3d`](../../docs/core_catalog/bindings/math.lm2#L4896):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_pyramid_unit_monomial_3d(input_alpha input_beta input_gamma)
  ```

  **C implementation:** [stroud_rule.c:19426 (pyramid_unit_monomial_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19426)

  Source: [lmx_stroud.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-194) · [LMX adapter: math.lm2:4886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4886) · [stroud_rule.c:19467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19467)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_2862f92b6a919883).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_pyramid_unit_o01_3d`](../../docs/core_catalog/bindings/math.lm2#L5457)

  **Call shape [`lmx_stroud_pyramid_unit_o01_3d`](../../docs/core_catalog/bindings/math.lm2#L5457):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_pyramid_unit_o01_3d(input_func)
  ```

  **C implementation:** [stroud_rule.c:18026 (pyramid_unit_o01_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-18026)

  Source: [lmx_stroud.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-184) · [LMX adapter: math.lm2:5451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5451) · [stroud_rule.c:18071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-18071)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_b754b34389ee17f3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_pyramid_unit_o05_3d`](../../docs/core_catalog/bindings/math.lm2#L5480)

  **Call shape [`lmx_stroud_pyramid_unit_o05_3d`](../../docs/core_catalog/bindings/math.lm2#L5480):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_pyramid_unit_o05_3d(input_func)
  ```

  **C implementation:** [stroud_rule.c:18110 (pyramid_unit_o05_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-18110)

  Source: [lmx_stroud.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-185) · [LMX adapter: math.lm2:5474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5474) · [stroud_rule.c:18154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-18154)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_64711bbda706d308).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_pyramid_unit_o06_3d`](../../docs/core_catalog/bindings/math.lm2#L5503)

  **Call shape [`lmx_stroud_pyramid_unit_o06_3d`](../../docs/core_catalog/bindings/math.lm2#L5503):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_pyramid_unit_o06_3d(input_func)
  ```

  **C implementation:** [stroud_rule.c:18213 (pyramid_unit_o06_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-18213)

  Source: [lmx_stroud.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-186) · [LMX adapter: math.lm2:5497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5497) · [stroud_rule.c:18257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-18257)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_daec2873563bffa7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_pyramid_unit_o08_3d`](../../docs/core_catalog/bindings/math.lm2#L5526)

  **Call shape [`lmx_stroud_pyramid_unit_o08_3d`](../../docs/core_catalog/bindings/math.lm2#L5526):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_pyramid_unit_o08_3d(input_func)
  ```

  **C implementation:** [stroud_rule.c:18320 (pyramid_unit_o08_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-18320)

  Source: [lmx_stroud.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-187) · [LMX adapter: math.lm2:5520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5520) · [stroud_rule.c:18364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-18364)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_23726ee6f65dcb20).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_pyramid_unit_o08b_3d`](../../docs/core_catalog/bindings/math.lm2#L5549)

  **Call shape [`lmx_stroud_pyramid_unit_o08b_3d`](../../docs/core_catalog/bindings/math.lm2#L5549):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_pyramid_unit_o08b_3d(input_func)
  ```

  **C implementation:** [stroud_rule.c:18435 (pyramid_unit_o08b_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-18435)

  Source: [lmx_stroud.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-188) · [LMX adapter: math.lm2:5543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5543) · [stroud_rule.c:18479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-18479)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_311c62b98ae4404f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_pyramid_unit_o09_3d`](../../docs/core_catalog/bindings/math.lm2#L5572)

  **Call shape [`lmx_stroud_pyramid_unit_o09_3d`](../../docs/core_catalog/bindings/math.lm2#L5572):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_pyramid_unit_o09_3d(input_func)
  ```

  **C implementation:** [stroud_rule.c:18550 (pyramid_unit_o09_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-18550)

  Source: [lmx_stroud.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-189) · [LMX adapter: math.lm2:5566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5566) · [stroud_rule.c:18594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-18594)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_df9f4d7e26f96214).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_pyramid_unit_o13_3d`](../../docs/core_catalog/bindings/math.lm2#L5595)

  **Call shape [`lmx_stroud_pyramid_unit_o13_3d`](../../docs/core_catalog/bindings/math.lm2#L5595):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_pyramid_unit_o13_3d(input_func)
  ```

  **C implementation:** [stroud_rule.c:18669 (pyramid_unit_o13_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-18669)

  Source: [lmx_stroud.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-190) · [LMX adapter: math.lm2:5589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5589) · [stroud_rule.c:18713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-18713)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_74de34f117fb6478).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_pyramid_unit_o18_3d`](../../docs/core_catalog/bindings/math.lm2#L5618)

  **Call shape [`lmx_stroud_pyramid_unit_o18_3d`](../../docs/core_catalog/bindings/math.lm2#L5618):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_pyramid_unit_o18_3d(input_func)
  ```

  **C implementation:** [stroud_rule.c:18804 (pyramid_unit_o18_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-18804)

  Source: [lmx_stroud.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-191) · [LMX adapter: math.lm2:5612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5612) · [stroud_rule.c:18848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-18848)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_66bd758422c2ceaf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_pyramid_unit_o27_3d`](../../docs/core_catalog/bindings/math.lm2#L5641)

  **Call shape [`lmx_stroud_pyramid_unit_o27_3d`](../../docs/core_catalog/bindings/math.lm2#L5641):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_pyramid_unit_o27_3d(input_func)
  ```

  **C implementation:** [stroud_rule.c:18959 (pyramid_unit_o27_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-18959)

  Source: [lmx_stroud.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-192) · [LMX adapter: math.lm2:5635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5635) · [stroud_rule.c:19003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19003)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_0a9fb039e4efcc89).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_pyramid_unit_o48_3d`](../../docs/core_catalog/bindings/math.lm2#L5664)

  **Call shape [`lmx_stroud_pyramid_unit_o48_3d`](../../docs/core_catalog/bindings/math.lm2#L5664):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_pyramid_unit_o48_3d(input_func)
  ```

  **C implementation:** [stroud_rule.c:19150 (pyramid_unit_o48_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19150)

  Source: [lmx_stroud.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-193) · [LMX adapter: math.lm2:5658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5658) · [stroud_rule.c:19195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19195)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_846ce70db78c96ee).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_pyramid_unit_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L7955)

  **Call shape [`lmx_stroud_pyramid_unit_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L7955):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_pyramid_unit_volume_3d()
  ```

  **C implementation:** [stroud_rule.c:19500 (pyramid_unit_volume_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19500)

  Source: [lmx_stroud.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-195) · [LMX adapter: math.lm2:7940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7940)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_825a9f718ccc554b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_pyramid_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4784)

  **Call shape [`lmx_stroud_pyramid_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4784):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_pyramid_volume_3d(input_r input_h)
  ```

  **C implementation:** [stroud_rule.c:19543 (pyramid_volume_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19543)

  Source: [lmx_stroud.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-196) · [LMX adapter: math.lm2:4760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4760) · [stroud_rule.c:19579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19579)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_2ddb6f4bcca9dbfc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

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

- [`math.integrate\lmx_stroud_legendre_set`](../../docs/core_catalog/bindings/math.lm2#L6574)

  **Call shape [`lmx_stroud_legendre_set`](../../docs/core_catalog/bindings/math.lm2#L6574):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_legendre_set(input_order input_xtab input_weight)
  ```

  **C implementation:** [stroud_rule.c:14031 (legendre_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-14031)

  Source: [lmx_stroud.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-165) · [LMX adapter: math.lm2:6567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6567) · [stroud_rule.c:14101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-14101)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_437361ec9b788f1a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_legendre_set_x1`](../../docs/core_catalog/bindings/math.lm2#L6581)

  **Call shape [`lmx_stroud_legendre_set_x1`](../../docs/core_catalog/bindings/math.lm2#L6581):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_legendre_set_x1(input_order input_xtab input_weight)
  ```

  **C implementation:** [stroud_rule.c:16416 (legendre_set_x1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-16416)

  Source: [lmx_stroud.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-166) · [LMX adapter: math.lm2:6567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6567) · [stroud_rule.c:16459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-16459)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_3b68b120f764242d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_legendre_set_x2`](../../docs/core_catalog/bindings/math.lm2#L6588)

  **Call shape [`lmx_stroud_legendre_set_x2`](../../docs/core_catalog/bindings/math.lm2#L6588):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_legendre_set_x2(input_order input_xtab input_weight)
  ```

  **C implementation:** [stroud_rule.c:16606 (legendre_set_x2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-16606)

  Source: [lmx_stroud.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-167) · [LMX adapter: math.lm2:6567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6567) · [stroud_rule.c:16649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-16649)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_6e9bb3a75ea5d683).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_qmult_1d`](../../docs/core_catalog/bindings/math.lm2#L7567)

  **Call shape [`lmx_stroud_qmult_1d`](../../docs/core_catalog/bindings/math.lm2#L7567):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_qmult_1d(input_func input_a input_b)
  ```

  **C implementation:** [stroud_rule.c:19681 (qmult_1d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19681)

  Source: [lmx_stroud.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-198) · [LMX adapter: math.lm2:7559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7559) · [stroud_rule.c:19722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19722)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_0d077bca53284fc9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_qmult_2d`](../../docs/core_catalog/bindings/math.lm2#L7585)

  **Call shape [`lmx_stroud_qmult_2d`](../../docs/core_catalog/bindings/math.lm2#L7585):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_qmult_2d(input_func input_a input_b input_fup input_flo)
  ```

  **C implementation:** [stroud_rule.c:19761 (qmult_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19761)

  Source: [lmx_stroud.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-199) · [LMX adapter: math.lm2:7572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7572) · [stroud_rule.c:19814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19814)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_eb2606fb3163c367).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_qmult_3d`](../../docs/core_catalog/bindings/math.lm2#L7609)

  **Call shape [`lmx_stroud_qmult_3d`](../../docs/core_catalog/bindings/math.lm2#L7609):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_qmult_3d(input_func input_a input_b input_fup1 input_flo1 input_fup2 input_flo2)
  ```

  **C implementation:** [stroud_rule.c:19866 (qmult_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19866)

  Source: [lmx_stroud.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-201) · [LMX adapter: math.lm2:7590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7590) · [stroud_rule.c:19914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19914)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_b156f6c65a98dbd2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_sin_power_int`](../../docs/core_catalog/bindings/math.lm2#L6129)

  **Call shape [`lmx_stroud_sin_power_int`](../../docs/core_catalog/bindings/math.lm2#L6129):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_sin_power_int(input_a input_b input_n)
  ```

  **C implementation:** [stroud_rule.c:22800 (sin_power_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22800)

  Source: [lmx_stroud.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-235) · [LMX adapter: math.lm2:6121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6121) · [stroud_rule.c:22833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22833)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_f741d67df8d64840).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_sphere_monomial_int_nd`](../../docs/core_catalog/bindings/math.lm2#L6822)

  **Call shape [`lmx_stroud_sphere_monomial_int_nd`](../../docs/core_catalog/bindings/math.lm2#L6822):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_sphere_monomial_int_nd(input_n input_r input_e)
  ```

  **C implementation:** [stroud_rule.c:23797 (sphere_monomial_int_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23797)

  Source: [lmx_stroud.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-249) · [LMX adapter: math.lm2:6813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6813) · [stroud_rule.c:23845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23845)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_92a76218d04791e6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_tvec_even`](../../docs/core_catalog/bindings/math.lm2#L5158)

  **Call shape [`lmx_stroud_tvec_even`](../../docs/core_catalog/bindings/math.lm2#L5158):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_tvec_even(input_nt)
  ```

  <a id="worked-capi_53c913ac511ebbec"></a>
  **LMX example · `lmx_stroud_tvec_even`**

  Save the address returned by `lmx_stroud_tvec_even` and check it before accessing the data.

  ```lm2
  @double: address := math.integrate\stroud_rule\lmx_stroud_tvec_even(nt)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [stroud_rule.c:30997 (tvec_even)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-30997)

  Source: [lmx_stroud.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-331) · [LMX adapter: math.lm2:5153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5153) · [stroud_rule.c:31029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-31029)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_53c913ac511ebbec).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_tvec_even2`](../../docs/core_catalog/bindings/math.lm2#L5163)

  **Call shape [`lmx_stroud_tvec_even2`](../../docs/core_catalog/bindings/math.lm2#L5163):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_tvec_even2(input_nt)
  ```

  **C implementation:** [stroud_rule.c:31056 (tvec_even2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-31056)

  Source: [lmx_stroud.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-332) · [LMX adapter: math.lm2:5153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5153) · [stroud_rule.c:31089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-31089)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_b961159c5b0d5022).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_tvec_even3`](../../docs/core_catalog/bindings/math.lm2#L5168)

  **Call shape [`lmx_stroud_tvec_even3`](../../docs/core_catalog/bindings/math.lm2#L5168):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_tvec_even3(input_nt)
  ```

  **C implementation:** [stroud_rule.c:31116 (tvec_even3)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-31116)

  Source: [lmx_stroud.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-333) · [LMX adapter: math.lm2:5153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5153) · [stroud_rule.c:31148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-31148)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_c04d0a8f01ab0803).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_tvec_even_bracket`](../../docs/core_catalog/bindings/math.lm2#L6710)

  **Call shape [`lmx_stroud_tvec_even_bracket`](../../docs/core_catalog/bindings/math.lm2#L6710):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_tvec_even_bracket(input_nt input_theta1 input_theta2)
  ```

  **C implementation:** [stroud_rule.c:31182 (tvec_even_bracket)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-31182)

  Source: [lmx_stroud.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-334) · [LMX adapter: math.lm2:6702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6702) · [stroud_rule.c:31219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-31219)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_692f4b29891587f9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_tvec_even_bracket2`](../../docs/core_catalog/bindings/math.lm2#L6717)

  **Call shape [`lmx_stroud_tvec_even_bracket2`](../../docs/core_catalog/bindings/math.lm2#L6717):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_tvec_even_bracket2(input_nt input_theta1 input_theta2)
  ```

  **C implementation:** [stroud_rule.c:31256 (tvec_even_bracket2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-31256)

  Source: [lmx_stroud.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-335) · [LMX adapter: math.lm2:6702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6702) · [stroud_rule.c:31292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-31292)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_0422b1d89e5a14c9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_tvec_even_bracket3`](../../docs/core_catalog/bindings/math.lm2#L6724)

  **Call shape [`lmx_stroud_tvec_even_bracket3`](../../docs/core_catalog/bindings/math.lm2#L6724):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_tvec_even_bracket3(input_nt input_theta1 input_theta2)
  ```

  **C implementation:** [stroud_rule.c:31322 (tvec_even_bracket3)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-31322)

  Source: [lmx_stroud.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-336) · [LMX adapter: math.lm2:6702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6702) · [stroud_rule.c:31358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-31358)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_fa87ef4031b567f2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

<a id="purpose-sphere-ball"></a>
## Spheres, balls and ellipsoids

| Arguments | Meaning and use |
| --- | --- |
| `func` | Synchronous integrand callback evaluating the supplied point. |
| `n`, `dim_num` | Integration-domain dimension. |
| `center` | Domain vertex or center coordinates. |
| `r`, `r1`, `r2`, `r3`, `h` | Radii, height or domain bounds in the coordinate system’s units. |

- [`math.integrate\lmx_stroud_ball_f1_nd`](../../docs/core_catalog/bindings/math.lm2#L6291)

  **Call shape [`lmx_stroud_ball_f1_nd`](../../docs/core_catalog/bindings/math.lm2#L6291):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_ball_f1_nd(input_func input_n input_center input_r)
  ```

  **C implementation:** [stroud_rule.c:11 (ball_f1_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11)

  Source: [lmx_stroud.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-8) · [LMX adapter: math.lm2:6279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6279) · [stroud_rule.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-55)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_dd7e63da60204428).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_ball_f3_nd`](../../docs/core_catalog/bindings/math.lm2#L6300)

  **Call shape [`lmx_stroud_ball_f3_nd`](../../docs/core_catalog/bindings/math.lm2#L6300):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_ball_f3_nd(input_func input_n input_center input_r)
  ```

  **C implementation:** [stroud_rule.c:171 (ball_f3_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-171)

  Source: [lmx_stroud.h:10](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-10) · [LMX adapter: math.lm2:6279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6279) · [stroud_rule.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-215)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_98a0cbc63989ff6b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_ball_monomial_nd`](../../docs/core_catalog/bindings/math.lm2#L6980)

  **Call shape [`lmx_stroud_ball_monomial_nd`](../../docs/core_catalog/bindings/math.lm2#L6980):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_ball_monomial_nd(input_n input_p input_r)
  ```

  **C implementation:** [stroud_rule.c:316 (ball_monomial_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-316)

  Source: [lmx_stroud.h:12](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-12) · [LMX adapter: math.lm2:6971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6971) · [stroud_rule.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-349)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_0d3dd27267a1c095).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_ball_unit_07_3d`](../../docs/core_catalog/bindings/math.lm2#L5246)

  **Call shape [`lmx_stroud_ball_unit_07_3d`](../../docs/core_catalog/bindings/math.lm2#L5246):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_ball_unit_07_3d(input_func)
  ```

  **C implementation:** [stroud_rule.c:378 (ball_unit_07_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-378)

  Source: [lmx_stroud.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-13) · [LMX adapter: math.lm2:5240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5240) · [stroud_rule.c:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-416)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_fa293bef8e8da13c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_ball_unit_14_3d`](../../docs/core_catalog/bindings/math.lm2#L5269)

  **Call shape [`lmx_stroud_ball_unit_14_3d`](../../docs/core_catalog/bindings/math.lm2#L5269):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_ball_unit_14_3d(input_func)
  ```

  **C implementation:** [stroud_rule.c:498 (ball_unit_14_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-498)

  Source: [lmx_stroud.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-14) · [LMX adapter: math.lm2:5263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5263) · [stroud_rule.c:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-536)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_3b973aabd259539f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_ball_unit_15_3d`](../../docs/core_catalog/bindings/math.lm2#L5292)

  **Call shape [`lmx_stroud_ball_unit_15_3d`](../../docs/core_catalog/bindings/math.lm2#L5292):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_ball_unit_15_3d(input_func)
  ```

  **C implementation:** [stroud_rule.c:638 (ball_unit_15_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-638)

  Source: [lmx_stroud.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-15) · [LMX adapter: math.lm2:5286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5286) · [stroud_rule.c:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-676)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_9504484a69cb4842).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_ball_unit_f1_nd`](../../docs/core_catalog/bindings/math.lm2#L6186)

  **Call shape [`lmx_stroud_ball_unit_f1_nd`](../../docs/core_catalog/bindings/math.lm2#L6186):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_ball_unit_f1_nd(input_func input_n)
  ```

  **C implementation:** [stroud_rule.c:746 (ball_unit_f1_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-746)

  Source: [lmx_stroud.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-16) · [LMX adapter: math.lm2:6178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6178) · [stroud_rule.c:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-784)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_ecd70706460ff447).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_ball_unit_f3_nd`](../../docs/core_catalog/bindings/math.lm2#L6193)

  **Call shape [`lmx_stroud_ball_unit_f3_nd`](../../docs/core_catalog/bindings/math.lm2#L6193):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_ball_unit_f3_nd(input_func input_n)
  ```

  **C implementation:** [stroud_rule.c:896 (ball_unit_f3_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-896)

  Source: [lmx_stroud.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-17) · [LMX adapter: math.lm2:6178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6178) · [stroud_rule.c:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-934)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_a6fb7da4f2653517).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_ball_unit_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L7945)

  **LMX example:**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_ball_unit_volume_3d()
  ```

  Expected result — `4.1887902047863905`.

  **Call shape [`lmx_stroud_ball_unit_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L7945):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_ball_unit_volume_3d()
  ```

  **C implementation:** [stroud_rule.c:1026 (ball_unit_volume_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1026)

  Source: [lmx_stroud.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-18) · [LMX adapter: math.lm2:7940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7940)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_2b4c9c5c84be171a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_ball_unit_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L5108)

  **Call shape [`lmx_stroud_ball_unit_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L5108):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_ball_unit_volume_nd(input_n)
  ```

  **C implementation:** [stroud_rule.c:1064 (ball_unit_volume_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1064)

  Source: [lmx_stroud.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-19) · [LMX adapter: math.lm2:5103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5103) · [stroud_rule.c:1101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1101)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_50f15f82b50d24fb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_ball_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4619)

  **Call shape [`lmx_stroud_ball_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4619):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_ball_volume_3d(input_r)
  ```

  <a id="worked-capi_cf2e9df10c3e64ab"></a>
  **LMX example · `lmx_stroud_ball_volume_3d`**

  Measure how far the result of `lmx_stroud_ball_volume_3d` lies from `reference`.

  ```lm2
  double:
      observed := math.integrate\stroud_rule\lmx_stroud_ball_volume_3d(r)
      difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **C implementation:** [stroud_rule.c:1136 (ball_volume_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1136)

  Source: [lmx_stroud.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-20) · [LMX adapter: math.lm2:4614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4614) · [stroud_rule.c:1162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1162)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_cf2e9df10c3e64ab).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_ball_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6446)

  **Call shape [`lmx_stroud_ball_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6446):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_ball_volume_nd(input_n input_r)
  ```

  **C implementation:** [stroud_rule.c:1178 (ball_volume_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1178)

  Source: [lmx_stroud.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-21) · [LMX adapter: math.lm2:6439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6439) · [stroud_rule.c:1215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1215)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_72f369207abfc050).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_cube_shell_nd`](../../docs/core_catalog/bindings/math.lm2#L6352)

  **Call shape [`lmx_stroud_cube_shell_nd`](../../docs/core_catalog/bindings/math.lm2#L6352):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_cube_shell_nd(input_func input_n input_r1 input_r2)
  ```

  **C implementation:** [stroud_rule.c:6183 (cube_shell_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6183)

  Source: [lmx_stroud.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-87) · [LMX adapter: math.lm2:6340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6340) · [stroud_rule.c:6222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6222)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_db7fddc183a5a1aa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_cube_shell_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6691)

  **Call shape [`lmx_stroud_cube_shell_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6691):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_cube_shell_volume_nd(input_n input_r1 input_r2)
  ```

  **C implementation:** [stroud_rule.c:6297 (cube_shell_volume_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6297)

  Source: [lmx_stroud.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-89) · [LMX adapter: math.lm2:6681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6681) · [stroud_rule.c:6323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6323)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_3ad2d3904aa03331).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_ellipsoid_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4701)

  **Call shape [`lmx_stroud_ellipsoid_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4701):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_ellipsoid_volume_3d(input_r1 input_r2 input_r3)
  ```

  **C implementation:** [stroud_rule.c:6807 (ellipsoid_volume_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6807)

  Source: [lmx_stroud.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-97) · [LMX adapter: math.lm2:4694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4694) · [stroud_rule.c:6840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6840)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_0f2da83b17aa628c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_sphere_05_nd`](../../docs/core_catalog/bindings/math.lm2#L6308)

  **Call shape [`lmx_stroud_sphere_05_nd`](../../docs/core_catalog/bindings/math.lm2#L6308):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_sphere_05_nd(input_func input_n input_center input_r)
  ```

  **C implementation:** [stroud_rule.c:22887 (sphere_05_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22887)

  Source: [lmx_stroud.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-236) · [LMX adapter: math.lm2:6279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6279) · [stroud_rule.c:22931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22931)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_f6d68dd0260c559b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_sphere_07_1_nd`](../../docs/core_catalog/bindings/math.lm2#L6316)

  **Call shape [`lmx_stroud_sphere_07_1_nd`](../../docs/core_catalog/bindings/math.lm2#L6316):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_sphere_07_1_nd(input_func input_n input_center input_r)
  ```

  **C implementation:** [stroud_rule.c:23007 (sphere_07_1_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23007)

  Source: [lmx_stroud.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-238) · [LMX adapter: math.lm2:6279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6279) · [stroud_rule.c:23051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23051)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_6258ae52432076ba).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_sphere_area_3d`](../../docs/core_catalog/bindings/math.lm2#L4634)

  **Call shape [`lmx_stroud_sphere_area_3d`](../../docs/core_catalog/bindings/math.lm2#L4634):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_sphere_area_3d(input_r)
  ```

  **C implementation:** [stroud_rule.c:23167 (sphere_area_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23167)

  Source: [lmx_stroud.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-240) · [LMX adapter: math.lm2:4614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4614) · [stroud_rule.c:23193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23193)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_20f9091bcc02157d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_sphere_area_nd`](../../docs/core_catalog/bindings/math.lm2#L6452)

  **Call shape [`lmx_stroud_sphere_area_nd`](../../docs/core_catalog/bindings/math.lm2#L6452):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_sphere_area_nd(input_n input_r)
  ```

  **C implementation:** [stroud_rule.c:23209 (sphere_area_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23209)

  Source: [lmx_stroud.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-241) · [LMX adapter: math.lm2:6439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6439) · [stroud_rule.c:23246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23246)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_56ce6b37a0fcb9ac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_sphere_cap_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4790)

  **Call shape [`lmx_stroud_sphere_cap_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4790):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_sphere_cap_area_2d(input_r input_h)
  ```

  **C implementation:** [stroud_rule.c:23263 (sphere_cap_area_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23263)

  Source: [lmx_stroud.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-242) · [LMX adapter: math.lm2:4760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4760) · [stroud_rule.c:23297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23297)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_dfd9ab89bdd8c37e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_sphere_cap_area_3d`](../../docs/core_catalog/bindings/math.lm2#L4796)

  **Call shape [`lmx_stroud_sphere_cap_area_3d`](../../docs/core_catalog/bindings/math.lm2#L4796):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_sphere_cap_area_3d(input_r input_h)
  ```

  **C implementation:** [stroud_rule.c:23332 (sphere_cap_area_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23332)

  Source: [lmx_stroud.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-243) · [LMX adapter: math.lm2:4760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4760) · [stroud_rule.c:23366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23366)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_cdba077df56ae8f6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_sphere_cap_area_nd`](../../docs/core_catalog/bindings/math.lm2#L6641)

  **Call shape [`lmx_stroud_sphere_cap_area_nd`](../../docs/core_catalog/bindings/math.lm2#L6641):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_sphere_cap_area_nd(input_dim_num input_r input_h)
  ```

  **C implementation:** [stroud_rule.c:23393 (sphere_cap_area_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23393)

  Source: [lmx_stroud.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-244) · [LMX adapter: math.lm2:6633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6633) · [stroud_rule.c:23430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23430)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_0bcae6515d3cd37d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_sphere_cap_volume_2d`](../../docs/core_catalog/bindings/math.lm2#L4802)

  **Call shape [`lmx_stroud_sphere_cap_volume_2d`](../../docs/core_catalog/bindings/math.lm2#L4802):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_sphere_cap_volume_2d(input_r input_h)
  ```

  **C implementation:** [stroud_rule.c:23508 (sphere_cap_volume_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23508)

  Source: [lmx_stroud.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-245) · [LMX adapter: math.lm2:4760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4760) · [stroud_rule.c:23541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23541)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_d64fe6462b34a6a8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_sphere_cap_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4808)

  **Call shape [`lmx_stroud_sphere_cap_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4808):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_sphere_cap_volume_3d(input_r input_h)
  ```

  **C implementation:** [stroud_rule.c:23573 (sphere_cap_volume_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23573)

  Source: [lmx_stroud.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-246) · [LMX adapter: math.lm2:4760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4760) · [stroud_rule.c:23607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23607)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_e0310a682ecdf295).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_sphere_cap_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6648)

  **Call shape [`lmx_stroud_sphere_cap_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6648):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_sphere_cap_volume_nd(input_dim_num input_r input_h)
  ```

  **C implementation:** [stroud_rule.c:23633 (sphere_cap_volume_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23633)

  Source: [lmx_stroud.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-247) · [LMX adapter: math.lm2:6633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6633) · [stroud_rule.c:23690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23690)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_46e051d0c7410440).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_sphere_k`](../../docs/core_catalog/bindings/math.lm2#L5134)

  **Call shape [`lmx_stroud_sphere_k`](../../docs/core_catalog/bindings/math.lm2#L5134):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_sphere_k(input_n)
  ```

  **C implementation:** [stroud_rule.c:23744 (sphere_k)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23744)

  Source: [lmx_stroud.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-248) · [LMX adapter: math.lm2:5103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5103) · [stroud_rule.c:23773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23773)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_fe859a2408942225).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_sphere_shell_03_nd`](../../docs/core_catalog/bindings/math.lm2#L6335)

  **Call shape [`lmx_stroud_sphere_shell_03_nd`](../../docs/core_catalog/bindings/math.lm2#L6335):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_sphere_shell_03_nd(input_func input_n input_center input_r1 input_r2)
  ```

  **C implementation:** [stroud_rule.c:23926 (sphere_shell_03_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23926)

  Source: [lmx_stroud.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-250) · [LMX adapter: math.lm2:6321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6321) · [stroud_rule.c:23970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23970)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_fcda054ab246c9c9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_sphere_shell_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6698)

  **Call shape [`lmx_stroud_sphere_shell_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6698):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_sphere_shell_volume_nd(input_n input_r1 input_r2)
  ```

  **C implementation:** [stroud_rule.c:24028 (sphere_shell_volume_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24028)

  Source: [lmx_stroud.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-252) · [LMX adapter: math.lm2:6681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6681) · [stroud_rule.c:24054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24054)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_3ca30e418d302981).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_sphere_unit_03_nd`](../../docs/core_catalog/bindings/math.lm2#L6229)

  **Call shape [`lmx_stroud_sphere_unit_03_nd`](../../docs/core_catalog/bindings/math.lm2#L6229):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_sphere_unit_03_nd(input_func input_n)
  ```

  **C implementation:** [stroud_rule.c:24073 (sphere_unit_03_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24073)

  Source: [lmx_stroud.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-253) · [LMX adapter: math.lm2:6178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6178) · [stroud_rule.c:24111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24111)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_c50d53e96bf97df7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_sphere_unit_04_nd`](../../docs/core_catalog/bindings/math.lm2#L6235)

  **Call shape [`lmx_stroud_sphere_unit_04_nd`](../../docs/core_catalog/bindings/math.lm2#L6235):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_sphere_unit_04_nd(input_func input_n)
  ```

  **C implementation:** [stroud_rule.c:24155 (sphere_unit_04_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24155)

  Source: [lmx_stroud.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-254) · [LMX adapter: math.lm2:6178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6178) · [stroud_rule.c:24193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24193)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_c7c6da63ea9848c9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_sphere_unit_05_nd`](../../docs/core_catalog/bindings/math.lm2#L6241)

  **Call shape [`lmx_stroud_sphere_unit_05_nd`](../../docs/core_catalog/bindings/math.lm2#L6241):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_sphere_unit_05_nd(input_func input_n)
  ```

  **C implementation:** [stroud_rule.c:24270 (sphere_unit_05_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24270)

  Source: [lmx_stroud.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-255) · [LMX adapter: math.lm2:6178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6178) · [stroud_rule.c:24308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24308)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_1423c40ad1d67950).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_sphere_unit_07_1_nd`](../../docs/core_catalog/bindings/math.lm2#L6247)

  **Call shape [`lmx_stroud_sphere_unit_07_1_nd`](../../docs/core_catalog/bindings/math.lm2#L6247):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_sphere_unit_07_1_nd(input_func input_n)
  ```

  **C implementation:** [stroud_rule.c:24500 (sphere_unit_07_1_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24500)

  Source: [lmx_stroud.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-257) · [LMX adapter: math.lm2:6178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6178) · [stroud_rule.c:24538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24538)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_a6ca06bb237fd880).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_sphere_unit_07_2_nd`](../../docs/core_catalog/bindings/math.lm2#L6253)

  **Call shape [`lmx_stroud_sphere_unit_07_2_nd`](../../docs/core_catalog/bindings/math.lm2#L6253):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_sphere_unit_07_2_nd(input_func input_n)
  ```

  **C implementation:** [stroud_rule.c:24652 (sphere_unit_07_2_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24652)

  Source: [lmx_stroud.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-258) · [LMX adapter: math.lm2:6178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6178) · [stroud_rule.c:24692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24692)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_575bbaa38ca64ab5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_sphere_unit_07_3d`](../../docs/core_catalog/bindings/math.lm2#L5819)

  **Call shape [`lmx_stroud_sphere_unit_07_3d`](../../docs/core_catalog/bindings/math.lm2#L5819):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_sphere_unit_07_3d(input_func)
  ```

  **C implementation:** [stroud_rule.c:24386 (sphere_unit_07_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24386)

  Source: [lmx_stroud.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-256) · [LMX adapter: math.lm2:5813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5813) · [stroud_rule.c:24424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24424)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_3dac4e9fdca2523f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_sphere_unit_11_3d`](../../docs/core_catalog/bindings/math.lm2#L5842)

  **Call shape [`lmx_stroud_sphere_unit_11_3d`](../../docs/core_catalog/bindings/math.lm2#L5842):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_sphere_unit_11_3d(input_func)
  ```

  **C implementation:** [stroud_rule.c:24784 (sphere_unit_11_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24784)

  Source: [lmx_stroud.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-259) · [LMX adapter: math.lm2:5836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5836) · [stroud_rule.c:24826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24826)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_0c8ec1c4811ba231).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_sphere_unit_11_nd`](../../docs/core_catalog/bindings/math.lm2#L6259)

  **Call shape [`lmx_stroud_sphere_unit_11_nd`](../../docs/core_catalog/bindings/math.lm2#L6259):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_sphere_unit_11_nd(input_func input_n)
  ```

  **C implementation:** [stroud_rule.c:24934 (sphere_unit_11_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24934)

  Source: [lmx_stroud.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-260) · [LMX adapter: math.lm2:6178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6178) · [stroud_rule.c:24990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24990)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_7f99ba9f88c2a9e6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_sphere_unit_14_3d`](../../docs/core_catalog/bindings/math.lm2#L5865)

  **Call shape [`lmx_stroud_sphere_unit_14_3d`](../../docs/core_catalog/bindings/math.lm2#L5865):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_sphere_unit_14_3d(input_func)
  ```

  **C implementation:** [stroud_rule.c:25321 (sphere_unit_14_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-25321)

  Source: [lmx_stroud.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-261) · [LMX adapter: math.lm2:5859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5859) · [stroud_rule.c:25363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-25363)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_26d176bf0a272d2d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_sphere_unit_15_3d`](../../docs/core_catalog/bindings/math.lm2#L5888)

  **Call shape [`lmx_stroud_sphere_unit_15_3d`](../../docs/core_catalog/bindings/math.lm2#L5888):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_sphere_unit_15_3d(input_func)
  ```

  **C implementation:** [stroud_rule.c:25445 (sphere_unit_15_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-25445)

  Source: [lmx_stroud.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-262) · [LMX adapter: math.lm2:5882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5882) · [stroud_rule.c:25483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-25483)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_cece0dc1fde58636).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_sphere_unit_area_3d`](../../docs/core_catalog/bindings/math.lm2#L7960)

  **Call shape [`lmx_stroud_sphere_unit_area_3d`](../../docs/core_catalog/bindings/math.lm2#L7960):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_sphere_unit_area_3d()
  ```

  **C implementation:** [stroud_rule.c:25540 (sphere_unit_area_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-25540)

  Source: [lmx_stroud.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-263) · [LMX adapter: math.lm2:7940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7940)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_d931db6581491aa1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_sphere_unit_area_nd`](../../docs/core_catalog/bindings/math.lm2#L5139)

  **Call shape [`lmx_stroud_sphere_unit_area_nd`](../../docs/core_catalog/bindings/math.lm2#L5139):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_sphere_unit_area_nd(input_n)
  ```

  **C implementation:** [stroud_rule.c:25578 (sphere_unit_area_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-25578)

  Source: [lmx_stroud.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-264) · [LMX adapter: math.lm2:5103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5103) · [stroud_rule.c:25615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-25615)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_54f14aebc41f176f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_sphere_unit_area_values`](../../docs/core_catalog/bindings/math.lm2#L7924)

  **Call shape [`lmx_stroud_sphere_unit_area_values`](../../docs/core_catalog/bindings/math.lm2#L7924):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_sphere_unit_area_values(input_n_data input_n input_area)
  ```

  **C implementation:** [stroud_rule.c:25650 (sphere_unit_area_values)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-25650)

  Source: [lmx_stroud.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-265) · [LMX adapter: math.lm2:7916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7916) · [stroud_rule.c:25714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-25714)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_8bb4df016378959e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_sphere_unit_monomial_nd`](../../docs/core_catalog/bindings/math.lm2#L6953)

  **Call shape [`lmx_stroud_sphere_unit_monomial_nd`](../../docs/core_catalog/bindings/math.lm2#L6953):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_sphere_unit_monomial_nd(input_n input_p)
  ```

  **C implementation:** [stroud_rule.c:25788 (sphere_unit_monomial_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-25788)

  Source: [lmx_stroud.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-266) · [LMX adapter: math.lm2:6946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6946) · [stroud_rule.c:25821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-25821)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_5068d79d710a9bac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_sphere_unit_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L4905)

  **Call shape [`lmx_stroud_sphere_unit_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L4905):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_sphere_unit_volume_nd(input_dim_num)
  ```

  **C implementation:** [stroud_rule.c:25864 (sphere_unit_volume_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-25864)

  Source: [lmx_stroud.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-267) · [LMX adapter: math.lm2:4900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4900) · [stroud_rule.c:25909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-25909)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_686734ce6906027f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_sphere_unit_volume_values`](../../docs/core_catalog/bindings/math.lm2#L7936)

  **Call shape [`lmx_stroud_sphere_unit_volume_values`](../../docs/core_catalog/bindings/math.lm2#L7936):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_sphere_unit_volume_values(input_n_data input_n input_volume)
  ```

  **C implementation:** [stroud_rule.c:25943 (sphere_unit_volume_values)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-25943)

  Source: [lmx_stroud.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-268) · [LMX adapter: math.lm2:7928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7928) · [stroud_rule.c:26009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26009)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_63d6ed83ea9d4736).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_sphere_volume_2d`](../../docs/core_catalog/bindings/math.lm2#L4639)

  **Call shape [`lmx_stroud_sphere_volume_2d`](../../docs/core_catalog/bindings/math.lm2#L4639):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_sphere_volume_2d(input_r)
  ```

  **C implementation:** [stroud_rule.c:26075 (sphere_volume_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26075)

  Source: [lmx_stroud.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-269) · [LMX adapter: math.lm2:4614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4614) · [stroud_rule.c:26103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26103)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_26031916c88d5fff).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_sphere_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4644)

  **Call shape [`lmx_stroud_sphere_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4644):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_sphere_volume_3d(input_r)
  ```

  **C implementation:** [stroud_rule.c:26119 (sphere_volume_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26119)

  Source: [lmx_stroud.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-270) · [LMX adapter: math.lm2:4614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4614) · [stroud_rule.c:26147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26147)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_519591a25f865f06).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_sphere_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6377)

  **Call shape [`lmx_stroud_sphere_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6377):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_sphere_volume_nd(input_dim_num input_r)
  ```

  **C implementation:** [stroud_rule.c:26163 (sphere_volume_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26163)

  Source: [lmx_stroud.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-271) · [LMX adapter: math.lm2:6370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6370) · [stroud_rule.c:26204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26204)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_6d9280d2623df6ef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

<a id="example-capi_2b4c9c5c84be171a"></a>
### LMX example · `lmx_stroud_ball_unit_volume_3d`

Stroud supplies the volume of a unit ball. Find the volume of a ball of radius 2.

```lm2
BallOfRadiusTwo:
    return: double
    run:
        double: unitVolume := math.integrate\stroud_rule\lmx_stroud_ball_unit_volume_3d()
        return: unitVolume * 8.0
```

Volume scales with the cube of the radius. Multiplying about 4.189 by 8 gives roughly 33.51 cubic units.

[`lmx_stroud_ball_unit_volume_3d`](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_2b4c9c5c84be171a) · [Reference inputs](../../docs/core_catalog/bindings/base_stroud_rule.help.lm2#L45) · [Call check](../../docs/core_catalog/bindings/base_stroud_rule.help.lm2#L58)

**Practical examples**

- [Squared-distance integral over a square](../../docs/core_catalog/bindings/help/base_stroud_rule.md#scenario-more_science_square_energy_integral)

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

- [`math.integrate\lmx_stroud_circle_triangle_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4723)

  **Call shape [`lmx_stroud_circle_triangle_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4723):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_circle_triangle_area_2d(input_r input_theta1 input_theta2)
  ```

  **C implementation:** [stroud_rule.c:2677 (circle_triangle_area_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2677)

  Source: [lmx_stroud.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-46) · [LMX adapter: math.lm2:4705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4705) · [stroud_rule.c:2708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2708)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_c5434ef19de85a68).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_simplex_nd`](../../docs/core_catalog/bindings/math.lm2#L6274)

  **Call shape [`lmx_stroud_simplex_nd`](../../docs/core_catalog/bindings/math.lm2#L6274):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_simplex_nd(input_func input_n input_v)
  ```

  **C implementation:** [stroud_rule.c:21953 (simplex_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21953)

  Source: [lmx_stroud.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-228) · [LMX adapter: math.lm2:6264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6264) · [stroud_rule.c:21990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21990)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_638bc8fd28783e1b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_simplex_unit_01_nd`](../../docs/core_catalog/bindings/math.lm2#L6205)

  **Call shape [`lmx_stroud_simplex_unit_01_nd`](../../docs/core_catalog/bindings/math.lm2#L6205):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_simplex_unit_01_nd(input_func input_n)
  ```

  **C implementation:** [stroud_rule.c:22057 (simplex_unit_01_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22057)

  Source: [lmx_stroud.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-229) · [LMX adapter: math.lm2:6178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6178) · [stroud_rule.c:22102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22102)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_9bcf273291216dd1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_simplex_unit_03_nd`](../../docs/core_catalog/bindings/math.lm2#L6211)

  **Call shape [`lmx_stroud_simplex_unit_03_nd`](../../docs/core_catalog/bindings/math.lm2#L6211):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_simplex_unit_03_nd(input_func input_n)
  ```

  **C implementation:** [stroud_rule.c:22138 (simplex_unit_03_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22138)

  Source: [lmx_stroud.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-230) · [LMX adapter: math.lm2:6178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6178) · [stroud_rule.c:22183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22183)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_7c167de3555ea3ab).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_simplex_unit_05_2_nd`](../../docs/core_catalog/bindings/math.lm2#L6217)

  **Call shape [`lmx_stroud_simplex_unit_05_2_nd`](../../docs/core_catalog/bindings/math.lm2#L6217):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_simplex_unit_05_2_nd(input_func input_n)
  ```

  **C implementation:** [stroud_rule.c:22534 (simplex_unit_05_2_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22534)

  Source: [lmx_stroud.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-232) · [LMX adapter: math.lm2:6178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6178) · [stroud_rule.c:22569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22569)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_50f44660c03a5bbe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_simplex_unit_05_nd`](../../docs/core_catalog/bindings/math.lm2#L6223)

  **Call shape [`lmx_stroud_simplex_unit_05_nd`](../../docs/core_catalog/bindings/math.lm2#L6223):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_simplex_unit_05_nd(input_func input_n)
  ```

  **C implementation:** [stroud_rule.c:22240 (simplex_unit_05_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22240)

  Source: [lmx_stroud.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-231) · [LMX adapter: math.lm2:6178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6178) · [stroud_rule.c:22283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22283)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_087efc5f0be7edfa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_simplex_unit_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L5129)

  **Call shape [`lmx_stroud_simplex_unit_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L5129):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_simplex_unit_volume_nd(input_n)
  ```

  **C implementation:** [stroud_rule.c:22677 (simplex_unit_volume_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22677)

  Source: [lmx_stroud.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-233) · [LMX adapter: math.lm2:5103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5103) · [stroud_rule.c:22705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22705)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_1cade9a6934b73dd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_simplex_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6491)

  **Call shape [`lmx_stroud_simplex_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6491):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_simplex_volume_nd(input_n input_v)
  ```

  **C implementation:** [stroud_rule.c:22721 (simplex_volume_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22721)

  Source: [lmx_stroud.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-234) · [LMX adapter: math.lm2:6478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6478) · [stroud_rule.c:22747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22747)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_d86937e6bd9efc46).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_tetra_07`](../../docs/core_catalog/bindings/math.lm2#L7694)

  **Call shape [`lmx_stroud_tetra_07`](../../docs/core_catalog/bindings/math.lm2#L7694):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_tetra_07(input_func input_x input_y input_z)
  ```

  **C implementation:** [stroud_rule.c:26844 (tetra_07)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26844)

  Source: [lmx_stroud.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-280) · [LMX adapter: math.lm2:7684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7684) · [stroud_rule.c:26889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26889)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_34093cdb29fe3e68).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_tetra_sum`](../../docs/core_catalog/bindings/math.lm2#L7716)

  **Call shape [`lmx_stroud_tetra_sum`](../../docs/core_catalog/bindings/math.lm2#L7716):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_tetra_sum(input_func input_x input_y input_z input_order input_xtab input_ytab input_ztab input_weight)
  ```

  **C implementation:** [stroud_rule.c:26979 (tetra_sum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26979)

  Source: [lmx_stroud.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-282) · [LMX adapter: math.lm2:7699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7699) · [stroud_rule.c:27007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-27007)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_d7f8213cbca89d4b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_tetra_tproduct`](../../docs/core_catalog/bindings/math.lm2#L7733)

  **Call shape [`lmx_stroud_tetra_tproduct`](../../docs/core_catalog/bindings/math.lm2#L7733):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_tetra_tproduct(input_func input_order input_x input_y input_z)
  ```

  **C implementation:** [stroud_rule.c:27059 (tetra_tproduct)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-27059)

  Source: [lmx_stroud.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-285) · [LMX adapter: math.lm2:7721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7721) · [stroud_rule.c:27104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-27104)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_fff4421576ecd1d0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_tetra_unit_set`](../../docs/core_catalog/bindings/math.lm2#L7173)

  **Call shape [`lmx_stroud_tetra_unit_set`](../../docs/core_catalog/bindings/math.lm2#L7173):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_tetra_unit_set(input_rule input_order input_xtab input_ytab input_ztab input_weight)
  ```

  **C implementation:** [stroud_rule.c:27232 (tetra_unit_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-27232)

  Source: [lmx_stroud.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-288) · [LMX adapter: math.lm2:7160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7160) · [stroud_rule.c:27295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-27295)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_228cc93902b1a2d5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_tetra_unit_size`](../../docs/core_catalog/bindings/math.lm2#L5202)

  **Call shape [`lmx_stroud_tetra_unit_size`](../../docs/core_catalog/bindings/math.lm2#L5202):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_tetra_unit_size(input_rule)
  ```

  <a id="worked-capi_17bdfe1fcdbaefee"></a>
  **LMX example · `lmx_stroud_tetra_unit_size`**

  Compare the result of `lmx_stroud_tetra_unit_size` with a threshold of 16, including the boundary.

  ```lm2
  int:
      measured := math.integrate\stroud_rule\lmx_stroud_tetra_unit_size(rule)
      atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [stroud_rule.c:27752 (tetra_unit_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-27752)

  Source: [lmx_stroud.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-287) · [LMX adapter: math.lm2:5172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5172) · [stroud_rule.c:27804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-27804)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_17bdfe1fcdbaefee).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_tetra_unit_sum`](../../docs/core_catalog/bindings/math.lm2#L7751)

  **Call shape [`lmx_stroud_tetra_unit_sum`](../../docs/core_catalog/bindings/math.lm2#L7751):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_tetra_unit_sum(input_func input_order input_xtab input_ytab input_ztab input_weight)
  ```

  **C implementation:** [stroud_rule.c:27889 (tetra_unit_sum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-27889)

  Source: [lmx_stroud.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-290) · [LMX adapter: math.lm2:7738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7738) · [stroud_rule.c:27922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-27922)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_d6594da25572b01a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_tetra_unit_volume`](../../docs/core_catalog/bindings/math.lm2#L7965)

  **Call shape [`lmx_stroud_tetra_unit_volume`](../../docs/core_catalog/bindings/math.lm2#L7965):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_tetra_unit_volume()
  ```

  **C implementation:** [stroud_rule.c:27956 (tetra_unit_volume)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-27956)

  Source: [lmx_stroud.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-292) · [LMX adapter: math.lm2:7940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7940)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_9fcfb641ec13ff33).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_tetra_volume`](../../docs/core_catalog/bindings/math.lm2#L4869)

  **Call shape [`lmx_stroud_tetra_volume`](../../docs/core_catalog/bindings/math.lm2#L4869):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_tetra_volume(input_x input_y input_z)
  ```

  **C implementation:** [stroud_rule.c:27998 (tetra_volume)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-27998)

  Source: [lmx_stroud.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-293) · [LMX adapter: math.lm2:4852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4852) · [stroud_rule.c:28024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28024)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_0a6bdeb3a26cdad1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_triangle_rule_adjust`](../../docs/core_catalog/bindings/math.lm2#L6099)

  **Call shape [`lmx_stroud_triangle_rule_adjust`](../../docs/core_catalog/bindings/math.lm2#L6099):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_triangle_rule_adjust(input_xval input_yval input_order input_xtab input_ytab input_weight input_xtab2 input_ytab2 input_weight2)
  ```

  **C implementation:** [stroud_rule.c:28859 (triangle_rule_adjust)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28859)

  Source: [lmx_stroud.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-310) · [LMX adapter: math.lm2:6085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6085) · [stroud_rule.c:28904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28904)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_b6d422f34e77a568).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_triangle_sub`](../../docs/core_catalog/bindings/math.lm2#L7860)

  **Call shape [`lmx_stroud_triangle_sub`](../../docs/core_catalog/bindings/math.lm2#L7860):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_triangle_sub(input_func input_xval input_yval input_nsub input_order input_xtab input_ytab input_weight)
  ```

  **C implementation:** [stroud_rule.c:28941 (triangle_sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28941)

  Source: [lmx_stroud.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-313) · [LMX adapter: math.lm2:7841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7841) · [stroud_rule.c:28975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28975)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_34b7a4f599c158a3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_triangle_sum`](../../docs/core_catalog/bindings/math.lm2#L7895)

  **Call shape [`lmx_stroud_triangle_sum`](../../docs/core_catalog/bindings/math.lm2#L7895):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_triangle_sum(input_func input_xval input_yval input_order input_xtab input_ytab input_weight)
  ```

  **C implementation:** [stroud_rule.c:29089 (triangle_sum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-29089)

  Source: [lmx_stroud.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-316) · [LMX adapter: math.lm2:7881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7881) · [stroud_rule.c:29123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-29123)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_ec049ef3a0729dca).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_triangle_sum_adjusted`](../../docs/core_catalog/bindings/math.lm2#L7876)

  **Call shape [`lmx_stroud_triangle_sum_adjusted`](../../docs/core_catalog/bindings/math.lm2#L7876):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_triangle_sum_adjusted(input_func input_order input_xtab input_ytab input_weight)
  ```

  **C implementation:** [stroud_rule.c:29168 (triangle_sum_adjusted)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-29168)

  Source: [lmx_stroud.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-319) · [LMX adapter: math.lm2:7865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7865) · [stroud_rule.c:29207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-29207)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_8b1f78284e0ef887).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_triangle_unit_product_set`](../../docs/core_catalog/bindings/math.lm2#L7221)

  **Call shape [`lmx_stroud_triangle_unit_product_set`](../../docs/core_catalog/bindings/math.lm2#L7221):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_triangle_unit_product_set(input_rule input_order input_xtab input_ytab input_weight)
  ```

  **C implementation:** [stroud_rule.c:29235 (triangle_unit_product_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-29235)

  Source: [lmx_stroud.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-321) · [LMX adapter: math.lm2:7178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7178) · [stroud_rule.c:29285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-29285)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_bfdfcb41539082bd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_triangle_unit_product_size`](../../docs/core_catalog/bindings/math.lm2#L5207)

  **Call shape [`lmx_stroud_triangle_unit_product_size`](../../docs/core_catalog/bindings/math.lm2#L5207):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_triangle_unit_product_size(input_rule)
  ```

  **C implementation:** [stroud_rule.c:29347 (triangle_unit_product_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-29347)

  Source: [lmx_stroud.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-323) · [LMX adapter: math.lm2:5172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5172) · [stroud_rule.c:29387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-29387)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_815d8b0d1fb82cd7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_triangle_unit_set`](../../docs/core_catalog/bindings/math.lm2#L7230)

  **Call shape [`lmx_stroud_triangle_unit_set`](../../docs/core_catalog/bindings/math.lm2#L7230):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_triangle_unit_set(input_rule input_order input_xtab input_ytab input_weight)
  ```

  **C implementation:** [stroud_rule.c:29402 (triangle_unit_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-29402)

  Source: [lmx_stroud.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-324) · [LMX adapter: math.lm2:7178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7178) · [stroud_rule.c:29537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-29537)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_1220b55eedb438ac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_triangle_unit_size`](../../docs/core_catalog/bindings/math.lm2#L5223)

  **Call shape [`lmx_stroud_triangle_unit_size`](../../docs/core_catalog/bindings/math.lm2#L5223):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_triangle_unit_size(input_rule)
  ```

  **C implementation:** [stroud_rule.c:30660 (triangle_unit_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-30660)

  Source: [lmx_stroud.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-326) · [LMX adapter: math.lm2:5172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5172) · [stroud_rule.c:30731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-30731)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_aa91749e92415a8e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_triangle_unit_sum`](../../docs/core_catalog/bindings/math.lm2#L7911)

  **Call shape [`lmx_stroud_triangle_unit_sum`](../../docs/core_catalog/bindings/math.lm2#L7911):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_triangle_unit_sum(input_func input_order input_xtab input_ytab input_weight)
  ```

  **C implementation:** [stroud_rule.c:30850 (triangle_unit_sum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-30850)

  Source: [lmx_stroud.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-327) · [LMX adapter: math.lm2:7900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7900) · [stroud_rule.c:30879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-30879)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_76ff4808627daff9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_triangle_unit_volume`](../../docs/core_catalog/bindings/math.lm2#L7970)

  **Call shape [`lmx_stroud_triangle_unit_volume`](../../docs/core_catalog/bindings/math.lm2#L7970):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_triangle_unit_volume()
  ```

  **C implementation:** [stroud_rule.c:30911 (triangle_unit_volume)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-30911)

  Source: [lmx_stroud.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-329) · [LMX adapter: math.lm2:7940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7940)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_df9cad8b7a94296e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_triangle_volume`](../../docs/core_catalog/bindings/math.lm2#L4847)

  **Call shape [`lmx_stroud_triangle_volume`](../../docs/core_catalog/bindings/math.lm2#L4847):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_triangle_volume(input_x input_y)
  ```

  **C implementation:** [stroud_rule.c:30957 (triangle_volume)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-30957)

  Source: [lmx_stroud.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-330) · [LMX adapter: math.lm2:4841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4841) · [stroud_rule.c:30979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-30979)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_ba67fe1070d93816).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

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

- [`math.integrate\lmx_stroud_cube_unit_3d`](../../docs/core_catalog/bindings/math.lm2#L5410)

  **Call shape [`lmx_stroud_cube_unit_3d`](../../docs/core_catalog/bindings/math.lm2#L5410):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_cube_unit_3d(input_func)
  ```

  **C implementation:** [stroud_rule.c:6344 (cube_unit_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6344)

  Source: [lmx_stroud.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-90) · [LMX adapter: math.lm2:5404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5404) · [stroud_rule.c:6386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6386)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_c8c34e0e241c1059).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_cube_unit_nd`](../../docs/core_catalog/bindings/math.lm2#L6173)

  **Call shape [`lmx_stroud_cube_unit_nd`](../../docs/core_catalog/bindings/math.lm2#L6173):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_cube_unit_nd(input_func input_qa input_qb input_n input_k)
  ```

  **C implementation:** [stroud_rule.c:6423 (cube_unit_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6423)

  Source: [lmx_stroud.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-91) · [LMX adapter: math.lm2:6158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6158) · [stroud_rule.c:6468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6468)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_908f661e789c0d11).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_cube_unit_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L5113)

  **Call shape [`lmx_stroud_cube_unit_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L5113):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_cube_unit_volume_nd(input_n)
  ```

  **C implementation:** [stroud_rule.c:6573 (cube_unit_volume_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6573)

  Source: [lmx_stroud.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-93) · [LMX adapter: math.lm2:5103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5103) · [stroud_rule.c:6599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6599)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_a050f42cffbcd016).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_rectangle_3d`](../../docs/core_catalog/bindings/math.lm2#L7622)

  **Call shape [`lmx_stroud_rectangle_3d`](../../docs/core_catalog/bindings/math.lm2#L7622):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_rectangle_3d(input_func input_a input_b)
  ```

  **C implementation:** [stroud_rule.c:21607 (rectangle_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21607)

  Source: [lmx_stroud.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-220) · [LMX adapter: math.lm2:7614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7614) · [stroud_rule.c:21653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21653)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_cc8e623267a53e7a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_rectangle_sub_2d`](../../docs/core_catalog/bindings/math.lm2#L7643)

  **Call shape [`lmx_stroud_rectangle_sub_2d`](../../docs/core_catalog/bindings/math.lm2#L7643):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_rectangle_sub_2d(input_func input_xval input_yval input_nsub input_order input_xtab input_ytab input_weight)
  ```

  **C implementation:** [stroud_rule.c:21704 (rectangle_sub_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21704)

  Source: [lmx_stroud.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-222) · [LMX adapter: math.lm2:7627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7627) · [stroud_rule.c:21734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21734)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_7886309de41437ad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_square_sum`](../../docs/core_catalog/bindings/math.lm2#L7663)

  **Call shape [`lmx_stroud_square_sum`](../../docs/core_catalog/bindings/math.lm2#L7663):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_square_sum(input_func input_center input_r input_order input_xtab input_ytab input_weight)
  ```

  **C implementation:** [stroud_rule.c:26221 (square_sum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26221)

  Source: [lmx_stroud.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-272) · [LMX adapter: math.lm2:7648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7648) · [stroud_rule.c:26253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26253)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_513cecbaf69d35f0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_square_unit_set`](../../docs/core_catalog/bindings/math.lm2#L7212)

  **Call shape [`lmx_stroud_square_unit_set`](../../docs/core_catalog/bindings/math.lm2#L7212):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_square_unit_set(input_rule input_order input_xtab input_ytab input_weight)
  ```

  **C implementation:** [stroud_rule.c:26291 (square_unit_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26291)

  Source: [lmx_stroud.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-274) · [LMX adapter: math.lm2:7178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7178) · [stroud_rule.c:26347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26347)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_c36fd3100a8ccda2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_square_unit_size`](../../docs/core_catalog/bindings/math.lm2#L5194)

  **Call shape [`lmx_stroud_square_unit_size`](../../docs/core_catalog/bindings/math.lm2#L5194):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_square_unit_size(input_rule)
  ```

  <a id="worked-capi_4cdb1c8af4b16393"></a>
  **LMX example · `lmx_stroud_square_unit_size`**

  Compare the result of `lmx_stroud_square_unit_size` with a threshold of 16, including the boundary.

  ```lm2
  int:
      measured := math.integrate\stroud_rule\lmx_stroud_square_unit_size(rule)
      atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [stroud_rule.c:26573 (square_unit_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26573)

  Source: [lmx_stroud.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-276) · [LMX adapter: math.lm2:5172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5172) · [stroud_rule.c:26615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26615)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_4cdb1c8af4b16393).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_square_unit_sum`](../../docs/core_catalog/bindings/math.lm2#L7679)

  **Call shape [`lmx_stroud_square_unit_sum`](../../docs/core_catalog/bindings/math.lm2#L7679):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_square_unit_sum(input_func input_order input_xtab input_ytab input_weight)
  ```

  **C implementation:** [stroud_rule.c:26663 (square_unit_sum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26663)

  Source: [lmx_stroud.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-277) · [LMX adapter: math.lm2:7668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7668) · [stroud_rule.c:26692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26692)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_fd3bffe810130ae9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_torus_square_14c`](../../docs/core_catalog/bindings/math.lm2#L7822)

  **Call shape [`lmx_stroud_torus_square_14c`](../../docs/core_catalog/bindings/math.lm2#L7822):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_torus_square_14c(input_func input_r1 input_r2)
  ```

  **C implementation:** [stroud_rule.c:28509 (torus_square_14c)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28509)

  Source: [lmx_stroud.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-303) · [LMX adapter: math.lm2:7813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7813) · [stroud_rule.c:28550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28550)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_b5a1f00e7c2d3b84).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_torus_square_5c2`](../../docs/core_catalog/bindings/math.lm2#L7836)

  **Call shape [`lmx_stroud_torus_square_5c2`](../../docs/core_catalog/bindings/math.lm2#L7836):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_torus_square_5c2(input_func input_r1 input_r2)
  ```

  **C implementation:** [stroud_rule.c:28617 (torus_square_5c2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28617)

  Source: [lmx_stroud.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-305) · [LMX adapter: math.lm2:7827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7827) · [stroud_rule.c:28658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28658)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_898ca0376dff73c3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_torus_square_area_3d`](../../docs/core_catalog/bindings/math.lm2#L4678)

  **Call shape [`lmx_stroud_torus_square_area_3d`](../../docs/core_catalog/bindings/math.lm2#L4678):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_torus_square_area_3d(input_r1 input_r2)
  ```

  **C implementation:** [stroud_rule.c:28729 (torus_square_area_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28729)

  Source: [lmx_stroud.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-307) · [LMX adapter: math.lm2:4648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4648) · [stroud_rule.c:28757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28757)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_053e897b2ea2ce93).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_torus_square_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4684)

  **Call shape [`lmx_stroud_torus_square_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4684):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_torus_square_volume_3d(input_r1 input_r2)
  ```

  **C implementation:** [stroud_rule.c:28773 (torus_square_volume_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28773)

  Source: [lmx_stroud.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-308) · [LMX adapter: math.lm2:4648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4648) · [stroud_rule.c:28801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28801)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_51aeec639df46f93).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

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

- [`math.integrate\lmx_stroud_circle_annulus`](../../docs/core_catalog/bindings/math.lm2#L7405)

  **Call shape [`lmx_stroud_circle_annulus`](../../docs/core_catalog/bindings/math.lm2#L7405):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_circle_annulus(input_func input_center input_radius1 input_radius2 input_nr)
  ```

  **C implementation:** [stroud_rule.c:1455 (circle_annulus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1455)

  Source: [lmx_stroud.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-25) · [LMX adapter: math.lm2:7391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7391) · [stroud_rule.c:1492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1492)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_2d12d70a31307ab8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_circle_annulus_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4742)

  **Call shape [`lmx_stroud_circle_annulus_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4742):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_circle_annulus_area_2d(input_radius1 input_radius2)
  ```

  **C implementation:** [stroud_rule.c:1575 (circle_annulus_area_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1575)

  Source: [lmx_stroud.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-27) · [LMX adapter: math.lm2:4736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4736) · [stroud_rule.c:1601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1601)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_c2f66fb8690d7d00).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_circle_annulus_sector`](../../docs/core_catalog/bindings/math.lm2#L7427)

  **Call shape [`lmx_stroud_circle_annulus_sector`](../../docs/core_catalog/bindings/math.lm2#L7427):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_circle_annulus_sector(input_func input_center input_radius1 input_radius2 input_theta1 input_theta2 input_nr)
  ```

  **C implementation:** [stroud_rule.c:1617 (circle_annulus_sector)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1617)

  Source: [lmx_stroud.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-28) · [LMX adapter: math.lm2:7410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7410) · [stroud_rule.c:1656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1656)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_f97c252d46251905).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_circle_annulus_sector_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4756)

  **Call shape [`lmx_stroud_circle_annulus_sector_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4756):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_circle_annulus_sector_area_2d(input_radius1 input_radius2 input_theta1 input_theta2)
  ```

  **C implementation:** [stroud_rule.c:1750 (circle_annulus_sector_area_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1750)

  Source: [lmx_stroud.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-31) · [LMX adapter: math.lm2:4746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4746) · [stroud_rule.c:1778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1778)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_38cf4392d684cba6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_circle_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4624)

  **Call shape [`lmx_stroud_circle_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4624):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_circle_area_2d(input_r)
  ```

  <a id="worked-capi_a3dc068ea23ecc18"></a>
  **LMX example · `lmx_stroud_circle_area_2d`**

  Find the area of a round table 1.2 metres across. The function takes a radius.

  ```lm2
  double:
      diameter := 1.2
      area := math.integrate\stroud_rule\lmx_stroud_circle_area_2d(diameter / 2.0)
  ```

  The tabletop covers about 1.131 square metres.

  **C implementation:** [stroud_rule.c:1798 (circle_area_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1798)

  Source: [lmx_stroud.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-33) · [LMX adapter: math.lm2:4614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4614) · [stroud_rule.c:1824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1824)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_a3dc068ea23ecc18).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_circle_cap_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4766)

  **Call shape [`lmx_stroud_circle_cap_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4766):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_circle_cap_area_2d(input_r input_h)
  ```

  **C implementation:** [stroud_rule.c:1840 (circle_cap_area_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1840)

  Source: [lmx_stroud.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-34) · [LMX adapter: math.lm2:4760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4760) · [stroud_rule.c:1873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1873)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_44d81b678a05c09b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_circle_cum`](../../docs/core_catalog/bindings/math.lm2#L7443)

  **Call shape [`lmx_stroud_circle_cum`](../../docs/core_catalog/bindings/math.lm2#L7443):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_circle_cum(input_func input_center input_radius input_order)
  ```

  **C implementation:** [stroud_rule.c:1907 (circle_cum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1907)

  Source: [lmx_stroud.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-35) · [LMX adapter: math.lm2:7432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7432) · [stroud_rule.c:1950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1950)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_22716804c9d869b6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_circle_rt_set`](../../docs/core_catalog/bindings/math.lm2#L7373)

  **Call shape [`lmx_stroud_circle_rt_set`](../../docs/core_catalog/bindings/math.lm2#L7373):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_circle_rt_set(input_rule input_nr input_nt input_nc input_ra input_rw input_ta input_tw input_cw)
  ```

  **C implementation:** [stroud_rule.c:1990 (circle_rt_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1990)

  Source: [lmx_stroud.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-37) · [LMX adapter: math.lm2:7359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7359) · [stroud_rule.c:2066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2066)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_f2a82be6f69e6472).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_circle_rt_size`](../../docs/core_catalog/bindings/math.lm2#L7386)

  **Call shape [`lmx_stroud_circle_rt_size`](../../docs/core_catalog/bindings/math.lm2#L7386):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_circle_rt_size(input_rule input_nr input_nt input_nc)
  ```

  **C implementation:** [stroud_rule.c:2265 (circle_rt_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2265)

  Source: [lmx_stroud.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-39) · [LMX adapter: math.lm2:7378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7378) · [stroud_rule.c:2342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2342)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_2f7d3d83a39965f4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_circle_rt_sum`](../../docs/core_catalog/bindings/math.lm2#L7469)

  **Call shape [`lmx_stroud_circle_rt_sum`](../../docs/core_catalog/bindings/math.lm2#L7469):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_circle_rt_sum(input_func input_center input_radius input_nr input_ra input_rw input_nt input_ta input_tw input_zw)
  ```

  **C implementation:** [stroud_rule.c:2411 (circle_rt_sum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2411)

  Source: [lmx_stroud.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-40) · [LMX adapter: math.lm2:7448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7448) · [stroud_rule.c:2451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2451)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_fe4463ccaba2852f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_circle_sector`](../../docs/core_catalog/bindings/math.lm2#L7490)

  **Call shape [`lmx_stroud_circle_sector`](../../docs/core_catalog/bindings/math.lm2#L7490):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_circle_sector(input_func input_center input_radius input_theta1 input_theta2 input_nr)
  ```

  **C implementation:** [stroud_rule.c:2507 (circle_sector)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2507)

  Source: [lmx_stroud.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-43) · [LMX adapter: math.lm2:7474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7474) · [stroud_rule.c:2538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2538)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_23aced4951d3a3e5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_circle_sector_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4714)

  **Call shape [`lmx_stroud_circle_sector_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4714):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_circle_sector_area_2d(input_r input_theta1 input_theta2)
  ```

  **C implementation:** [stroud_rule.c:2632 (circle_sector_area_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2632)

  Source: [lmx_stroud.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-45) · [LMX adapter: math.lm2:4705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4705) · [stroud_rule.c:2659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2659)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_dc2bf4584b255c2b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_circle_xy_set`](../../docs/core_catalog/bindings/math.lm2#L7191)

  **Call shape [`lmx_stroud_circle_xy_set`](../../docs/core_catalog/bindings/math.lm2#L7191):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_circle_xy_set(input_rule input_order input_xtab input_ytab input_weight)
  ```

  **C implementation:** [stroud_rule.c:2727 (circle_xy_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2727)

  Source: [lmx_stroud.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-47) · [LMX adapter: math.lm2:7178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7178) · [stroud_rule.c:2788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2788)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_609bf4e9a98107e9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_circle_xy_size`](../../docs/core_catalog/bindings/math.lm2#L5181)

  **Call shape [`lmx_stroud_circle_xy_size`](../../docs/core_catalog/bindings/math.lm2#L5181):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_circle_xy_size(input_rule)
  ```

  **C implementation:** [stroud_rule.c:3341 (circle_xy_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3341)

  Source: [lmx_stroud.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-49) · [LMX adapter: math.lm2:5172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5172) · [stroud_rule.c:3386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3386)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_b2cf54c765dbd05c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_circle_xy_sum`](../../docs/core_catalog/bindings/math.lm2#L7512)

  **Call shape [`lmx_stroud_circle_xy_sum`](../../docs/core_catalog/bindings/math.lm2#L7512):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_circle_xy_sum(input_func input_center input_r input_order input_xtab input_ytab input_weight)
  ```

  **C implementation:** [stroud_rule.c:3473 (circle_xy_sum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3473)

  Source: [lmx_stroud.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-50) · [LMX adapter: math.lm2:7495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7495) · [stroud_rule.c:3503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3503)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_1b6cf91ad3eba4fc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_cone_unit_3d`](../../docs/core_catalog/bindings/math.lm2#L5387)

  **Call shape [`lmx_stroud_cone_unit_3d`](../../docs/core_catalog/bindings/math.lm2#L5387):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_cone_unit_3d(input_func)
  ```

  **C implementation:** [stroud_rule.c:5986 (cone_unit_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5986)

  Source: [lmx_stroud.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-85) · [LMX adapter: math.lm2:5381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5381) · [stroud_rule.c:6030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6030)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_fb8d50ab928dedf6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_cone_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4772)

  **Call shape [`lmx_stroud_cone_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4772):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_cone_volume_3d(input_r input_h)
  ```

  **C implementation:** [stroud_rule.c:6143 (cone_volume_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6143)

  Source: [lmx_stroud.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-86) · [LMX adapter: math.lm2:4760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4760) · [stroud_rule.c:6167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6167)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_572cf84ee3cf5792).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_torus_1`](../../docs/core_catalog/bindings/math.lm2#L7781)

  **Call shape [`lmx_stroud_torus_1`](../../docs/core_catalog/bindings/math.lm2#L7781):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_torus_1(input_func input_r1 input_r2 input_n)
  ```

  **C implementation:** [stroud_rule.c:28041 (torus_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28041)

  Source: [lmx_stroud.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-294) · [LMX adapter: math.lm2:7770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7770) · [stroud_rule.c:28080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28080)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_c913fc611506bfef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_torus_14s`](../../docs/core_catalog/bindings/math.lm2#L7765)

  **Call shape [`lmx_stroud_torus_14s`](../../docs/core_catalog/bindings/math.lm2#L7765):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_torus_14s(input_func input_r1 input_r2)
  ```

  **C implementation:** [stroud_rule.c:28135 (torus_14s)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28135)

  Source: [lmx_stroud.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-296) · [LMX adapter: math.lm2:7756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7756) · [stroud_rule.c:28174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28174)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_0574f5136588a64a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_torus_5s2`](../../docs/core_catalog/bindings/math.lm2#L7795)

  **Call shape [`lmx_stroud_torus_5s2`](../../docs/core_catalog/bindings/math.lm2#L7795):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_torus_5s2(input_func input_r1 input_r2)
  ```

  **C implementation:** [stroud_rule.c:28238 (torus_5s2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28238)

  Source: [lmx_stroud.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-298) · [LMX adapter: math.lm2:7786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7786) · [stroud_rule.c:28277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28277)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_fca3c2110183fe58).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_torus_6s2`](../../docs/core_catalog/bindings/math.lm2#L7808)

  **Call shape [`lmx_stroud_torus_6s2`](../../docs/core_catalog/bindings/math.lm2#L7808):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_torus_6s2(input_func input_r1 input_r2)
  ```

  **C implementation:** [stroud_rule.c:28345 (torus_6s2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28345)

  Source: [lmx_stroud.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-300) · [LMX adapter: math.lm2:7800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7800) · [stroud_rule.c:28384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28384)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_fe5bd0d78b5a7ca5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_torus_area_3d`](../../docs/core_catalog/bindings/math.lm2#L4672)

  **Call shape [`lmx_stroud_torus_area_3d`](../../docs/core_catalog/bindings/math.lm2#L4672):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_torus_area_3d(input_r1 input_r2)
  ```

  **C implementation:** [stroud_rule.c:28467 (torus_area_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28467)

  Source: [lmx_stroud.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-302) · [LMX adapter: math.lm2:4648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4648) · [stroud_rule.c:28493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28493)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_edbef63f63cdb301).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_torus_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4690)

  **Call shape [`lmx_stroud_torus_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4690):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_torus_volume_3d(input_r1 input_r2)
  ```

  **C implementation:** [stroud_rule.c:28817 (torus_volume_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28817)

  Source: [lmx_stroud.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-309) · [LMX adapter: math.lm2:4648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4648) · [stroud_rule.c:28843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28843)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_7285e9a2c0927a6b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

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

- [`math.integrate\lmx_quadpack_G_K15`](../../docs/core_catalog/bindings/math.lm2#L3548)

  Gauss-Kronrod for integration over finite range.

  **Call shape [`lmx_quadpack_G_K15`](../../docs/core_catalog/bindings/math.lm2#L3548):**

  ```lm2
  math.integrate\cquadpack\lmx_quadpack_G_K15(input_f input_a input_b input_abserr input_resabs input_resasc input_user_data)
  ```

  **C implementation:** [dqk15.c:3 (G_K15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqk15.c&lang=en#line-3)

  Source: [lmx_quadpack.h:11](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=en#line-11) · [LMX adapter: math.lm2:3533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3533) · [lmx_quadpack.h:12](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=en#line-12) · [LMX adapter: math.lm2:3533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3533)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_503910d32201e417).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)

- [`math.integrate\lmx_quadpack_G_K15I`](../../docs/core_catalog/bindings/math.lm2#L3651)

  Gauss-Kronrod for integration over infinite range.

  **Call shape [`lmx_quadpack_G_K15I`](../../docs/core_catalog/bindings/math.lm2#L3651):**

  ```lm2
  math.integrate\cquadpack\lmx_quadpack_G_K15I(input_f input_boun input_inf input_a input_b input_abserr input_resabs input_resasc input_user_data)
  ```

  **C implementation:** [dqk15i.c:3 (G_K15I)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqk15i.c&lang=en#line-3)

  Source: [lmx_quadpack.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=en#line-25) · [LMX adapter: math.lm2:3632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3632) · [lmx_quadpack.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=en#line-26) · [LMX adapter: math.lm2:3632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3632)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_4ad1d122c9cf0e29).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)

- [`math.integrate\lmx_quadpack_G_K15W`](../../docs/core_catalog/bindings/math.lm2#L3681)

  Gauss-Kronrod for integration of weighted function.

  **Call shape [`lmx_quadpack_G_K15W`](../../docs/core_catalog/bindings/math.lm2#L3681):**

  ```lm2
  math.integrate\cquadpack\lmx_quadpack_G_K15W(input_f input_w input_p1 input_p2 input_p3 input_p4 input_kp input_a input_b input_abserr input_resabs input_resasc input_user_data)
  ```

  **C implementation:** [dqk15w.c:3 (G_K15W)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqk15w.c&lang=en#line-3)

  Source: [lmx_quadpack.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=en#line-29) · [LMX adapter: math.lm2:3656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3656) · [lmx_quadpack.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=en#line-30) · [LMX adapter: math.lm2:3656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3656)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_e8c5411c6cf317f1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)

- [`math.integrate\lmx_quadpack_G_K21`](../../docs/core_catalog/bindings/math.lm2#L3559)

  **Call shape [`lmx_quadpack_G_K21`](../../docs/core_catalog/bindings/math.lm2#L3559):**

  ```lm2
  math.integrate\cquadpack\lmx_quadpack_G_K21(input_f input_a input_b input_abserr input_resabs input_resasc input_user_data)
  ```

  **C implementation:** [dqk21.c:3 (G_K21)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqk21.c&lang=en#line-3)

  Source: [lmx_quadpack.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=en#line-14) · [LMX adapter: math.lm2:3533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3533)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_2e6d36976c9173b7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)

- [`math.integrate\lmx_quadpack_G_K31`](../../docs/core_catalog/bindings/math.lm2#L3570)

  **Call shape [`lmx_quadpack_G_K31`](../../docs/core_catalog/bindings/math.lm2#L3570):**

  ```lm2
  math.integrate\cquadpack\lmx_quadpack_G_K31(input_f input_a input_b input_abserr input_resabs input_resasc input_user_data)
  ```

  **C implementation:** [dqk31.c:3 (G_K31)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqk31.c&lang=en#line-3)

  Source: [lmx_quadpack.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=en#line-16) · [LMX adapter: math.lm2:3533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3533)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_eec263c026e1be57).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)

- [`math.integrate\lmx_quadpack_G_K41`](../../docs/core_catalog/bindings/math.lm2#L3581)

  **Call shape [`lmx_quadpack_G_K41`](../../docs/core_catalog/bindings/math.lm2#L3581):**

  ```lm2
  math.integrate\cquadpack\lmx_quadpack_G_K41(input_f input_a input_b input_abserr input_resabs input_resasc input_user_data)
  ```

  **C implementation:** [dqk41.c:5 (G_K41)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqk41.c&lang=en#line-5)

  Source: [lmx_quadpack.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=en#line-18) · [LMX adapter: math.lm2:3533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3533)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_64922beb7488b62e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)

- [`math.integrate\lmx_quadpack_G_K51`](../../docs/core_catalog/bindings/math.lm2#L3592)

  **Call shape [`lmx_quadpack_G_K51`](../../docs/core_catalog/bindings/math.lm2#L3592):**

  ```lm2
  math.integrate\cquadpack\lmx_quadpack_G_K51(input_f input_a input_b input_abserr input_resabs input_resasc input_user_data)
  ```

  **C implementation:** [dqk51.c:5 (G_K51)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqk51.c&lang=en#line-5)

  Source: [lmx_quadpack.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=en#line-20) · [LMX adapter: math.lm2:3533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3533)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_dba2592ecfa43e3e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)

- [`math.integrate\lmx_quadpack_G_K61`](../../docs/core_catalog/bindings/math.lm2#L3603)

  **Call shape [`lmx_quadpack_G_K61`](../../docs/core_catalog/bindings/math.lm2#L3603):**

  ```lm2
  math.integrate\cquadpack\lmx_quadpack_G_K61(input_f input_a input_b input_abserr input_resabs input_resasc input_user_data)
  ```

  **C implementation:** [dqk61.c:5 (G_K61)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqk61.c&lang=en#line-5)

  Source: [lmx_quadpack.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=en#line-22) · [LMX adapter: math.lm2:3533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3533)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_eb980b36bb702032).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)

- [`math.integrate\lmx_sparse_cc`](../../docs/core_catalog/bindings/math.lm2#L4001)

  **Call shape [`lmx_sparse_cc`](../../docs/core_catalog/bindings/math.lm2#L4001):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_cc(input_n input_x input_w)
  ```

  **C implementation:** [sparse_grid_hw.c:202 (cc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-202)

  Source: [lmx_sparse_grid_hw.h:11](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-11) · [LMX adapter: math.lm2:3994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3994) · [sparse_grid_hw.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-238)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_fa156a7169e8f8e5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_cce_order`](../../docs/core_catalog/bindings/math.lm2#L3850)

  **LMX example:**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_cce_order(3)
  ```

  Expected result — `5`.

  **Call shape [`lmx_sparse_cce_order`](../../docs/core_catalog/bindings/math.lm2#L3850):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_cce_order(input_l)
  ```

  **C implementation:** [sparse_grid_hw.c:10 (cce_order)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-10)

  Source: [lmx_sparse_grid_hw.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-8) · [LMX adapter: math.lm2:3845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3845) · [sparse_grid_hw.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_3f328afa80aba66f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_ccl_order`](../../docs/core_catalog/bindings/math.lm2#L3855)

  **Call shape [`lmx_sparse_ccl_order`](../../docs/core_catalog/bindings/math.lm2#L3855):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_ccl_order(input_l)
  ```

  <a id="worked-capi_0bb0caf1568caef1"></a>
  **LMX example · `lmx_sparse_ccl_order`**

  Compare the result of `lmx_sparse_ccl_order` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := math.integrate\sparse_grid_hw\lmx_sparse_ccl_order(l)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [sparse_grid_hw.c:63 (ccl_order)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-63)

  Source: [lmx_sparse_grid_hw.h:9](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-9) · [LMX adapter: math.lm2:3845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3845) · [sparse_grid_hw.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-85)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_0bb0caf1568caef1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_ccs_order`](../../docs/core_catalog/bindings/math.lm2#L3860)

  **Call shape [`lmx_sparse_ccs_order`](../../docs/core_catalog/bindings/math.lm2#L3860):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_ccs_order(input_l)
  ```

  **C implementation:** [sparse_grid_hw.c:110 (ccs_order)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-110)

  Source: [lmx_sparse_grid_hw.h:10](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-10) · [LMX adapter: math.lm2:3845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3845) · [sparse_grid_hw.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-165)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_a03526b6db4d8f63).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_gqn`](../../docs/core_catalog/bindings/math.lm2#L4008)

  **Call shape [`lmx_sparse_gqn`](../../docs/core_catalog/bindings/math.lm2#L4008):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_gqn(input_n input_x input_w)
  ```

  **C implementation:** [sparse_grid_hw.c:639 (gqn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-639)

  Source: [lmx_sparse_grid_hw.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-17) · [LMX adapter: math.lm2:3994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3994) · [sparse_grid_hw.c:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-674)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_054f664d7cc7334b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_gqn2_order`](../../docs/core_catalog/bindings/math.lm2#L3865)

  **Call shape [`lmx_sparse_gqn2_order`](../../docs/core_catalog/bindings/math.lm2#L3865):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_gqn2_order(input_l)
  ```

  **C implementation:** [sparse_grid_hw.c:1163 (gqn2_order)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1163)

  Source: [lmx_sparse_grid_hw.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-19) · [LMX adapter: math.lm2:3845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3845) · [sparse_grid_hw.c:1191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1191)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_ae2124eb7d074bc9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_gqn_order`](../../docs/core_catalog/bindings/math.lm2#L3870)

  **Call shape [`lmx_sparse_gqn_order`](../../docs/core_catalog/bindings/math.lm2#L3870):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_gqn_order(input_l)
  ```

  **C implementation:** [sparse_grid_hw.c:1106 (gqn_order)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1106)

  Source: [lmx_sparse_grid_hw.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-18) · [LMX adapter: math.lm2:3845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3845) · [sparse_grid_hw.c:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1128)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_f71b55cd3e6f56bf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_gqu`](../../docs/core_catalog/bindings/math.lm2#L4015)

  **Call shape [`lmx_sparse_gqu`](../../docs/core_catalog/bindings/math.lm2#L4015):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_gqu(input_n input_x input_w)
  ```

  **C implementation:** [sparse_grid_hw.c:1226 (gqu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1226)

  Source: [lmx_sparse_grid_hw.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-20) · [LMX adapter: math.lm2:3994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3994) · [sparse_grid_hw.c:1260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1260)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_71a0683b022c6735).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

  <a id="scenario-more_science_gaussian_quadrature"></a>
  **An integral under a uniform distribution**

  A three-point Gaussian rule on [0,1] supplies nodes and weights for integrating x⁴. Sum the function values multiplied by these weights.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"

  GaussianQuadrature:
      return: int
      run:
          [3]double: x w
          double:
              value := 0
              mass := 0
          math.integrate\lmx_sparse_gqu(3 @x[0] @w[0])
          int: i := 0
          while: i < 3
              value := value + w[i] * x[i] * x[i] * x[i] * x[i]
              mass := mass + w[i]
              i := i + 1
          Standard\assert(math.fabs(mass - 1.0) < 1e-14)
          Standard\assert(math.fabs(value - 0.2) < 1e-14)
          Standard\puts("integral x^4 on [0,1] = 0.2; weight sum = 1")
          return: 0
  ```

  The weights sum to 1 and the integral is 1/5 with absolute error below 10⁻¹⁴. On this interval, the integral is also the function’s mean value.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_gaussian_quadrature.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_gaussian_quadrature.lm3&lang=en&ref=main#line-1)

- [`math.integrate\lmx_sparse_gqu_order`](../../docs/core_catalog/bindings/math.lm2#L3875)

  **Call shape [`lmx_sparse_gqu_order`](../../docs/core_catalog/bindings/math.lm2#L3875):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_gqu_order(input_l)
  ```

  **C implementation:** [sparse_grid_hw.c:1692 (gqu_order)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1692)

  Source: [lmx_sparse_grid_hw.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-21) · [LMX adapter: math.lm2:3845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3845) · [sparse_grid_hw.c:1714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1714)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_bdbbee1ccb7cb112).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_kpn`](../../docs/core_catalog/bindings/math.lm2#L4022)

  **Call shape [`lmx_sparse_kpn`](../../docs/core_catalog/bindings/math.lm2#L4022):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_kpn(input_n input_x input_w)
  ```

  **C implementation:** [sparse_grid_hw.c:2546 (kpn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2546)

  Source: [lmx_sparse_grid_hw.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-36) · [LMX adapter: math.lm2:3994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3994) · [sparse_grid_hw.c:2592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2592)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_a1aab498d4e8cea6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_kpn_order`](../../docs/core_catalog/bindings/math.lm2#L3880)

  **Call shape [`lmx_sparse_kpn_order`](../../docs/core_catalog/bindings/math.lm2#L3880):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_kpn_order(input_l)
  ```

  **C implementation:** [sparse_grid_hw.c:2786 (kpn_order)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2786)

  Source: [lmx_sparse_grid_hw.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-37) · [LMX adapter: math.lm2:3845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3845) · [sparse_grid_hw.c:2808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2808)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_f756b6934fee4c63).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_kpu`](../../docs/core_catalog/bindings/math.lm2#L4029)

  **Call shape [`lmx_sparse_kpu`](../../docs/core_catalog/bindings/math.lm2#L4029):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_kpu(input_n input_x input_w)
  ```

  **C implementation:** [sparse_grid_hw.c:2874 (kpu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2874)

  Source: [lmx_sparse_grid_hw.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-38) · [LMX adapter: math.lm2:3994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3994) · [sparse_grid_hw.c:2923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2923)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_de3c2cb2f132d4a4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_kpu_order`](../../docs/core_catalog/bindings/math.lm2#L3885)

  **Call shape [`lmx_sparse_kpu_order`](../../docs/core_catalog/bindings/math.lm2#L3885):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_kpu_order(input_l)
  ```

  **C implementation:** [sparse_grid_hw.c:3233 (kpu_order)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-3233)

  Source: [lmx_sparse_grid_hw.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-39) · [LMX adapter: math.lm2:3845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3845) · [sparse_grid_hw.c:3255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-3255)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_36c3d264245cd136).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_quad_rule_print`](../../docs/core_catalog/bindings/math.lm2#L4269)

  **Call shape [`lmx_sparse_quad_rule_print`](../../docs/core_catalog/bindings/math.lm2#L4269):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_quad_rule_print(input_m input_n input_x input_w input_title)
  ```

  **C implementation:** [sparse_grid_hw.c:3823 (quad_rule_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-3823)

  Source: [lmx_sparse_grid_hw.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-45) · [LMX adapter: math.lm2:4259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4259) · [sparse_grid_hw.c:3845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-3845)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_4d71ee1acfcfe636).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_rule_adjust`](../../docs/core_catalog/bindings/math.lm2#L3954)

  **Call shape [`lmx_sparse_rule_adjust`](../../docs/core_catalog/bindings/math.lm2#L3954):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_rule_adjust(input_a input_b input_c input_d input_n input_x input_w)
  ```

  **C implementation:** [sparse_grid_hw.c:5413 (rule_adjust)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5413)

  Source: [lmx_sparse_grid_hw.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-67) · [LMX adapter: math.lm2:3940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3940) · [sparse_grid_hw.c:5441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5441)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_b9402640310133f9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_rule_sort`](../../docs/core_catalog/bindings/math.lm2#L4254)

  **Call shape [`lmx_sparse_rule_sort`](../../docs/core_catalog/bindings/math.lm2#L4254):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_rule_sort(input_m input_n input_x input_w)
  ```

  **C implementation:** [sparse_grid_hw.c:5482 (rule_sort)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5482)

  Source: [lmx_sparse_grid_hw.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-69) · [LMX adapter: math.lm2:4246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4246) · [sparse_grid_hw.c:5509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5509)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_f9361a2476db9801).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_stroud_rule_adjust`](../../docs/core_catalog/bindings/math.lm2#L6116)

  **Call shape [`lmx_stroud_rule_adjust`](../../docs/core_catalog/bindings/math.lm2#L6116):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_rule_adjust(input_a input_b input_c input_d input_order input_x input_w)
  ```

  **C implementation:** [stroud_rule.c:21835 (rule_adjust)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21835)

  Source: [lmx_stroud.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-225) · [LMX adapter: math.lm2:6104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6104) · [stroud_rule.c:21868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21868)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_6b1e9ebcdcbfdfc7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

<a id="example-capi_3f328afa80aba66f"></a>
### LMX example · `lmx_sparse_cce_order`

Use a level-three Clenshaw–Curtis rule for two-dimensional integration. First find the node count along one axis.

```lm2
GridPoints:
    return: int
    run:
        int:
            level := 3
            nodes := math.integrate\sparse_grid_hw\lmx_sparse_cce_order(level)
        return: nodes * nodes
```

There are 5 nodes per axis. Taking every pair produces a full grid of 25 points.

[`lmx_sparse_cce_order`](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_3f328afa80aba66f) · [Reference inputs](../../docs/core_catalog/bindings/base_sparse_grid_hw.help.lm2#L46) · [Call check](../../docs/core_catalog/bindings/base_sparse_grid_hw.help.lm2#L59)

**Practical examples**

- [An integral under a uniform distribution](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#scenario-more_science_gaussian_quadrature)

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

- [`math.integrate\lmx_sparse_fn_integral`](../../docs/core_catalog/bindings/math.lm2#L3801)

  **Call shape [`lmx_sparse_fn_integral`](../../docs/core_catalog/bindings/math.lm2#L3801):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_fn_integral(input_d)
  ```

  **C implementation:** [sparse_grid_hw.c:321 (fn_integral)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-321)

  Source: [lmx_sparse_grid_hw.h:12](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-12) · [LMX adapter: math.lm2:3796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3796) · [sparse_grid_hw.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-343)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_d9a08dbbd164a0cd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_fn_value`](../../docs/core_catalog/bindings/math.lm2#L4219)

  **Call shape [`lmx_sparse_fn_value`](../../docs/core_catalog/bindings/math.lm2#L4219):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_fn_value(input_d input_n input_x)
  ```

  **C implementation:** [sparse_grid_hw.c:359 (fn_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-359)

  Source: [lmx_sparse_grid_hw.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-13) · [LMX adapter: math.lm2:4211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4211) · [sparse_grid_hw.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-381)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_243072d639cc1dc5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_fu_integral`](../../docs/core_catalog/bindings/math.lm2#L3806)

  **Call shape [`lmx_sparse_fu_integral`](../../docs/core_catalog/bindings/math.lm2#L3806):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_fu_integral(input_d)
  ```

  **C implementation:** [sparse_grid_hw.c:407 (fu_integral)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-407)

  Source: [lmx_sparse_grid_hw.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-14) · [LMX adapter: math.lm2:3796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3796) · [sparse_grid_hw.c:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-434)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_f5494d257c69f42e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_fu_value`](../../docs/core_catalog/bindings/math.lm2#L4226)

  **Call shape [`lmx_sparse_fu_value`](../../docs/core_catalog/bindings/math.lm2#L4226):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_fu_value(input_d input_n input_x)
  ```

  **C implementation:** [sparse_grid_hw.c:449 (fu_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-449)

  Source: [lmx_sparse_grid_hw.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-15) · [LMX adapter: math.lm2:4211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4211) · [sparse_grid_hw.c:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-471)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_f034acd3ce33d027).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_get_seq`](../../docs/core_catalog/bindings/math.lm2#L3792)

  **Call shape [`lmx_sparse_get_seq`](../../docs/core_catalog/bindings/math.lm2#L3792):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_get_seq(input_d input_norm input_seq_num)
  ```

  **C implementation:** [sparse_grid_hw.c:503 (get_seq)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-503)

  Source: [lmx_sparse_grid_hw.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-16) · [LMX adapter: math.lm2:3785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3785) · [sparse_grid_hw.c:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-547)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_825e28996303e99b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_i4_choose`](../../docs/core_catalog/bindings/math.lm2#L3905)

  **Call shape [`lmx_sparse_i4_choose`](../../docs/core_catalog/bindings/math.lm2#L3905):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_i4_choose(input_n input_k)
  ```

  **C implementation:** [sparse_grid_hw.c:1749 (i4_choose)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1749)

  Source: [lmx_sparse_grid_hw.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-22) · [LMX adapter: math.lm2:3899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3899) · [sparse_grid_hw.c:1788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1788)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_32d2ef686613e5ab).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_i4_factorial2`](../../docs/core_catalog/bindings/math.lm2#L3895)

  **Call shape [`lmx_sparse_i4_factorial2`](../../docs/core_catalog/bindings/math.lm2#L3895):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_i4_factorial2(input_n)
  ```

  **C implementation:** [sparse_grid_hw.c:1826 (i4_factorial2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1826)

  Source: [lmx_sparse_grid_hw.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-23) · [LMX adapter: math.lm2:3889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3889) · [sparse_grid_hw.c:1853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1853)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_6a4ebd4d5476d844).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_i4_max`](../../docs/core_catalog/bindings/math.lm2#L3825)

  **Call shape [`lmx_sparse_i4_max`](../../docs/core_catalog/bindings/math.lm2#L3825):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_i4_max(input_i1 input_i2)
  ```

  **C implementation:** [sparse_grid_hw.c:1883 (i4_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1883)

  Source: [lmx_sparse_grid_hw.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-24) · [LMX adapter: math.lm2:3819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3819) · [sparse_grid_hw.c:1905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1905)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_f1098ad99975f5bd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_i4_min`](../../docs/core_catalog/bindings/math.lm2#L3831)

  **Call shape [`lmx_sparse_i4_min`](../../docs/core_catalog/bindings/math.lm2#L3831):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_i4_min(input_i1 input_i2)
  ```

  **C implementation:** [sparse_grid_hw.c:1926 (i4_min)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1926)

  Source: [lmx_sparse_grid_hw.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-25) · [LMX adapter: math.lm2:3819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3819) · [sparse_grid_hw.c:1948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1948)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_35f0ec3f3cabee4a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_i4_mop`](../../docs/core_catalog/bindings/math.lm2#L3815)

  **Call shape [`lmx_sparse_i4_mop`](../../docs/core_catalog/bindings/math.lm2#L3815):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_i4_mop(input_i)
  ```

  **C implementation:** [sparse_grid_hw.c:1969 (i4_mop)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1969)

  Source: [lmx_sparse_grid_hw.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-26) · [LMX adapter: math.lm2:3810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3810) · [sparse_grid_hw.c:1995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1995)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_af88064caed3e68e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_i4_power`](../../docs/core_catalog/bindings/math.lm2#L3841)

  **Call shape [`lmx_sparse_i4_power`](../../docs/core_catalog/bindings/math.lm2#L3841):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_i4_power(input_i input_j)
  ```

  **C implementation:** [sparse_grid_hw.c:2017 (i4_power)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2017)

  Source: [lmx_sparse_grid_hw.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-27) · [LMX adapter: math.lm2:3835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3835) · [sparse_grid_hw.c:2039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2039)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_f2d8ab7c06fde24b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_i4mat_print`](../../docs/core_catalog/bindings/math.lm2#L4372)

  **Call shape [`lmx_sparse_i4mat_print`](../../docs/core_catalog/bindings/math.lm2#L4372):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_i4mat_print(input_m input_n input_a input_title)
  ```

  **C implementation:** [sparse_grid_hw.c:2097 (i4mat_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2097)

  Source: [lmx_sparse_grid_hw.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-28) · [LMX adapter: math.lm2:4363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4363) · [sparse_grid_hw.c:2127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_b748b42163c8afa5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_i4mat_print_some`](../../docs/core_catalog/bindings/math.lm2#L4358)

  **Call shape [`lmx_sparse_i4mat_print_some`](../../docs/core_catalog/bindings/math.lm2#L4358):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_i4mat_print_some(input_m input_n input_a input_ilo input_jlo input_ihi input_jhi input_title)
  ```

  **C implementation:** [sparse_grid_hw.c:2138 (i4mat_print_some)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2138)

  Source: [lmx_sparse_grid_hw.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-29) · [LMX adapter: math.lm2:4340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4340) · [sparse_grid_hw.c:2171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2171)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_b34539324294eec9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_i4vec_cum0_new`](../../docs/core_catalog/bindings/math.lm2#L4165)

  **Call shape [`lmx_sparse_i4vec_cum0_new`](../../docs/core_catalog/bindings/math.lm2#L4165):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_i4vec_cum0_new(input_n input_a)
  ```

  **C implementation:** [sparse_grid_hw.c:2245 (i4vec_cum0_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2245)

  Source: [lmx_sparse_grid_hw.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-31) · [LMX adapter: math.lm2:4158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4158) · [sparse_grid_hw.c:2286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2286)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_1d0abb9cdf9922b3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_i4vec_print`](../../docs/core_catalog/bindings/math.lm2#L4199)

  **Call shape [`lmx_sparse_i4vec_print`](../../docs/core_catalog/bindings/math.lm2#L4199):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_i4vec_print(input_n input_a input_title)
  ```

  **C implementation:** [sparse_grid_hw.c:2309 (i4vec_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2309)

  Source: [lmx_sparse_grid_hw.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-32) · [LMX adapter: math.lm2:4191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4191) · [sparse_grid_hw.c:2337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2337)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_23a5d0bfa4e94e7d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_i4vec_product`](../../docs/core_catalog/bindings/math.lm2#L4148)

  **Call shape [`lmx_sparse_i4vec_product`](../../docs/core_catalog/bindings/math.lm2#L4148):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_i4vec_product(input_n input_a)
  ```

  **C implementation:** [sparse_grid_hw.c:2356 (i4vec_product)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2356)

  Source: [lmx_sparse_grid_hw.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-33) · [LMX adapter: math.lm2:4141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4141) · [sparse_grid_hw.c:2394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2394)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_c206b04bde242206).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_i4vec_sum`](../../docs/core_catalog/bindings/math.lm2#L4154)

  **Call shape [`lmx_sparse_i4vec_sum`](../../docs/core_catalog/bindings/math.lm2#L4154):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_i4vec_sum(input_n input_a)
  ```

  **C implementation:** [sparse_grid_hw.c:2414 (i4vec_sum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2414)

  Source: [lmx_sparse_grid_hw.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-34) · [LMX adapter: math.lm2:4141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4141) · [sparse_grid_hw.c:2452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2452)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_dc74f509b3ff66a9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_i4vec_transpose_print`](../../docs/core_catalog/bindings/math.lm2#L4206)

  **Call shape [`lmx_sparse_i4vec_transpose_print`](../../docs/core_catalog/bindings/math.lm2#L4206):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_i4vec_transpose_print(input_n input_a input_title)
  ```

  **C implementation:** [sparse_grid_hw.c:2472 (i4vec_transpose_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2472)

  Source: [lmx_sparse_grid_hw.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-35) · [LMX adapter: math.lm2:4191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4191) · [sparse_grid_hw.c:2509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2509)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_39df382874b79cad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_num_seq`](../../docs/core_catalog/bindings/math.lm2#L3911)

  **Call shape [`lmx_sparse_num_seq`](../../docs/core_catalog/bindings/math.lm2#L3911):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_num_seq(input_n input_k)
  ```

  **C implementation:** [sparse_grid_hw.c:3310 (num_seq)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-3310)

  Source: [lmx_sparse_grid_hw.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-40) · [LMX adapter: math.lm2:3899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3899) · [sparse_grid_hw.c:3370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-3370)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_131b799265049547).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_nwspgr`](../../docs/core_catalog/bindings/math.lm2#L4468)

  **Call shape [`lmx_sparse_nwspgr`](../../docs/core_catalog/bindings/math.lm2#L4468):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_nwspgr(input_rule input_rule_order input_dim input_k input_r_size input_s_size input_nodes input_weights)
  ```

  **C implementation:** [sparse_grid_hw.c:3386 (nwspgr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-3386)

  Source: [lmx_sparse_grid_hw.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-41) · [LMX adapter: math.lm2:4451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4451) · [sparse_grid_hw.c:3425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-3425)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_8ef60fba332a9c76).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_nwspgr_size`](../../docs/core_catalog/bindings/math.lm2#L4446)

  **Call shape [`lmx_sparse_nwspgr_size`](../../docs/core_catalog/bindings/math.lm2#L4446):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_nwspgr_size(input_rule_order input_dim input_k)
  ```

  <a id="worked-capi_40334215c1498655"></a>
  **LMX example · `lmx_sparse_nwspgr_size`**

  Compare the result of `lmx_sparse_nwspgr_size` with a threshold of 16, including the boundary.

  ```lm2
  int:
      measured := math.integrate\sparse_grid_hw\lmx_sparse_nwspgr_size(rule_order dim k)
      atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [sparse_grid_hw.c:3705 (nwspgr_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-3705)

  Source: [lmx_sparse_grid_hw.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-44) · [LMX adapter: math.lm2:4435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4435) · [sparse_grid_hw.c:3743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-3743)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_40334215c1498655).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_r8_uniform_01`](../../docs/core_catalog/bindings/math.lm2#L4478)

  **Call shape [`lmx_sparse_r8_uniform_01`](../../docs/core_catalog/bindings/math.lm2#L4478):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_r8_uniform_01(input_seed)
  ```

  **C implementation:** [sparse_grid_hw.c:3884 (r8_uniform_01)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-3884)

  Source: [lmx_sparse_grid_hw.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-46) · [LMX adapter: math.lm2:4473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4473)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_dfc10c309502fbe4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_r8cvv_offset`](../../docs/core_catalog/bindings/math.lm2#L4137)

  **Call shape [`lmx_sparse_r8cvv_offset`](../../docs/core_catalog/bindings/math.lm2#L4137):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_r8cvv_offset(input_m input_nr)
  ```

  **C implementation:** [sparse_grid_hw.c:3977 (r8cvv_offset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-3977)

  Source: [lmx_sparse_grid_hw.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-47) · [LMX adapter: math.lm2:4130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4130) · [sparse_grid_hw.c:4003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4003)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_dded2b400a27c4fb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_r8cvv_print`](../../docs/core_catalog/bindings/math.lm2#L4105)

  **Call shape [`lmx_sparse_r8cvv_print`](../../docs/core_catalog/bindings/math.lm2#L4105):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_r8cvv_print(input_mn input_a input_m input_roff input_title)
  ```

  **C implementation:** [sparse_grid_hw.c:4027 (r8cvv_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4027)

  Source: [lmx_sparse_grid_hw.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-48) · [LMX adapter: math.lm2:4093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4093) · [sparse_grid_hw.c:4055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4055)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_b7e47b9e7be4a1b6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_r8cvv_rget_new`](../../docs/core_catalog/bindings/math.lm2#L4069)

  **Call shape [`lmx_sparse_r8cvv_rget_new`](../../docs/core_catalog/bindings/math.lm2#L4069):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_r8cvv_rget_new(input_mn input_a input_m input_roff input_i)
  ```

  **C implementation:** [sparse_grid_hw.c:4103 (r8cvv_rget_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4103)

  Source: [lmx_sparse_grid_hw.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-49) · [LMX adapter: math.lm2:4056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4056) · [sparse_grid_hw.c:4131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4131)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_8d6e703a8830ddf7).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_r8cvv_rset`](../../docs/core_catalog/bindings/math.lm2#L4088)

  **Call shape [`lmx_sparse_r8cvv_rset`](../../docs/core_catalog/bindings/math.lm2#L4088):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_r8cvv_rset(input_mn input_a input_m input_roff input_i input_ai)
  ```

  **C implementation:** [sparse_grid_hw.c:4164 (r8cvv_rset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4164)

  Source: [lmx_sparse_grid_hw.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-50) · [LMX adapter: math.lm2:4074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4074) · [sparse_grid_hw.c:4192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4192)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_87e59a5c74bba415).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_r8mat_normal_01_new`](../../docs/core_catalog/bindings/math.lm2#L4385)

  **Call shape [`lmx_sparse_r8mat_normal_01_new`](../../docs/core_catalog/bindings/math.lm2#L4385):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_r8mat_normal_01_new(input_m input_n input_seed)
  ```

  **C implementation:** [sparse_grid_hw.c:4225 (r8mat_normal_01_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4225)

  Source: [lmx_sparse_grid_hw.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-51) · [LMX adapter: math.lm2:4377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4377) · [sparse_grid_hw.c:4265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4265)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_d69cc6c96f475a19).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_r8mat_transpose_print`](../../docs/core_catalog/bindings/math.lm2#L4335)

  **Call shape [`lmx_sparse_r8mat_transpose_print`](../../docs/core_catalog/bindings/math.lm2#L4335):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_r8mat_transpose_print(input_m input_n input_a input_title)
  ```

  **C implementation:** [sparse_grid_hw.c:4284 (r8mat_transpose_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4284)

  Source: [lmx_sparse_grid_hw.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-52) · [LMX adapter: math.lm2:4326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4326) · [sparse_grid_hw.c:4313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4313)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_4a168f806e29c712).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_r8mat_transpose_print_some`](../../docs/core_catalog/bindings/math.lm2#L4321)

  **Call shape [`lmx_sparse_r8mat_transpose_print_some`](../../docs/core_catalog/bindings/math.lm2#L4321):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_r8mat_transpose_print_some(input_m input_n input_a input_ilo input_jlo input_ihi input_jhi input_title)
  ```

  **C implementation:** [sparse_grid_hw.c:4324 (r8mat_transpose_print_some)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4324)

  Source: [lmx_sparse_grid_hw.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-53) · [LMX adapter: math.lm2:4307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4307) · [sparse_grid_hw.c:4354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4354)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_26cf9f010176a88f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_r8mat_uniform_01_new`](../../docs/core_catalog/bindings/math.lm2#L4392)

  **Call shape [`lmx_sparse_r8mat_uniform_01_new`](../../docs/core_catalog/bindings/math.lm2#L4392):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_r8mat_uniform_01_new(input_m input_n input_seed)
  ```

  **C implementation:** [sparse_grid_hw.c:4422 (r8mat_uniform_01_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4422)

  Source: [lmx_sparse_grid_hw.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-55) · [LMX adapter: math.lm2:4377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4377) · [sparse_grid_hw.c:4475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4475)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_79507666fe5f37b4).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_r8vec_copy`](../../docs/core_catalog/bindings/math.lm2#L3990)

  **Call shape [`lmx_sparse_r8vec_copy`](../../docs/core_catalog/bindings/math.lm2#L3990):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_r8vec_copy(input_n input_a1 input_a2)
  ```

  **C implementation:** [sparse_grid_hw.c:4513 (r8vec_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4513)

  Source: [lmx_sparse_grid_hw.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-56) · [LMX adapter: math.lm2:3983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3983) · [sparse_grid_hw.c:4541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4541)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_2d856230c5e48b71).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_r8vec_direct_product`](../../docs/core_catalog/bindings/math.lm2#L4302)

  **Call shape [`lmx_sparse_r8vec_direct_product`](../../docs/core_catalog/bindings/math.lm2#L4302):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_r8vec_direct_product(input_factor_index input_factor_order input_factor_value input_factor_num input_point_num input_x)
  ```

  **C implementation:** [sparse_grid_hw.c:4556 (r8vec_direct_product)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4556)

  Source: [lmx_sparse_grid_hw.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-57) · [LMX adapter: math.lm2:4290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4290) · [sparse_grid_hw.c:4653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4653)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_70a197e5934a0973).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_r8vec_direct_product2`](../../docs/core_catalog/bindings/math.lm2#L4286)

  **Call shape [`lmx_sparse_r8vec_direct_product2`](../../docs/core_catalog/bindings/math.lm2#L4286):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_r8vec_direct_product2(input_factor_index input_factor_order input_factor_value input_factor_num input_point_num input_w)
  ```

  **C implementation:** [sparse_grid_hw.c:4729 (r8vec_direct_product2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4729)

  Source: [lmx_sparse_grid_hw.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-59) · [LMX adapter: math.lm2:4274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4274) · [sparse_grid_hw.c:4826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4826)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_c51bfc183c00966c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_r8vec_dot_product`](../../docs/core_catalog/bindings/math.lm2#L3979)

  **Call shape [`lmx_sparse_r8vec_dot_product`](../../docs/core_catalog/bindings/math.lm2#L3979):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_r8vec_dot_product(input_n input_a1 input_a2)
  ```

  **C implementation:** [sparse_grid_hw.c:4900 (r8vec_dot_product)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4900)

  Source: [lmx_sparse_grid_hw.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-61) · [LMX adapter: math.lm2:3971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3971) · [sparse_grid_hw.c:4924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4924)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_9ac12f74d9bc8647).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_r8vec_normal_01_new`](../../docs/core_catalog/bindings/math.lm2#L4406)

  **Call shape [`lmx_sparse_r8vec_normal_01_new`](../../docs/core_catalog/bindings/math.lm2#L4406):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_r8vec_normal_01_new(input_n input_seed)
  ```

  **C implementation:** [sparse_grid_hw.c:4943 (r8vec_normal_01_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4943)

  Source: [lmx_sparse_grid_hw.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-62) · [LMX adapter: math.lm2:4397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4397) · [sparse_grid_hw.c:4983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4983)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_df9e8b5ad8dfe5d4).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_r8vec_print`](../../docs/core_catalog/bindings/math.lm2#L4118)

  **Call shape [`lmx_sparse_r8vec_print`](../../docs/core_catalog/bindings/math.lm2#L4118):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_r8vec_print(input_n input_a input_title)
  ```

  **C implementation:** [sparse_grid_hw.c:5141 (r8vec_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5141)

  Source: [lmx_sparse_grid_hw.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-63) · [LMX adapter: math.lm2:4110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4110) · [sparse_grid_hw.c:5169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5169)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_59e36911b4825f45).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_r8vec_sum`](../../docs/core_catalog/bindings/math.lm2#L3966)

  **Call shape [`lmx_sparse_r8vec_sum`](../../docs/core_catalog/bindings/math.lm2#L3966):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_r8vec_sum(input_n input_a)
  ```

  **C implementation:** [sparse_grid_hw.c:5188 (r8vec_sum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5188)

  Source: [lmx_sparse_grid_hw.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-64) · [LMX adapter: math.lm2:3959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3959) · [sparse_grid_hw.c:5216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5216)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_1e1fc2a0f21cba3a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_r8vec_transpose_print`](../../docs/core_catalog/bindings/math.lm2#L4125)

  **Call shape [`lmx_sparse_r8vec_transpose_print`](../../docs/core_catalog/bindings/math.lm2#L4125):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_r8vec_transpose_print(input_n input_a input_title)
  ```

  **C implementation:** [sparse_grid_hw.c:5236 (r8vec_transpose_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5236)

  Source: [lmx_sparse_grid_hw.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-65) · [LMX adapter: math.lm2:4110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4110) · [sparse_grid_hw.c:5275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5275)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_c275a9d34f8ccf4a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_r8vec_uniform_01_new`](../../docs/core_catalog/bindings/math.lm2#L4412)

  **Call shape [`lmx_sparse_r8vec_uniform_01_new`](../../docs/core_catalog/bindings/math.lm2#L4412):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_r8vec_uniform_01_new(input_n input_seed)
  ```

  **C implementation:** [sparse_grid_hw.c:5308 (r8vec_uniform_01_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5308)

  Source: [lmx_sparse_grid_hw.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-66) · [LMX adapter: math.lm2:4397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4397) · [sparse_grid_hw.c:5369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5369)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_b451e74d53563739).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_sort_heap_external`](../../docs/core_catalog/bindings/math.lm2#L4430)

  **Call shape [`lmx_sparse_sort_heap_external`](../../docs/core_catalog/bindings/math.lm2#L4430):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_sort_heap_external(input_n input_indx input_i input_j input_isgn)
  ```

  **C implementation:** [sparse_grid_hw.c:5597 (sort_heap_external)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5597)

  Source: [lmx_sparse_grid_hw.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-70) · [LMX adapter: math.lm2:4417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4417) · [sparse_grid_hw.c:5657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5657)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_2e76b0db8c0f4d12).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_symmetric_sparse_size`](../../docs/core_catalog/bindings/math.lm2#L4241)

  **Call shape [`lmx_sparse_symmetric_sparse_size`](../../docs/core_catalog/bindings/math.lm2#L4241):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_symmetric_sparse_size(input_nr input_dim input_nodes input_x0)
  ```

  **C implementation:** [sparse_grid_hw.c:5791 (symmetric_sparse_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5791)

  Source: [lmx_sparse_grid_hw.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-71) · [LMX adapter: math.lm2:4231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4231) · [sparse_grid_hw.c:5820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5820)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_aef59598771a4dfc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_tensor_product`](../../docs/core_catalog/bindings/math.lm2#L4186)

  **Call shape [`lmx_sparse_tensor_product`](../../docs/core_catalog/bindings/math.lm2#L4186):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_tensor_product(input_d input_order1d input_n1d input_x1d input_w1d input_n input_xnd input_wnd)
  ```

  **C implementation:** [sparse_grid_hw.c:5862 (tensor_product)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5862)

  Source: [lmx_sparse_grid_hw.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-72) · [LMX adapter: math.lm2:4170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4170) · [sparse_grid_hw.c:5903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5903)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_2e10068388e92b71).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math.integrate\lmx_sparse_tensor_product_cell`](../../docs/core_catalog/bindings/math.lm2#L4051)

  **Call shape [`lmx_sparse_tensor_product_cell`](../../docs/core_catalog/bindings/math.lm2#L4051):**

  ```lm2
  math.integrate\sparse_grid_hw\lmx_sparse_tensor_product_cell(input_nc input_xc input_wc input_dim input_nr input_roff input_np input_xp input_wp)
  ```

  **C implementation:** [sparse_grid_hw.c:5950 (tensor_product_cell)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5950)

  Source: [lmx_sparse_grid_hw.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-74) · [LMX adapter: math.lm2:4034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4034) · [sparse_grid_hw.c:5993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5993)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#method-capi_05de92f1b3ab9f8d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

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

- [`math.integrate\c99_quad_dqagi`](../../docs/core_catalog/bindings/math.lm2#L3035)

  inf=1: [bound,+infinity); inf=-1: (-infinity,bound]; inf=2: entire real line.

  **Call shape [`c99_quad_dqagi`](../../docs/core_catalog/bindings/math.lm2#L3035):**

  ```lm2
  math.integrate\cquadpack\c99_quad_dqagi(input_func input_bound input_inf input_epsabs input_epsrel input_abserr input_neval input_ier)
  ```

  **C implementation:** [quadrature_api.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fquadrature_api.c&lang=en#line-35)

  Source: [c99_quad.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Fc99_quad.h&lang=en#line-22) · [LMX adapter: math.lm2:3017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3017) · [c99_quad.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Fc99_quad.h&lang=en#line-23) · [LMX adapter: math.lm2:3017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3017)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_7b935e9c40a7af12).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)

- [`math.integrate\c99_quad_dqags`](../../docs/core_catalog/bindings/math.lm2#L2994)

  Simple callbacks matching the proposed interface; use lmx_quadpack_* when a callback needs userdata. Invalid arguments return NAN and ier=6 when supplied.

  **Call shape [`c99_quad_dqags`](../../docs/core_catalog/bindings/math.lm2#L2994):**

  ```lm2
  math.integrate\cquadpack\c99_quad_dqags(input_func input_a input_b input_epsabs input_epsrel input_abserr input_neval input_ier)
  ```

  **C implementation:** [quadrature_api.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fquadrature_api.c&lang=en#line-24)

  Source: [c99_quad.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Fc99_quad.h&lang=en#line-17) · [LMX adapter: math.lm2:2977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2977) · [c99_quad.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Fc99_quad.h&lang=en#line-20) · [LMX adapter: math.lm2:2977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2977)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_38c8a21c4af2c115).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)

- [`math.integrate\c99_quad_dqk21`](../../docs/core_catalog/bindings/math.lm2#L3012)

  CQUADPACK's native 21-point routine is named G_K21, not dqk21.

  **Call shape [`c99_quad_dqk21`](../../docs/core_catalog/bindings/math.lm2#L3012):**

  ```lm2
  math.integrate\cquadpack\c99_quad_dqk21(input_func input_a input_b input_abserr input_resabs input_resasc)
  ```

  **C implementation:** [quadrature_api.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fquadrature_api.c&lang=en#line-46)

  Source: [c99_quad.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Fc99_quad.h&lang=en#line-25) · [LMX adapter: math.lm2:2999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2999) · [c99_quad.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Fc99_quad.h&lang=en#line-26) · [LMX adapter: math.lm2:2999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2999)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_54d41e5bca757aee).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)

- [`math.integrate\c99_quad_qmc_sobol`](../../docs/core_catalog/bindings/math.lm2#L3053)

  Deterministic Sobol quadrature on [0,1]^dim; no probabilistic error estimate. This convenient wrapper intentionally limits dim to 40; native Sobol supports up to 1111. Invalid arguments/nonfinite integrand results return NAN. The first sample is the all-zero point, so endpoint singularities need care.

  **Call shape [`c99_quad_qmc_sobol`](../../docs/core_catalog/bindings/math.lm2#L3053):**

  ```lm2
  math.integrate\cquadpack\c99_quad_qmc_sobol(input_func input_dim input_num_samples input_userdata)
  ```

  <a id="worked-capi_bfe184924f58ef50"></a>
  **LMX example · `c99_quad_qmc_sobol`**

  Measure how far the result of `c99_quad_qmc_sobol` lies from `reference`.

  ```lm2
  double:
      observed := math.integrate\cquadpack\c99_quad_qmc_sobol(func dim num_samples userdata)
      difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **C implementation:** [quadrature_api.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fquadrature_api.c&lang=en#line-59)

  Source: [c99_quad.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Fc99_quad.h&lang=en#line-29) · [LMX adapter: math.lm2:3040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3040) · [c99_quad.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Fc99_quad.h&lang=en#line-34) · [LMX adapter: math.lm2:3040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3040)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_bfe184924f58ef50).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)

- [`math.integrate\lmx_quadpack_dqag`](../../docs/core_catalog/bindings/math.lm2#L3228)

  **Call shape [`lmx_quadpack_dqag`](../../docs/core_catalog/bindings/math.lm2#L3228):**

  ```lm2
  math.integrate\cquadpack\lmx_quadpack_dqag(input_f input_a input_b input_epsabs input_epsrel input_irule input_abserr input_neval input_ier input_user_data)
  ```

  **C implementation:** [dqag.c:37 (dqag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqag.c&lang=en#line-37)

  Source: [lmx_quadpack.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=en#line-45) · [LMX adapter: math.lm2:3209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3209)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_a382b3fa4037ba3e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)

- [`math.integrate\lmx_quadpack_dqage`](../../docs/core_catalog/bindings/math.lm2#L3253)

  **Call shape [`lmx_quadpack_dqage`](../../docs/core_catalog/bindings/math.lm2#L3253):**

  ```lm2
  math.integrate\cquadpack\lmx_quadpack_dqage(input_f input_a input_b input_epsabs input_epsrel input_irule input_abserr input_neval input_ier input_last input_user_data)
  ```

  **C implementation:** [dqage.c:29 (dqage)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqage.c&lang=en#line-29)

  Source: [lmx_quadpack.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=en#line-47) · [LMX adapter: math.lm2:3233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3233)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_219e355f12062827).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)

- [`math.integrate\lmx_quadpack_dqagi`](../../docs/core_catalog/bindings/math.lm2#L3627)

  **Call shape [`lmx_quadpack_dqagi`](../../docs/core_catalog/bindings/math.lm2#L3627):**

  ```lm2
  math.integrate\cquadpack\lmx_quadpack_dqagi(input_f input_bound input_inf input_epsabs input_epsrel input_abserr input_neval input_ier input_user_data)
  ```

  **C implementation:** [dqagi.c:38 (dqagi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqagi.c&lang=en#line-38)

  Source: [lmx_quadpack.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=en#line-37) · [LMX adapter: math.lm2:3608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3608)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_9389898cca6fcde1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)

  <a id="scenario-more_science_infinite_decay_integral"></a>
  **An integral over an infinite interval**

  Integrate exp(−x) from 0 to +∞. Parameter inf=1 selects the right-infinite interval; absolute and relative tolerances are both 10⁻¹⁰.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/base_cquadpack.lm2"

  InfiniteDecayIntegral:
      return: int
      run:
          double: error
          int: evaluations status
          double: integral := math.integrate\lmx_quadpack_dqagi(QuadpackNative\exponentialIntegrand() 0 1 1e-10 1e-10 @error @evaluations @status 0)
          Standard\assert(status = 0 && evaluations > 0)
          Standard\assert(math.fabs(integral - 1) < 1e-9 && error < 1e-9)
          Standard\puts("integral exp(-x) on [0,+infinity) = 1 within 1e-9")
          return: 0
  ```

  The exact answer is 1. Check result error below 10⁻⁹, estimated error below 10⁻⁹, and successful completion of the adaptive integrator.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_infinite_decay_integral.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_infinite_decay_integral.lm3&lang=en&ref=main#line-1)

- [`math.integrate\lmx_quadpack_dqagp`](../../docs/core_catalog/bindings/math.lm2#L3528)

  **Call shape [`lmx_quadpack_dqagp`](../../docs/core_catalog/bindings/math.lm2#L3528):**

  ```lm2
  math.integrate\cquadpack\lmx_quadpack_dqagp(input_f input_a input_b input_npts2 input_points input_epsabs input_epsrel input_abserr input_neval input_ier input_user_data)
  ```

  **C implementation:** [dqagp.c:35 (dqagp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqagp.c&lang=en#line-35)

  Source: [lmx_quadpack.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=en#line-41) · [LMX adapter: math.lm2:3506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3506)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_72153020ea6b03ef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)

- [`math.integrate\lmx_quadpack_dqags`](../../docs/core_catalog/bindings/math.lm2#L3318)

  **Call shape [`lmx_quadpack_dqags`](../../docs/core_catalog/bindings/math.lm2#L3318):**

  ```lm2
  math.integrate\cquadpack\lmx_quadpack_dqags(input_f input_a input_b input_epsabs input_epsrel input_abserr input_neval input_ier input_user_data)
  ```

  **C implementation:** [dqags.c:29 (dqags)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqags.c&lang=en#line-29)

  Source: [lmx_quadpack.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=en#line-39) · [LMX adapter: math.lm2:3301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3301)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_81215fa712490452).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)

- [`math.integrate\lmx_quadpack_dqawc`](../../docs/core_catalog/bindings/math.lm2#L3159)

  **Call shape [`lmx_quadpack_dqawc`](../../docs/core_catalog/bindings/math.lm2#L3159):**

  ```lm2
  math.integrate\cquadpack\lmx_quadpack_dqawc(input_f input_a input_b input_c input_epsabs input_epsrel input_abserr input_neval input_ier input_user_data)
  ```

  **C implementation:** [dqawc.c:25 (dqawc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqawc.c&lang=en#line-25)

  Source: [lmx_quadpack.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=en#line-82) · [LMX adapter: math.lm2:3141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3141)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_440b608fb8f9d7e0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)

- [`math.integrate\lmx_quadpack_dqawce`](../../docs/core_catalog/bindings/math.lm2#L3173)

  **Call shape [`lmx_quadpack_dqawce`](../../docs/core_catalog/bindings/math.lm2#L3173):**

  ```lm2
  math.integrate\cquadpack\lmx_quadpack_dqawce(input_f input_a input_b input_c input_epsabs input_epsrel input_abserr input_neval input_ier input_user_data)
  ```

  **C implementation:** [dqawce.c:25 (dqawce)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqawce.c&lang=en#line-25)

  Source: [lmx_quadpack.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=en#line-84) · [LMX adapter: math.lm2:3141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3141)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_0f4ff5e7194ca835).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)

- [`math.integrate\lmx_quadpack_dqawf`](../../docs/core_catalog/bindings/math.lm2#L3501)

  **Call shape [`lmx_quadpack_dqawf`](../../docs/core_catalog/bindings/math.lm2#L3501):**

  ```lm2
  math.integrate\cquadpack\lmx_quadpack_dqawf(input_f input_a input_omega input_integr input_epsabs input_abserr input_neval input_ier input_user_data)
  ```

  **C implementation:** [dqawf.c:26 (dqawf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqawf.c&lang=en#line-26)

  Source: [lmx_quadpack.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=en#line-66) · [LMX adapter: math.lm2:3482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3482)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_1fbd99f93a607102).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)

- [`math.integrate\lmx_quadpack_dqawfe`](../../docs/core_catalog/bindings/math.lm2#L3477)

  **Call shape [`lmx_quadpack_dqawfe`](../../docs/core_catalog/bindings/math.lm2#L3477):**

  ```lm2
  math.integrate\cquadpack\lmx_quadpack_dqawfe(input_f input_a input_omega input_integr input_epsabs input_limlst input_maxp1 input_abserr input_neval input_ier input_rslst input_erlist input_ierlst input_chebmo input_user_data)
  ```

  **C implementation:** [dqawfe.c:29 (dqawfe)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqawfe.c&lang=en#line-29)

  Source: [lmx_quadpack.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=en#line-63) · [LMX adapter: math.lm2:3448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3448)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_aafa8fef1ef45378).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)

- [`math.integrate\lmx_quadpack_dqawo`](../../docs/core_catalog/bindings/math.lm2#L3389)

  **Call shape [`lmx_quadpack_dqawo`](../../docs/core_catalog/bindings/math.lm2#L3389):**

  ```lm2
  math.integrate\cquadpack\lmx_quadpack_dqawo(input_f input_a input_b input_omega input_integr input_epsabs input_epsrel input_abserr input_neval input_ier input_user_data)
  ```

  **C implementation:** [dqawo.c:6 (dqawo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqawo.c&lang=en#line-6)

  Source: [lmx_quadpack.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=en#line-68) · [LMX adapter: math.lm2:3368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3368)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_e6e672d3c4396ba9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)

- [`math.integrate\lmx_quadpack_dqaws`](../../docs/core_catalog/bindings/math.lm2#L3280)

  **Call shape [`lmx_quadpack_dqaws`](../../docs/core_catalog/bindings/math.lm2#L3280):**

  ```lm2
  math.integrate\cquadpack\lmx_quadpack_dqaws(input_f input_a input_b input_alfa input_beta input_wgtfunc input_epsabs input_epsrel input_abserr input_neval input_ier input_user_data)
  ```

  **C implementation:** [dqaws.c:29 (dqaws)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqaws.c&lang=en#line-29)

  Source: [lmx_quadpack.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=en#line-70) · [LMX adapter: math.lm2:3258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3258)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_a4952e18580db977).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)

- [`math.integrate\lmx_quadpack_dqawse`](../../docs/core_catalog/bindings/math.lm2#L3296)

  **Call shape [`lmx_quadpack_dqawse`](../../docs/core_catalog/bindings/math.lm2#L3296):**

  ```lm2
  math.integrate\cquadpack\lmx_quadpack_dqawse(input_f input_a input_b input_alfa input_beta input_wgtfunc input_epsabs input_epsrel input_abserr input_neval input_ier input_user_data)
  ```

  **C implementation:** [dqawse.c:29 (dqawse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqawse.c&lang=en#line-29)

  Source: [lmx_quadpack.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=en#line-72) · [LMX adapter: math.lm2:3258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3258)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_b02dabc0d587e44b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)

- [`math.integrate\lmx_quadpack_dqc25c`](../../docs/core_catalog/bindings/math.lm2#L3443)

  **Call shape [`lmx_quadpack_dqc25c`](../../docs/core_catalog/bindings/math.lm2#L3443):**

  ```lm2
  math.integrate\cquadpack\lmx_quadpack_dqc25c(input_f input_a input_b input_c input_abserr input_krul input_neval input_user_data)
  ```

  **C implementation:** [dqc25c.c:23 (dqc25c)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqc25c.c&lang=en#line-23)

  Source: [lmx_quadpack.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=en#line-80) · [LMX adapter: math.lm2:3426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3426)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_cd789348e974e9da).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)

- [`math.integrate\lmx_quadpack_dqc25o`](../../docs/core_catalog/bindings/math.lm2#L3421)

  **Call shape [`lmx_quadpack_dqc25o`](../../docs/core_catalog/bindings/math.lm2#L3421):**

  ```lm2
  math.integrate\cquadpack\lmx_quadpack_dqc25o(input_f input_a input_b input_omega input_integr input_nrmom input_maxp1 input_ksave input_abserr input_neval input_resabs input_resasc input_momcom input_chebmo input_user_data)
  ```

  **C implementation:** [dqc25o.c:5 (dqc25o)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqc25o.c&lang=en#line-5)

  Source: [lmx_quadpack.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=en#line-56) · [LMX adapter: math.lm2:3394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3394)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_7aa5e37a0eea92f0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)

- [`math.integrate\lmx_quadpack_dqc25s`](../../docs/core_catalog/bindings/math.lm2#L3204)

  **Call shape [`lmx_quadpack_dqc25s`](../../docs/core_catalog/bindings/math.lm2#L3204):**

  ```lm2
  math.integrate\cquadpack\lmx_quadpack_dqc25s(input_f input_a input_b input_bl input_br input_alfa input_beta input_ri input_rj input_rg input_rh input_abserr input_resasc input_wgtfunc input_nev input_user_data)
  ```

  **C implementation:** [dqc25s.c:3 (dqc25s)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqc25s.c&lang=en#line-3)

  Source: [lmx_quadpack.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=en#line-77) · [LMX adapter: math.lm2:3178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3178)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_ac5d8c554e2f2dc9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)

- [`math.integrate\lmx_quadpack_dqcheb`](../../docs/core_catalog/bindings/math.lm2#L3712)

  **Call shape [`lmx_quadpack_dqcheb`](../../docs/core_catalog/bindings/math.lm2#L3712):**

  ```lm2
  math.integrate\cquadpack\lmx_quadpack_dqcheb(input_x input_fval input_cheb12 input_cheb24)
  ```

  **C implementation:** [dqcheb.c:3 (dqcheb)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqcheb.c&lang=en#line-3)

  Source: [lmx_quadpack.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=en#line-55) · [LMX adapter: math.lm2:3704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3704)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_cc67f6ee532b4a27).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)

- [`math.integrate\lmx_quadpack_dqext`](../../docs/core_catalog/bindings/math.lm2#L3699)

  **Call shape [`lmx_quadpack_dqext`](../../docs/core_catalog/bindings/math.lm2#L3699):**

  ```lm2
  math.integrate\cquadpack\lmx_quadpack_dqext(input_n input_epstab input_abserr input_res3la input_nres)
  ```

  **C implementation:** [dqext.c:4 (dqext)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqext.c&lang=en#line-4)

  Source: [lmx_quadpack.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=en#line-33) · [LMX adapter: math.lm2:3686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3686) · [dqext.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqext.c&lang=en#line-4)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_77bfb95c3e90f9c8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)

- [`math.integrate\lmx_quadpack_dqfour`](../../docs/core_catalog/bindings/math.lm2#L3363)

  **Call shape [`lmx_quadpack_dqfour`](../../docs/core_catalog/bindings/math.lm2#L3363):**

  ```lm2
  math.integrate\cquadpack\lmx_quadpack_dqfour(input_f input_a input_b input_omega input_integr input_epsabs input_epsrel input_icall input_maxp1 input_abserr input_neval input_ier input_momcom input_chebmo input_user_data)
  ```

  **C implementation:** [dqfour.c:33 (dqfour)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqfour.c&lang=en#line-33)

  Source: [lmx_quadpack.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=en#line-59) · [LMX adapter: math.lm2:3336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3336)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_09e8995e5e6c6360).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)

- [`math.integrate\lmx_quadpack_dqmomo`](../../docs/core_catalog/bindings/math.lm2#L3070)

  **Call shape [`lmx_quadpack_dqmomo`](../../docs/core_catalog/bindings/math.lm2#L3070):**

  ```lm2
  math.integrate\cquadpack\lmx_quadpack_dqmomo(input_alfa input_beta input_ri input_rj input_rg input_rh input_wgtfunc)
  ```

  **C implementation:** [dqmomo.c:5 (dqmomo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqmomo.c&lang=en#line-5)

  Source: [lmx_quadpack.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=en#line-75) · [LMX adapter: math.lm2:3058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3058)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_02c064fd694cb0a5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)

- [`math.integrate\lmx_quadpack_dqng`](../../docs/core_catalog/bindings/math.lm2#L3331)

  **Call shape [`lmx_quadpack_dqng`](../../docs/core_catalog/bindings/math.lm2#L3331):**

  ```lm2
  math.integrate\cquadpack\lmx_quadpack_dqng(input_f input_a input_b input_epsabs input_epsrel input_abserr input_neval input_ier input_user_data)
  ```

  **C implementation:** [dqng.c:5 (dqng)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqng.c&lang=en#line-5)

  Source: [lmx_quadpack.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=en#line-43) · [LMX adapter: math.lm2:3301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3301)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_aae7fd6985114d60).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)

- [`math.integrate\lmx_quadpack_dqsort`](../../docs/core_catalog/bindings/math.lm2#L3136)

  **Call shape [`lmx_quadpack_dqsort`](../../docs/core_catalog/bindings/math.lm2#L3136):**

  ```lm2
  math.integrate\cquadpack\lmx_quadpack_dqsort(input_limit input_last input_maxerr input_ermax input_elist input_iord input_nrmax)
  ```

  **C implementation:** [dqsort.c:5 (dqsort)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqsort.c&lang=en#line-5)

  Source: [lmx_quadpack.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=en#line-35) · [LMX adapter: math.lm2:3121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3121)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_60c93f9fa0e1d57b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)

- [`math.integrate\lmx_quadpack_dqwgtc`](../../docs/core_catalog/bindings/math.lm2#L3101)

  **LMX example:**

  ```lm2
  math.integrate\cquadpack\lmx_quadpack_dqwgtc(3.0 1.0 0.0 0.0 0.0 0)
  ```

  Expected result — `0.5`.

  **Call shape [`lmx_quadpack_dqwgtc`](../../docs/core_catalog/bindings/math.lm2#L3101):**

  ```lm2
  math.integrate\cquadpack\lmx_quadpack_dqwgtc(input_x input_c input_p2 input_p3 input_p4 input_kp)
  ```

  **C implementation:** [dqwgt.c:5 (dqwgtc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqwgt.c&lang=en#line-5)

  Source: [lmx_quadpack.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=en#line-49) · [LMX adapter: math.lm2:3090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3090)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_1ac1cfcc2ebda39f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)

- [`math.integrate\lmx_quadpack_dqwgto`](../../docs/core_catalog/bindings/math.lm2#L3116)

  **Call shape [`lmx_quadpack_dqwgto`](../../docs/core_catalog/bindings/math.lm2#L3116):**

  ```lm2
  math.integrate\cquadpack\lmx_quadpack_dqwgto(input_x input_omega input_p2 input_p3 input_p4 input_integr)
  ```

  **C implementation:** [dqwgt.c:10 (dqwgto)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqwgt.c&lang=en#line-10)

  Source: [lmx_quadpack.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=en#line-51) · [LMX adapter: math.lm2:3105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3105)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_fd00fcd6e99cabca).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)

- [`math.integrate\lmx_quadpack_dqwgts`](../../docs/core_catalog/bindings/math.lm2#L3086)

  **Call shape [`lmx_quadpack_dqwgts`](../../docs/core_catalog/bindings/math.lm2#L3086):**

  ```lm2
  math.integrate\cquadpack\lmx_quadpack_dqwgts(input_x input_a input_b input_alpha input_beta input_integr)
  ```

  **C implementation:** [dqwgt.c:21 (dqwgts)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqwgt.c&lang=en#line-21)

  Source: [lmx_quadpack.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=en#line-53) · [LMX adapter: math.lm2:3075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3075)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_33fa07ad58d3ad1a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)

<a id="example-capi_1ac1cfcc2ebda39f"></a>
### LMX example · `lmx_quadpack_dqwgtc`

Find the Cauchy weight at 3 with centre 1. The weight is the reciprocal of the difference between these values. The other parameters of the common interface are unused here.

```lm2
WeightedValue:
    return: double
    run:
        double:
            point := 3.0
            centre := 1.0
            unused2 := 0.0
            unused3 := 0.0
            unused4 := 0.0
        int: rule := 0
        double: weight := math.integrate\cquadpack\lmx_quadpack_dqwgtc(point centre unused2 unused3 unused4 rule)
        return: weight * 8.0
```

The weight is 0.5, so a value of 8 contributes 4 at this point.

[`lmx_quadpack_dqwgtc`](../../docs/core_catalog/bindings/help/base_cquadpack.md#method-capi_1ac1cfcc2ebda39f) · [Reference inputs](../../docs/core_catalog/bindings/base_cquadpack.help.lm2#L52) · [Call check](../../docs/core_catalog/bindings/base_cquadpack.help.lm2#L65)

**Practical examples**

- [An integral over an infinite interval](../../docs/core_catalog/bindings/help/base_cquadpack.md#scenario-more_science_infinite_decay_integral)

<a id="purpose-moments"></a>
## Moments, monomials and exact integrals

Exact monomial integrals and region volumes allow numerical rules to be checked against functions with known results.

| Arguments | Meaning and use |
| --- | --- |
| `expon`, `dim_num`, `n` | Coordinate exponents of the monomial and domain dimension. |
| `x`, `y`, `z`, `v`, `point_num` | Evaluation points and their count, or domain vertices. |
| `alpha`, `beta`, `r`, `r1`, `r2`, `theta1`, `theta2`, `h` | Weight and geometry parameters; sector angles are in radians. |

- [`math.integrate\lmx_stroud_c1_geg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L6153)

  **Call shape [`lmx_stroud_c1_geg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L6153):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_c1_geg_monomial_integral(input_alpha input_expon)
  ```

  **C implementation:** [stroud_rule.c:1232 (c1_geg_monomial_integral)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1232)

  Source: [lmx_stroud.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-22) · [LMX adapter: math.lm2:6146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6146) · [stroud_rule.c:1264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1264)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_d30265383ff5ca27).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_c1_jac_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L6141)

  **Call shape [`lmx_stroud_c1_jac_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L6141):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_c1_jac_monomial_integral(input_alpha input_beta input_expon)
  ```

  **C implementation:** [stroud_rule.c:1313 (c1_jac_monomial_integral)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1313)

  Source: [lmx_stroud.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-23) · [LMX adapter: math.lm2:6133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6133) · [stroud_rule.c:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1339)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_1bdab8dbd676df1f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_c1_leg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L4914)

  **Call shape [`lmx_stroud_c1_leg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L4914):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_c1_leg_monomial_integral(input_expon)
  ```

  **C implementation:** [stroud_rule.c:1395 (c1_leg_monomial_integral)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1395)

  Source: [lmx_stroud.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-24) · [LMX adapter: math.lm2:4909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4909) · [stroud_rule.c:1425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1425)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_cf09a54c2f25b567).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_ellipse_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4654)

  **Call shape [`lmx_stroud_ellipse_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4654):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_ellipse_area_2d(input_r1 input_r2)
  ```

  **C implementation:** [stroud_rule.c:6615 (ellipse_area_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6615)

  Source: [lmx_stroud.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-94) · [LMX adapter: math.lm2:4648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4648) · [stroud_rule.c:6641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6641)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_b6d5faaaa754c9b1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_ep1_glg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L6388)

  **Call shape [`lmx_stroud_ep1_glg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L6388):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_ep1_glg_monomial_integral(input_expon input_alpha)
  ```

  **C implementation:** [stroud_rule.c:11689 (ep1_glg_monomial_integral)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11689)

  Source: [lmx_stroud.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-131) · [LMX adapter: math.lm2:6381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6381) · [stroud_rule.c:11722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11722)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_832770604fa2bd8d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_ep1_lag_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L4919)

  **Call shape [`lmx_stroud_ep1_lag_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L4919):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_ep1_lag_monomial_integral(input_expon)
  ```

  **C implementation:** [stroud_rule.c:11741 (ep1_lag_monomial_integral)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11741)

  Source: [lmx_stroud.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-132) · [LMX adapter: math.lm2:4909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4909) · [stroud_rule.c:11771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11771)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_46d810aa43eb3a4b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_lens_half_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4732)

  **Call shape [`lmx_stroud_lens_half_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4732):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_lens_half_area_2d(input_r input_theta1 input_theta2)
  ```

  **C implementation:** [stroud_rule.c:16977 (lens_half_area_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-16977)

  Source: [lmx_stroud.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-170) · [LMX adapter: math.lm2:4705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4705) · [stroud_rule.c:17004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17004)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_135a24308bbb4716).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_lens_half_h_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4778)

  **Call shape [`lmx_stroud_lens_half_h_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4778):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_lens_half_h_area_2d(input_r input_h)
  ```

  <a id="worked-capi_354fd849422721c6"></a>
  **LMX example · `lmx_stroud_lens_half_h_area_2d`**

  Measure how far the result of `lmx_stroud_lens_half_h_area_2d` lies from `reference`.

  ```lm2
  double:
      observed := math.integrate\stroud_rule\lmx_stroud_lens_half_h_area_2d(r h)
      difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **C implementation:** [stroud_rule.c:17026 (lens_half_h_area_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17026)

  Source: [lmx_stroud.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-171) · [LMX adapter: math.lm2:4760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4760) · [stroud_rule.c:17059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17059)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_354fd849422721c6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_lens_half_w_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4818)

  **Call shape [`lmx_stroud_lens_half_w_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4818):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_lens_half_w_area_2d(input_r input_w)
  ```

  **C implementation:** [stroud_rule.c:17093 (lens_half_w_area_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17093)

  Source: [lmx_stroud.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-172) · [LMX adapter: math.lm2:4812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4812) · [stroud_rule.c:17124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17124)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_176d780814271bbe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_monomial_value`](../../docs/core_catalog/bindings/math.lm2#L7245)

  **Call shape [`lmx_stroud_monomial_value`](../../docs/core_catalog/bindings/math.lm2#L7245):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_monomial_value(input_dim_num input_point_num input_x input_expon)
  ```

  **C implementation:** [stroud_rule.c:17162 (monomial_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17162)

  Source: [lmx_stroud.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-173) · [LMX adapter: math.lm2:7235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7235) · [stroud_rule.c:17194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17194)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_9a3a7e6df36aa051).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_octahedron_unit_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L5118)

  **Call shape [`lmx_stroud_octahedron_unit_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L5118):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_octahedron_unit_volume_nd(input_n)
  ```

  **C implementation:** [stroud_rule.c:17324 (octahedron_unit_volume_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17324)

  Source: [lmx_stroud.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-175) · [LMX adapter: math.lm2:5103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5103) · [stroud_rule.c:17350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17350)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_8c758c9e35d8c67a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_parallelipiped_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4862)

  **Call shape [`lmx_stroud_parallelipiped_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4862):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_parallelipiped_volume_3d(input_x input_y input_z)
  ```

  **C implementation:** [stroud_rule.c:17371 (parallelipiped_volume_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17371)

  Source: [lmx_stroud.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-176) · [LMX adapter: math.lm2:4852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4852) · [stroud_rule.c:17393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17393)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_3dffc84cf54a6eda).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_parallelipiped_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6485)

  **Call shape [`lmx_stroud_parallelipiped_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6485):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_parallelipiped_volume_nd(input_n input_v)
  ```

  **C implementation:** [stroud_rule.c:17416 (parallelipiped_volume_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17416)

  Source: [lmx_stroud.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-177) · [LMX adapter: math.lm2:6478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6478) · [stroud_rule.c:17438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17438)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_e1fc1a8b15d4f862).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

<a id="purpose-utilities"></a>
## Numeric support operations

| Arguments | Meaning and use |
| --- | --- |
| `a`, `x`, `y`, `n` | Numeric arrays/vectors and their size. |
| `i`, `j`, `i1`, `i2`, `k`, `in`, `iout` | Indices, bounds or indices of elements being permuted. |
| `pivot`, `more` | Pivot permutation and iteration-continuation state. |
| `func`, `center`, `r`, `theta1` | Function callback and geometric evaluation parameters. |

- [`math.integrate\lmx_stroud_ellipse_circumference_2d`](../../docs/core_catalog/bindings/math.lm2#L4660)

  **Call shape [`lmx_stroud_ellipse_circumference_2d`](../../docs/core_catalog/bindings/math.lm2#L4660):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_ellipse_circumference_2d(input_r1 input_r2)
  ```

  **C implementation:** [stroud_rule.c:6657 (ellipse_circumference_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6657)

  Source: [lmx_stroud.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-95) · [LMX adapter: math.lm2:4648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4648) · [stroud_rule.c:6707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6707)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_1d7a5a3499cf6da3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_ellipse_eccentricity_2d`](../../docs/core_catalog/bindings/math.lm2#L4666)

  **Call shape [`lmx_stroud_ellipse_eccentricity_2d`](../../docs/core_catalog/bindings/math.lm2#L4666):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_ellipse_eccentricity_2d(input_r1 input_r2)
  ```

  **C implementation:** [stroud_rule.c:6754 (ellipse_eccentricity_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6754)

  Source: [lmx_stroud.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-96) · [LMX adapter: math.lm2:4648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4648) · [stroud_rule.c:6780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6780)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_98e3616312addd46).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_i4_factorial`](../../docs/core_catalog/bindings/math.lm2#L5093)

  **Call shape [`lmx_stroud_i4_factorial`](../../docs/core_catalog/bindings/math.lm2#L5093):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_i4_factorial(input_n)
  ```

  **C implementation:** [stroud_rule.c:13505 (i4_factorial)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13505)

  Source: [lmx_stroud.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-157) · [LMX adapter: math.lm2:4958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:13531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13531)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_55c7d37256505edc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_i4_factorial2`](../../docs/core_catalog/bindings/math.lm2#L5099)

  **Call shape [`lmx_stroud_i4_factorial2`](../../docs/core_catalog/bindings/math.lm2#L5099):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_i4_factorial2(input_n)
  ```

  **C implementation:** [stroud_rule.c:13563 (i4_factorial2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13563)

  Source: [lmx_stroud.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-158) · [LMX adapter: math.lm2:4958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:13590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13590)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_686766daeca40dcd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_i4_max`](../../docs/core_catalog/bindings/math.lm2#L4929)

  **Call shape [`lmx_stroud_i4_max`](../../docs/core_catalog/bindings/math.lm2#L4929):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_i4_max(input_i1 input_i2)
  ```

  **C implementation:** [stroud_rule.c:13619 (i4_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13619)

  Source: [lmx_stroud.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-159) · [LMX adapter: math.lm2:4923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4923) · [stroud_rule.c:13641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13641)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_ec4b8edab8b710f0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_i4_min`](../../docs/core_catalog/bindings/math.lm2#L4935)

  **Call shape [`lmx_stroud_i4_min`](../../docs/core_catalog/bindings/math.lm2#L4935):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_i4_min(input_i1 input_i2)
  ```

  **C implementation:** [stroud_rule.c:13662 (i4_min)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13662)

  Source: [lmx_stroud.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-160) · [LMX adapter: math.lm2:4923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4923) · [stroud_rule.c:13684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13684)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_6da25bda5604ac78).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_i4_power`](../../docs/core_catalog/bindings/math.lm2#L4954)

  **Call shape [`lmx_stroud_i4_power`](../../docs/core_catalog/bindings/math.lm2#L4954):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_i4_power(input_i input_j)
  ```

  **C implementation:** [stroud_rule.c:13705 (i4_power)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13705)

  Source: [lmx_stroud.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-161) · [LMX adapter: math.lm2:4948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4948) · [stroud_rule.c:13727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13727)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_79b18c5f020905a4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_i4vec_sum`](../../docs/core_catalog/bindings/math.lm2#L6932)

  **Call shape [`lmx_stroud_i4vec_sum`](../../docs/core_catalog/bindings/math.lm2#L6932):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_i4vec_sum(input_n input_a)
  ```

  **C implementation:** [stroud_rule.c:13785 (i4vec_sum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13785)

  Source: [lmx_stroud.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-162) · [LMX adapter: math.lm2:6925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6925) · [stroud_rule.c:13823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13823)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_70de51bb5a33c4ea).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_i4vec_zero`](../../docs/core_catalog/bindings/math.lm2#L6942)

  **Call shape [`lmx_stroud_i4vec_zero`](../../docs/core_catalog/bindings/math.lm2#L6942):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_i4vec_zero(input_n input_a)
  ```

  **C implementation:** [stroud_rule.c:13843 (i4vec_zero)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13843)

  Source: [lmx_stroud.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-163) · [LMX adapter: math.lm2:6936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6936) · [stroud_rule.c:13873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13873)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_dbf365fb3b64ed62).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_ksub_next2`](../../docs/core_catalog/bindings/math.lm2#L7294)

  **Call shape [`lmx_stroud_ksub_next2`](../../docs/core_catalog/bindings/math.lm2#L7294):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_ksub_next2(input_n input_k input_a input_in input_iout)
  ```

  **C implementation:** [stroud_rule.c:13886 (ksub_next2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13886)

  Source: [lmx_stroud.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-164) · [LMX adapter: math.lm2:7283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7283) · [stroud_rule.c:13938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13938)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_98eb53ce6a889d55).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_lens_half_2d`](../../docs/core_catalog/bindings/math.lm2#L7554)

  **Call shape [`lmx_stroud_lens_half_2d`](../../docs/core_catalog/bindings/math.lm2#L7554):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_lens_half_2d(input_func input_center input_r input_theta1 input_theta2 input_order)
  ```

  **C implementation:** [stroud_rule.c:16796 (lens_half_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-16796)

  Source: [lmx_stroud.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-168) · [LMX adapter: math.lm2:7538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7538) · [stroud_rule.c:16848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-16848)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_688a31987eff7ef5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_octahedron_unit_nd`](../../docs/core_catalog/bindings/math.lm2#L6199)

  **Call shape [`lmx_stroud_octahedron_unit_nd`](../../docs/core_catalog/bindings/math.lm2#L6199):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_octahedron_unit_nd(input_func input_n)
  ```

  **C implementation:** [stroud_rule.c:17234 (octahedron_unit_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17234)

  Source: [lmx_stroud.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-174) · [LMX adapter: math.lm2:6178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6178) · [stroud_rule.c:17272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17272)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_2fac9c4d461dade6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_qmdpt`](../../docs/core_catalog/bindings/math.lm2#L6365)

  **Call shape [`lmx_stroud_qmdpt`](../../docs/core_catalog/bindings/math.lm2#L6365):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_qmdpt(input_func input_n input_nsub)
  ```

  **C implementation:** [stroud_rule.c:19594 (qmdpt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19594)

  Source: [lmx_stroud.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-197) · [LMX adapter: math.lm2:6357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6357) · [stroud_rule.c:19628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19628)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_91fbaec1439513f6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_r8_asin`](../../docs/core_catalog/bindings/math.lm2#L4827)

  **Call shape [`lmx_stroud_r8_asin`](../../docs/core_catalog/bindings/math.lm2#L4827):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_r8_asin(input_s)
  ```

  **C implementation:** [stroud_rule.c:19991 (r8_asin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19991)

  Source: [lmx_stroud.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-204) · [LMX adapter: math.lm2:4822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4822) · [stroud_rule.c:20022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-20022)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_06d730f60840ade4).

  **Further reading:** [DevDocs: asin (related C operation)](https://devdocs.io/c/numeric/math/asin) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_r8_choose`](../../docs/core_catalog/bindings/math.lm2#L5149)

  **Call shape [`lmx_stroud_r8_choose`](../../docs/core_catalog/bindings/math.lm2#L5149):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_r8_choose(input_n input_k)
  ```

  **C implementation:** [stroud_rule.c:20040 (r8_choose)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-20040)

  Source: [lmx_stroud.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-205) · [LMX adapter: math.lm2:5143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5143) · [stroud_rule.c:20079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-20079)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_dafb17e3da67d36c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_r8_factorial`](../../docs/core_catalog/bindings/math.lm2#L5124)

  **Call shape [`lmx_stroud_r8_factorial`](../../docs/core_catalog/bindings/math.lm2#L5124):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_r8_factorial(input_n)
  ```

  **C implementation:** [stroud_rule.c:20117 (r8_factorial)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-20117)

  Source: [lmx_stroud.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-206) · [LMX adapter: math.lm2:5103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5103) · [stroud_rule.c:20143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-20143)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_878fdb997abdcda7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_r8_hyper_2f1`](../../docs/core_catalog/bindings/math.lm2#L4610)

  **Call shape [`lmx_stroud_r8_hyper_2f1`](../../docs/core_catalog/bindings/math.lm2#L4610):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_r8_hyper_2f1(input_a input_b input_c input_x)
  ```

  **C implementation:** [stroud_rule.c:20165 (r8_hyper_2f1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-20165)

  Source: [lmx_stroud.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-207) · [LMX adapter: math.lm2:4598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4598) · [stroud_rule.c:20213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-20213)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_df817a91b497b93a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_r8_mop`](../../docs/core_catalog/bindings/math.lm2#L4944)

  **Call shape [`lmx_stroud_r8_mop`](../../docs/core_catalog/bindings/math.lm2#L4944):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_r8_mop(input_i)
  ```

  **C implementation:** [stroud_rule.c:20622 (r8_mop)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-20622)

  Source: [lmx_stroud.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-208) · [LMX adapter: math.lm2:4939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4939) · [stroud_rule.c:20648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-20648)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_a8f58ed01db375c3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_r8_psi`](../../docs/core_catalog/bindings/math.lm2#L4836)

  **Call shape [`lmx_stroud_r8_psi`](../../docs/core_catalog/bindings/math.lm2#L4836):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_r8_psi(input_xx)
  ```

  <a id="worked-capi_594e080715f4c13e"></a>
  **LMX example · `lmx_stroud_r8_psi`**

  Compute Euler’s constant using the digamma function. Its value at 1 is the negative of this constant.

  ```lm2
  double: x := 1.0, gamma := 0.0 - math.integrate\stroud_rule\lmx_stroud_r8_psi(x)
  ```

  The result is approximately 0.577216.

  **C implementation:** [stroud_rule.c:20670 (r8_psi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-20670)

  Source: [lmx_stroud.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-209) · [LMX adapter: math.lm2:4831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4831) · [stroud_rule.c:20716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-20716)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_594e080715f4c13e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_r8_swap`](../../docs/core_catalog/bindings/math.lm2#L7990)

  **Call shape [`lmx_stroud_r8_swap`](../../docs/core_catalog/bindings/math.lm2#L7990):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_r8_swap(input_x input_y)
  ```

  **C implementation:** [stroud_rule.c:20913 (r8_swap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-20913)

  Source: [lmx_stroud.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-210) · [LMX adapter: math.lm2:7985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7985) · [stroud_rule.c:20935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-20935)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_fe1904e4d45e6e4a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_r8_swap3`](../../docs/core_catalog/bindings/math.lm2#L8000)

  **Call shape [`lmx_stroud_r8_swap3`](../../docs/core_catalog/bindings/math.lm2#L8000):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_r8_swap3(input_x input_y input_z)
  ```

  **C implementation:** [stroud_rule.c:20952 (r8_swap3)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-20952)

  Source: [lmx_stroud.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-211) · [LMX adapter: math.lm2:7994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7994) · [stroud_rule.c:20984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-20984)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_b372d6b809fb2caf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_r8_uniform_01`](../../docs/core_catalog/bindings/math.lm2#L8010)

  **Call shape [`lmx_stroud_r8_uniform_01`](../../docs/core_catalog/bindings/math.lm2#L8010):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_r8_uniform_01(input_seed)
  ```

  **C implementation:** [stroud_rule.c:21002 (r8_uniform_01)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21002)

  Source: [lmx_stroud.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-212) · [LMX adapter: math.lm2:8005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8005) · [stroud_rule.c:21047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21047)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_113be0e0bd81cd96).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_r8ge_det`](../../docs/core_catalog/bindings/math.lm2#L6602)

  **Call shape [`lmx_stroud_r8ge_det`](../../docs/core_catalog/bindings/math.lm2#L6602):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_r8ge_det(input_n input_a_lu input_pivot)
  ```

  **C implementation:** [stroud_rule.c:21075 (r8ge_det)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21075)

  Source: [lmx_stroud.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-213) · [LMX adapter: math.lm2:6593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6593) · [stroud_rule.c:21113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21113)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_78311f7283ee1eaa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_r8ge_fa`](../../docs/core_catalog/bindings/math.lm2#L6615)

  **Call shape [`lmx_stroud_r8ge_fa`](../../docs/core_catalog/bindings/math.lm2#L6615):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_r8ge_fa(input_n input_a input_pivot)
  ```

  **C implementation:** [stroud_rule.c:21140 (r8ge_fa)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21140)

  Source: [lmx_stroud.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-214) · [LMX adapter: math.lm2:6606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6606) · [stroud_rule.c:21183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21183)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_3654498da42fab71).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_r8vec_dot_product`](../../docs/core_catalog/bindings/math.lm2#L6504)

  **Call shape [`lmx_stroud_r8vec_dot_product`](../../docs/core_catalog/bindings/math.lm2#L6504):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_r8vec_dot_product(input_n input_a1 input_a2)
  ```

  **C implementation:** [stroud_rule.c:21282 (r8vec_dot_product)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21282)

  Source: [lmx_stroud.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-215) · [LMX adapter: math.lm2:6496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6496) · [stroud_rule.c:21310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21310)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_291939d55f6b2d0d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_r8vec_even_select`](../../docs/core_catalog/bindings/math.lm2#L6740)

  **Call shape [`lmx_stroud_r8vec_even_select`](../../docs/core_catalog/bindings/math.lm2#L6740):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_r8vec_even_select(input_n input_xlo input_xhi input_ival)
  ```

  **C implementation:** [stroud_rule.c:21329 (r8vec_even_select)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21329)

  Source: [lmx_stroud.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-216) · [LMX adapter: math.lm2:6729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6729) · [stroud_rule.c:21359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21359)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_a83af54682d689ff).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_r8vec_mirror_next`](../../docs/core_catalog/bindings/math.lm2#L6464)

  **Call shape [`lmx_stroud_r8vec_mirror_next`](../../docs/core_catalog/bindings/math.lm2#L6464):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_r8vec_mirror_next(input_n input_a)
  ```

  **C implementation:** [stroud_rule.c:21387 (r8vec_mirror_next)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21387)

  Source: [lmx_stroud.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-217) · [LMX adapter: math.lm2:6457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6457) · [stroud_rule.c:21465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21465)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_7385b5e6bc48357d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_r8vec_print`](../../docs/core_catalog/bindings/math.lm2#L6628)

  **Call shape [`lmx_stroud_r8vec_print`](../../docs/core_catalog/bindings/math.lm2#L6628):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_r8vec_print(input_n input_a input_title)
  ```

  **C implementation:** [stroud_rule.c:21517 (r8vec_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21517)

  Source: [lmx_stroud.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-218) · [LMX adapter: math.lm2:6620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6620) · [stroud_rule.c:21545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21545)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_03e5a330d4dbcb28).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_r8vec_zero`](../../docs/core_catalog/bindings/math.lm2#L6474)

  **Call shape [`lmx_stroud_r8vec_zero`](../../docs/core_catalog/bindings/math.lm2#L6474):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_r8vec_zero(input_n input_a)
  ```

  **C implementation:** [stroud_rule.c:21564 (r8vec_zero)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21564)

  Source: [lmx_stroud.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-219) · [LMX adapter: math.lm2:6468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6468) · [stroud_rule.c:21594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21594)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_fe3874572f45b73b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_s_len_trim`](../../docs/core_catalog/bindings/math.lm2#L7980)

  **Call shape [`lmx_stroud_s_len_trim`](../../docs/core_catalog/bindings/math.lm2#L7980):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_s_len_trim(input_s)
  ```

  **C implementation:** [stroud_rule.c:21899 (s_len_trim)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21899)

  Source: [lmx_stroud.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-227) · [LMX adapter: math.lm2:7975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7975) · [stroud_rule.c:21925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21925)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_2db24fdd5bc2ff0a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_subset_gray_next`](../../docs/core_catalog/bindings/math.lm2#L6998)

  **Call shape [`lmx_stroud_subset_gray_next`](../../docs/core_catalog/bindings/math.lm2#L6998):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_subset_gray_next(input_n input_a input_more input_ncard input_iadd)
  ```

  **C implementation:** [stroud_rule.c:26724 (subset_gray_next)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26724)

  Source: [lmx_stroud.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-279) · [LMX adapter: math.lm2:6985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6985) · [stroud_rule.c:26791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26791)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_db077263fe2bcc74).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math.integrate\lmx_stroud_vec_lex_next`](../../docs/core_catalog/bindings/math.lm2#L7278)

  **Call shape [`lmx_stroud_vec_lex_next`](../../docs/core_catalog/bindings/math.lm2#L7278):**

  ```lm2
  math.integrate\stroud_rule\lmx_stroud_vec_lex_next(input_dim_num input_base input_a input_more)
  ```

  **C implementation:** [stroud_rule.c:31383 (vec_lex_next)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-31383)

  Source: [lmx_stroud.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-337) · [LMX adapter: math.lm2:7268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7268) · [stroud_rule.c:31438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-31438)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stroud_rule.md#method-capi_c132bc5496d5f0bb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

[All operator groups](../operators.en.md)
