# Optimization and genetic algorithms

Optimization and genetic algorithms — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

An optimizer stores a current candidate and search settings. Provide an objective, perform individual steps or a complete run, then read the resulting parameters. A genetic algorithm additionally uses a population, selection and mutation.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Example](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4720) | Streaming filters, modulation, resampling and signal-processing primitives. |

<a id="purpose-optimization"></a>
## Optimization and genetic algorithms


<a id="family-dsp-search1d"></a>
### One-dimensional search

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_u`, `_userdata`, `_direction`, `_minimize` | Objective function, its data and search direction: minimum or maximum. |
| `_v0`, `_vn`, `_vp`, `_v_init`, `_step` | Initial point/bounds and one-dimensional search step. |
| `_v`, `_rank`, `_len`, `_descending` | Value array, output index ordering, element count and sort direction. |
| `_u0`, `_u1` | Objective values selected by the threshold function. |

- [`audio\dsp\optim_threshold_switch`](../../docs/core_catalog/bindings/audio.lm2#L14068)

  MODULE : optimization

  **Result:** (_u0 > _u1) if (_minimize == 1)
  (_u0 < _u1) otherwise

  **Call shape [`optim_threshold_switch`](../../docs/core_catalog/bindings/audio.lm2#L14068):**

  ```lm2
  audio\dsp\liquid_dsp\optim_threshold_switch(input__u0 input__u1 input__minimize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  optimization threshold switch

  optimization threshold switch

  </details>

  **C implementation:** [optim.common.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Foptim.common.c&lang=en#line-41)

  Source: [optim.common.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Foptim.common.c&lang=en#line-33) · [liquid.h:10103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10103) · [LMX adapter: audio.lm2:14058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14058)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f5e98ba5f6e6ed4a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10115 (liquid_dsp: optim_threshold_switch)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10115) · [LMX adapter: audio.lm2:14058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14058)

- [`audio\dsp\optim_sort`](../../docs/core_catalog/bindings/audio.lm2#L19272)

  sort candidate values by index

  **Call shape [`optim_sort`](../../docs/core_catalog/bindings/audio.lm2#L19272):**

  ```lm2
  audio\dsp\liquid_dsp\optim_sort(input__v input__rank input__len input__descending)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sort values by index

  </details>

  **C implementation:** [optim.common.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Foptim.common.c&lang=en#line-53)

  Source: [optim.common.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Foptim.common.c&lang=en#line-48) · [liquid.h:10119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10119) · [LMX adapter: audio.lm2:19261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19261)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ef1decf81b95cb33).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10124 (liquid_dsp: optim_sort)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10124) · [LMX adapter: audio.lm2:19261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19261)

- [`audio\dsp\qs1dsearch_copy`](../../docs/core_catalog/bindings/audio.lm2#L28351)

  **Call shape [`qs1dsearch_copy`](../../docs/core_catalog/bindings/audio.lm2#L28351):**

  ```lm2
  audio\dsp\liquid_dsp\qs1dsearch_copy(input__q)
  ```

  **C implementation:** [qs1dsearch.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=en#line-62)

  Source: [liquid.h:10223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10223) · [LMX adapter: audio.lm2:28346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28346)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c249b688db89f04c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10223 (liquid_dsp: qs1dsearch_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10223) · [LMX adapter: audio.lm2:28346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28346)

- [`audio\dsp\qs1dsearch_create`](../../docs/core_catalog/bindings/audio.lm2#L16658)

  create quasi-newton method search object

  **Call shape [`qs1dsearch_create`](../../docs/core_catalog/bindings/audio.lm2#L16658):**

  ```lm2
  audio\dsp\liquid_dsp\qs1dsearch_create(input__u input__userdata input__direction)
  ```

  **C implementation:** [qs1dsearch.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=en#line-43)

  Source: [qs1dsearch.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=en#line-42) · [liquid.h:10218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10218) · [LMX adapter: audio.lm2:16647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16647)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4fe267c3f3eb04ec).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10218 (liquid_dsp: qs1dsearch_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10218) · [LMX adapter: audio.lm2:16647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16647)

- [`audio\dsp\qs1dsearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28374)

  **Call shape [`qs1dsearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28374):**

  ```lm2
  audio\dsp\liquid_dsp\qs1dsearch_destroy(input__q)
  ```

  **C implementation:** [qs1dsearch.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=en#line-68)

  Source: [liquid.h:10222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10222) · [LMX adapter: audio.lm2:28369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28369)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b75fc930a7858480).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10222 (liquid_dsp: qs1dsearch_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10222) · [LMX adapter: audio.lm2:28369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28369)

- [`audio\dsp\qs1dsearch_execute`](../../docs/core_catalog/bindings/audio.lm2#L28379)

  **Call shape [`qs1dsearch_execute`](../../docs/core_catalog/bindings/audio.lm2#L28379):**

  ```lm2
  audio\dsp\liquid_dsp\qs1dsearch_execute(input__q)
  ```

  **C implementation:** [qs1dsearch.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=en#line-240)

  Source: [liquid.h:10230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10230) · [LMX adapter: audio.lm2:28369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28369)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_36d8471482c332e2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10230 (liquid_dsp: qs1dsearch_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10230) · [LMX adapter: audio.lm2:28369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28369)

- [`audio\dsp\qs1dsearch_get_num_steps`](../../docs/core_catalog/bindings/audio.lm2#L28403)

  **Call shape [`qs1dsearch_get_num_steps`](../../docs/core_catalog/bindings/audio.lm2#L28403):**

  ```lm2
  audio\dsp\liquid_dsp\qs1dsearch_get_num_steps(input__q)
  ```

  <a id="worked-capi_ce2b1f1072463abb"></a>
  **LMX example · `qs1dsearch_get_num_steps`**

  Compare the result of `qs1dsearch_get_num_steps` with a threshold of 16, including the boundary.

  ```lm2
  measured :uint audio\dsp\liquid_dsp\qs1dsearch_get_num_steps(_q)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [qs1dsearch.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=en#line-245)

  Source: [liquid.h:10231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10231) · [LMX adapter: audio.lm2:28398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28398)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ce2b1f1072463abb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10231 (liquid_dsp: qs1dsearch_get_num_steps)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10231) · [LMX adapter: audio.lm2:28398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28398)

- [`audio\dsp\qs1dsearch_get_opt_u`](../../docs/core_catalog/bindings/audio.lm2#L28360)

  **Call shape [`qs1dsearch_get_opt_u`](../../docs/core_catalog/bindings/audio.lm2#L28360):**

  ```lm2
  audio\dsp\liquid_dsp\qs1dsearch_get_opt_u(input__q)
  ```

  **C implementation:** [qs1dsearch.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=en#line-255)

  Source: [liquid.h:10233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10233) · [LMX adapter: audio.lm2:28355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28355)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e6ea4fdc0dfed443).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10233 (liquid_dsp: qs1dsearch_get_opt_u)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10233) · [LMX adapter: audio.lm2:28355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28355)

- [`audio\dsp\qs1dsearch_get_opt_v`](../../docs/core_catalog/bindings/audio.lm2#L28365)

  **Call shape [`qs1dsearch_get_opt_v`](../../docs/core_catalog/bindings/audio.lm2#L28365):**

  ```lm2
  audio\dsp\liquid_dsp\qs1dsearch_get_opt_v(input__q)
  ```

  **C implementation:** [qs1dsearch.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=en#line-250)

  Source: [liquid.h:10232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10232) · [LMX adapter: audio.lm2:28355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28355)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5bea141e2ee8acb4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10232 (liquid_dsp: qs1dsearch_get_opt_v)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10232) · [LMX adapter: audio.lm2:28355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28355)

- [`audio\dsp\qs1dsearch_init`](../../docs/core_catalog/bindings/audio.lm2#L18207)

  perform initial search

  **Call shape [`qs1dsearch_init`](../../docs/core_catalog/bindings/audio.lm2#L18207):**

  ```lm2
  audio\dsp\liquid_dsp\qs1dsearch_init(input__q input__v0)
  ```

  **C implementation:** [qs1dsearch.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=en#line-97)

  Source: [qs1dsearch.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=en#line-96) · [liquid.h:10226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10226) · [LMX adapter: audio.lm2:18199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18199)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7a61d5e36111e1d2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10226 (liquid_dsp: qs1dsearch_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10226) · [LMX adapter: audio.lm2:18199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18199)

- [`audio\dsp\qs1dsearch_init_bounds`](../../docs/core_catalog/bindings/audio.lm2#L18233)

  **Call shape [`qs1dsearch_init_bounds`](../../docs/core_catalog/bindings/audio.lm2#L18233):**

  ```lm2
  audio\dsp\liquid_dsp\qs1dsearch_init_bounds(input__q input__vn input__vp)
  ```

  **C implementation:** [qs1dsearch.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=en#line-174)

  Source: [liquid.h:10228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10228) · [LMX adapter: audio.lm2:18225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18225)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_094aa5efabebdfbc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10228 (liquid_dsp: qs1dsearch_init_bounds)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10228) · [LMX adapter: audio.lm2:18225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18225)

- [`audio\dsp\qs1dsearch_init_direction`](../../docs/core_catalog/bindings/audio.lm2#L18221)

  perform initial search along a particular direction

  **Call shape [`qs1dsearch_init_direction`](../../docs/core_catalog/bindings/audio.lm2#L18221):**

  ```lm2
  audio\dsp\liquid_dsp\qs1dsearch_init_direction(input__q input__v_init input__step)
  ```

  **C implementation:** [qs1dsearch.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=en#line-127)

  Source: [qs1dsearch.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=en#line-126) · [liquid.h:10227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10227) · [LMX adapter: audio.lm2:18212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18212)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_25b1e0b8637cb419).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10227 (liquid_dsp: qs1dsearch_init_direction)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10227) · [LMX adapter: audio.lm2:18212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18212)

- [`audio\dsp\qs1dsearch_print`](../../docs/core_catalog/bindings/audio.lm2#L28384)

  **Call shape [`qs1dsearch_print`](../../docs/core_catalog/bindings/audio.lm2#L28384):**

  ```lm2
  audio\dsp\liquid_dsp\qs1dsearch_print(input__q)
  ```

  **C implementation:** [qs1dsearch.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=en#line-77)

  Source: [liquid.h:10224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10224) · [LMX adapter: audio.lm2:28369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28369)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e65dc547f272989b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10224 (liquid_dsp: qs1dsearch_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10224) · [LMX adapter: audio.lm2:28369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28369)

- [`audio\dsp\qs1dsearch_reset`](../../docs/core_catalog/bindings/audio.lm2#L28389)

  **Call shape [`qs1dsearch_reset`](../../docs/core_catalog/bindings/audio.lm2#L28389):**

  ```lm2
  audio\dsp\liquid_dsp\qs1dsearch_reset(input__q)
  ```

  **C implementation:** [qs1dsearch.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=en#line-84)

  Source: [liquid.h:10225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10225) · [LMX adapter: audio.lm2:28369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28369)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d82b41198ef98a33).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10225 (liquid_dsp: qs1dsearch_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10225) · [LMX adapter: audio.lm2:28369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28369)

- [`audio\dsp\qs1dsearch_step`](../../docs/core_catalog/bindings/audio.lm2#L28394)

  **Call shape [`qs1dsearch_step`](../../docs/core_catalog/bindings/audio.lm2#L28394):**

  ```lm2
  audio\dsp\liquid_dsp\qs1dsearch_step(input__q)
  ```

  **C implementation:** [qs1dsearch.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=en#line-194)

  Source: [liquid.h:10229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10229) · [LMX adapter: audio.lm2:28369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28369)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4d87f2665c3ca8da).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10229 (liquid_dsp: qs1dsearch_step)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10229) · [LMX adapter: audio.lm2:28369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28369)

<a id="family-dsp-genetic"></a>
### Genetic search

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_c`, `_parent`, `_child`, `_p1`, `_p2` | Chromosome and parents/result for copying, crossover or mutation. |
| `_bits_per_trait`, `_num_traits`, `_index`, `_v` | Bits per trait, trait count, trait index and value to assign. |
| `_utility`, `_userdata`, `_minmax` | Fitness function, user data and minimum/maximum selection. |
| `_population_size`, `_mutation_rate` | Population size and mutation probability. |
| `_max_iterations`, `_target_utility`, `_utility_opt` | Iteration limit, target fitness and destination for achieved fitness. |

- [`audio\dsp\chromosome_copy`](../../docs/core_catalog/bindings/audio.lm2#L5825)

  copy existing chromosomes' internal traits (all other internal parameters must be equal)

  **Call shape [`chromosome_copy`](../../docs/core_catalog/bindings/audio.lm2#L5825):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_copy(input__parent input__child)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  copy chromosome

  </details>

  **C implementation:** [gasearch.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-176)

  Source: [gasearch.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-175) · [liquid.h:10287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10287) · [LMX adapter: audio.lm2:5818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5818)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d18214b273954ff5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10289 (liquid_dsp: chromosome_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10289) · [LMX adapter: audio.lm2:5818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5818)

- [`audio\dsp\chromosome_create`](../../docs/core_catalog/bindings/audio.lm2#L22111)

  create a chromosome object, variable bits/trait

  **Call shape [`chromosome_create`](../../docs/core_catalog/bindings/audio.lm2#L22111):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_create(input__bits_per_trait input__num_traits)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  create chromosome with varying bits/trait

  </details>

  **C implementation:** [gasearch.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-101)

  Source: [gasearch.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-98) · [liquid.h:10276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10276) · [LMX adapter: audio.lm2:22103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22103)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0115a0f832a3024b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10277 (liquid_dsp: chromosome_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10277) · [LMX adapter: audio.lm2:22103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22103)

- [`audio\dsp\chromosome_create_basic`](../../docs/core_catalog/bindings/audio.lm2#L31153)

  create a chromosome object, all traits same resolution

  **Call shape [`chromosome_create_basic`](../../docs/core_catalog/bindings/audio.lm2#L31153):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_create_basic(input__num_traits input__bits_per_trait)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  create basic chromosome

  </details>

  **C implementation:** [gasearch.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-139)

  Source: [gasearch.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-136) · [liquid.h:10280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10280) · [LMX adapter: audio.lm2:31146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31146)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_98d48f5d0a736501).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10281 (liquid_dsp: chromosome_create_basic)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10281) · [LMX adapter: audio.lm2:31146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31146)

- [`audio\dsp\chromosome_create_clone`](../../docs/core_catalog/bindings/audio.lm2#L5814)

  create a chromosome object, cloning a parent

  **Call shape [`chromosome_create_clone`](../../docs/core_catalog/bindings/audio.lm2#L5814):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_create_clone(input__parent)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  create chromosome cloning a parent

  </details>

  **C implementation:** [gasearch.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-163)

  Source: [gasearch.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-162) · [liquid.h:10284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10284) · [LMX adapter: audio.lm2:5808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5808)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5a3d0ddd27d1e63d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10285 (liquid_dsp: chromosome_create_clone)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10285) · [LMX adapter: audio.lm2:5808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5808)

- [`audio\dsp\chromosome_crossover`](../../docs/core_catalog/bindings/audio.lm2#L10728)

  Resulting chromosome _c is a crossover of parents _p1 and _p2 at _threshold

  **Call shape [`chromosome_crossover`](../../docs/core_catalog/bindings/audio.lm2#L10728):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_crossover(input__p1 input__p2 input__c input__threshold)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  crossover parent chromosomes and store in child
  _q          :   child chromosome

  </details>

  **C implementation:** [gasearch.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-302)

  Source: [gasearch.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-297) · [liquid.h:10316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10316) · [LMX adapter: audio.lm2:10718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10718)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fe6de6a38f0e5944).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10317 (liquid_dsp: chromosome_crossover)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10317) · [LMX adapter: audio.lm2:10718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10718)

- [`audio\dsp\chromosome_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5770)

  Destroy a chromosome object

  **Call shape [`chromosome_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5770):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_destroy(input__c)
  ```

  **C implementation:** [gasearch.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-186)

  Source: [liquid.h:10291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10291) · [LMX adapter: audio.lm2:5764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5764) · [liquid.h:10292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10292) · [LMX adapter: audio.lm2:5764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5764)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f5414c3cf3088d77).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10292 (liquid_dsp: chromosome_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10292) · [LMX adapter: audio.lm2:5764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5764)

- [`audio\dsp\chromosome_get_num_traits`](../../docs/core_catalog/bindings/audio.lm2#L5804)

  get number of traits in chromosome

  **Call shape [`chromosome_get_num_traits`](../../docs/core_catalog/bindings/audio.lm2#L5804):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_get_num_traits(input__c)
  ```

  <a id="worked-capi_35cf56ece392f5a1"></a>
  **LMX example · `chromosome_get_num_traits`**

  Compare the result of `chromosome_get_num_traits` with a threshold of 16, including the boundary.

  ```lm2
  measured :uint audio\dsp\liquid_dsp\chromosome_get_num_traits(_c)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [gasearch.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-195)

  Source: [liquid.h:10294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10294) · [LMX adapter: audio.lm2:5798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5798) · [liquid.h:10295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10295) · [LMX adapter: audio.lm2:5798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5798)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_35cf56ece392f5a1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10295 (liquid_dsp: chromosome_get_num_traits)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10295) · [LMX adapter: audio.lm2:5798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5798)

- [`audio\dsp\chromosome_init`](../../docs/core_catalog/bindings/audio.lm2#L10754)

  initialize chromosome on integer values

  **Call shape [`chromosome_init`](../../docs/core_catalog/bindings/audio.lm2#L10754):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_init(input__c input__v)
  ```

  **C implementation:** [gasearch.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-238)

  Source: [gasearch.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-237) · [liquid.h:10306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10306) · [LMX adapter: audio.lm2:10746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10746)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cfbc6a9a220c8a4c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10307 (liquid_dsp: chromosome_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10307) · [LMX adapter: audio.lm2:10746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10746)

- [`audio\dsp\chromosome_init_random`](../../docs/core_catalog/bindings/audio.lm2#L5776)

  Initializes chromosome to random value

  **Call shape [`chromosome_init_random`](../../docs/core_catalog/bindings/audio.lm2#L5776):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_init_random(input__c)
  ```

  **C implementation:** [gasearch.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-356)

  Source: [liquid.h:10322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10322) · [LMX adapter: audio.lm2:5764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5764) · [liquid.h:10323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10323) · [LMX adapter: audio.lm2:5764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5764)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_76b6164353499601).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10323 (liquid_dsp: chromosome_init_random)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10323) · [LMX adapter: audio.lm2:5764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5764)

- [`audio\dsp\chromosome_initf`](../../docs/core_catalog/bindings/audio.lm2#L10741)

  initialize chromosome on floating-point values

  **Call shape [`chromosome_initf`](../../docs/core_catalog/bindings/audio.lm2#L10741):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_initf(input__c input__v)
  ```

  **C implementation:** [gasearch.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-253)

  Source: [gasearch.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-252) · [liquid.h:10310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10310) · [LMX adapter: audio.lm2:10733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10733)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5d326d6322b3a846).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10311 (liquid_dsp: chromosome_initf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10311) · [LMX adapter: audio.lm2:10733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10733)

- [`audio\dsp\chromosome_mutate`](../../docs/core_catalog/bindings/audio.lm2#L10780)

  Mutates chromosome _c at _index

  **Call shape [`chromosome_mutate`](../../docs/core_catalog/bindings/audio.lm2#L10780):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_mutate(input__c input__index)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mutate bit at _index

  </details>

  **C implementation:** [gasearch.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-271)

  Source: [gasearch.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-270) · [liquid.h:10313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10313) · [LMX adapter: audio.lm2:10771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10771)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a5f3b1f272915e83).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10314 (liquid_dsp: chromosome_mutate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10314) · [LMX adapter: audio.lm2:10771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10771)

- [`audio\dsp\chromosome_print`](../../docs/core_catalog/bindings/audio.lm2#L5782)

  Print chromosome values to screen (binary representation)

  **Call shape [`chromosome_print`](../../docs/core_catalog/bindings/audio.lm2#L5782):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_print(input__c)
  ```

  **C implementation:** [gasearch.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-200)

  Source: [liquid.h:10297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10297) · [LMX adapter: audio.lm2:5764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5764) · [liquid.h:10298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10298) · [LMX adapter: audio.lm2:5764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5764)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e7941fccf7b6cd9e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10298 (liquid_dsp: chromosome_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10298) · [LMX adapter: audio.lm2:5764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5764)

- [`audio\dsp\chromosome_printf`](../../docs/core_catalog/bindings/audio.lm2#L5788)

  Print chromosome values to screen (floating-point representation)

  **Call shape [`chromosome_printf`](../../docs/core_catalog/bindings/audio.lm2#L5788):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_printf(input__c)
  ```

  **C implementation:** [gasearch.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-218)

  Source: [liquid.h:10300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10300) · [LMX adapter: audio.lm2:5764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5764) · [liquid.h:10301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10301) · [LMX adapter: audio.lm2:5764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5764)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_308f5d3e6855fa8a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10301 (liquid_dsp: chromosome_printf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10301) · [LMX adapter: audio.lm2:5764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5764)

- [`audio\dsp\chromosome_reset`](../../docs/core_catalog/bindings/audio.lm2#L5794)

  clear chromosome (set traits to zero)

  **Call shape [`chromosome_reset`](../../docs/core_catalog/bindings/audio.lm2#L5794):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_reset(input__c)
  ```

  **C implementation:** [gasearch.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-229)

  Source: [gasearch.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-228) · [liquid.h:10303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10303) · [LMX adapter: audio.lm2:5764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5764)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6b834b56fad854e0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10304 (liquid_dsp: chromosome_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10304) · [LMX adapter: audio.lm2:5764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5764)

- [`audio\dsp\chromosome_value`](../../docs/core_catalog/bindings/audio.lm2#L10792)

  Returns integer representation of chromosome

  **Call shape [`chromosome_value`](../../docs/core_catalog/bindings/audio.lm2#L10792):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_value(input__c input__index)
  ```

  **C implementation:** [gasearch.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-374)

  Source: [liquid.h:10325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10325) · [LMX adapter: audio.lm2:10784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10784) · [liquid.h:10326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10326) · [LMX adapter: audio.lm2:10784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10784)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_01c1c0dfb9fba0ad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10326 (liquid_dsp: chromosome_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10326) · [LMX adapter: audio.lm2:10784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10784)

- [`audio\dsp\chromosome_valuef`](../../docs/core_catalog/bindings/audio.lm2#L10767)

  Returns floating-point representation of chromosome

  **Call shape [`chromosome_valuef`](../../docs/core_catalog/bindings/audio.lm2#L10767):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_valuef(input__c input__index)
  ```

  **C implementation:** [gasearch.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-364)

  Source: [liquid.h:10329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10329) · [LMX adapter: audio.lm2:10759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10759) · [liquid.h:10330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10330) · [LMX adapter: audio.lm2:10759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10759)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fa01661c00d7d056).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10330 (liquid_dsp: chromosome_valuef)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10330) · [LMX adapter: audio.lm2:10759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10759)

- [`audio\dsp\gasearch_create`](../../docs/core_catalog/bindings/audio.lm2#L14622)

  Create a simple gasearch object; parameters are specified internally _utility : chromosome fitness utility function

  **Call shape [`gasearch_create`](../../docs/core_catalog/bindings/audio.lm2#L14622):**

  ```lm2
  audio\dsp\liquid_dsp\gasearch_create(input__u input__userdata input__parent input__minmax)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create a simple gasearch object; parameters are specified internally
  _utility            :   chromosome fitness utility function

  </details>

  **C implementation:** [gasearch.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-390)

  Source: [gasearch.c:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-385) · [liquid.h:10339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10339) · [LMX adapter: audio.lm2:14609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14609)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_29352d152dae95f3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10344 (liquid_dsp: gasearch_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10344) · [LMX adapter: audio.lm2:14609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14609)

- [`audio\dsp\gasearch_create_advanced`](../../docs/core_catalog/bindings/audio.lm2#L14643)

  Create a gasearch object, specifying search parameters

  **Call shape [`gasearch_create_advanced`](../../docs/core_catalog/bindings/audio.lm2#L14643):**

  ```lm2
  audio\dsp\liquid_dsp\gasearch_create_advanced(input__utility input__userdata input__parent input__minmax input__population_size input__mutation_rate)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create a gasearch object, specifying search parameters

  </details>

  **C implementation:** [gasearch.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-405)

  Source: [gasearch.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-398) · [liquid.h:10349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10349) · [LMX adapter: audio.lm2:14627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14627)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e35bd3226ebf1881).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10356 (liquid_dsp: gasearch_create_advanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10356) · [LMX adapter: audio.lm2:14627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14627)

- [`audio\dsp\gasearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8788)

  Destroy a gasearch object

  **Call shape [`gasearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8788):**

  ```lm2
  audio\dsp\liquid_dsp\gasearch_destroy(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  destroy a gasearch object

  </details>

  **C implementation:** [gasearch.c:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-472)

  Source: [gasearch.c:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-471) · [liquid.h:10364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10364) · [LMX adapter: audio.lm2:8782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8782)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_765cb2bf46b05db5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10365 (liquid_dsp: gasearch_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10365) · [LMX adapter: audio.lm2:8782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8782)

- [`audio\dsp\gasearch_evolve`](../../docs/core_catalog/bindings/audio.lm2#L8794)

  Iterate over one evolution of the search algorithm

  **Call shape [`gasearch_evolve`](../../docs/core_catalog/bindings/audio.lm2#L8794):**

  ```lm2
  audio\dsp\liquid_dsp\gasearch_evolve(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  iterate over one evolution of the search algorithm

  </details>

  **C implementation:** [gasearch.c:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-575)

  Source: [gasearch.c:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-574) · [liquid.h:10390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10390) · [LMX adapter: audio.lm2:8782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8782)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9ef1287f6804543f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10391 (liquid_dsp: gasearch_evolve)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10391) · [LMX adapter: audio.lm2:8782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8782)

- [`audio\dsp\gasearch_getopt`](../../docs/core_catalog/bindings/audio.lm2#L14562)

  Get optimal chromosome

  **Call shape [`gasearch_getopt`](../../docs/core_catalog/bindings/audio.lm2#L14562):**

  ```lm2
  audio\dsp\liquid_dsp\gasearch_getopt(input__q input__c input__utility_opt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  get optimal chromosome
  _g              :   ga search object

  </details>

  **C implementation:** [gasearch.c:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-614)

  Source: [gasearch.c:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-610) · [liquid.h:10393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10393) · [LMX adapter: audio.lm2:14552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14552)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d06a34aa2f482fe2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10397 (liquid_dsp: gasearch_getopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10397) · [LMX adapter: audio.lm2:14552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14552)

- [`audio\dsp\gasearch_print`](../../docs/core_catalog/bindings/audio.lm2#L8800)

  Print search parameter internals

  **Call shape [`gasearch_print`](../../docs/core_catalog/bindings/audio.lm2#L8800):**

  ```lm2
  audio\dsp\liquid_dsp\gasearch_print(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  print search parameter internals

  </details>

  **C implementation:** [gasearch.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-488)

  Source: [gasearch.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-487) · [liquid.h:10367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10367) · [LMX adapter: audio.lm2:8782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8782)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9bf159d9bad7157e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10368 (liquid_dsp: gasearch_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10368) · [LMX adapter: audio.lm2:8782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8782)

- [`audio\dsp\gasearch_run`](../../docs/core_catalog/bindings/audio.lm2#L14590)

  Execute the search for a maximum number of iterations or target utility

  **Call shape [`gasearch_run`](../../docs/core_catalog/bindings/audio.lm2#L14590):**

  ```lm2
  audio\dsp\liquid_dsp\gasearch_run(input__q input__max_iterations input__target_utility)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Execute the search
  _g              :   ga search object
  _tarutility :   target utility

  </details>

  **C implementation:** [gasearch.c:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-558)

  Source: [gasearch.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-554) · [liquid.h:10382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10382) · [LMX adapter: audio.lm2:14580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14580)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2ebd265335e861eb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10386 (liquid_dsp: gasearch_run)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10386) · [LMX adapter: audio.lm2:14580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14580)

- [`audio\dsp\gasearch_set_mutation_rate`](../../docs/core_catalog/bindings/audio.lm2#L14575)

  Set mutation rate for gasearch object

  **Call shape [`gasearch_set_mutation_rate`](../../docs/core_catalog/bindings/audio.lm2#L14575):**

  ```lm2
  audio\dsp\liquid_dsp\gasearch_set_mutation_rate(input__q input__mutation_rate)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  set mutation rate

  </details>

  **C implementation:** [gasearch.c:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-544)

  Source: [gasearch.c:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-543) · [liquid.h:10370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10370) · [LMX adapter: audio.lm2:14567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14567)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_13e6698285f35f65).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10371 (liquid_dsp: gasearch_set_mutation_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10371) · [LMX adapter: audio.lm2:14567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14567)

- [`audio\dsp\gasearch_set_population_size`](../../docs/core_catalog/bindings/audio.lm2#L14604)

  Set population/selection size

  **Call shape [`gasearch_set_population_size`](../../docs/core_catalog/bindings/audio.lm2#L14604):**

  ```lm2
  audio\dsp\liquid_dsp\gasearch_set_population_size(input__q input__population_size input__selection_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  set population/selection size

  </details>

  **C implementation:** [gasearch.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-504)

  Source: [gasearch.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-500) · [liquid.h:10374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10374) · [LMX adapter: audio.lm2:14595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14595)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_027dacff78d49925).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10378 (liquid_dsp: gasearch_set_population_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10378) · [LMX adapter: audio.lm2:14595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14595)

<a id="family-dsp-gradient"></a>
### Gradient-based search

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_v`, `_num_parameters` | Mutable search-parameter vector and its length. |
| `_u`, `_utility`, `_userdata`, `_direction` | Objective function, its data and search direction. |
| `_g` | Computed gradient vector. |
| `_max_iterations`, `_target_utility` | Stopping criteria: iteration count and target objective. |

- [`audio\dsp\gradsearch_create`](../../docs/core_catalog/bindings/audio.lm2#L18373)

  Create a gradient search object _u : utility function pointer

  **Call shape [`gradsearch_create`](../../docs/core_catalog/bindings/audio.lm2#L18373):**

  ```lm2
  audio\dsp\liquid_dsp\gradsearch_create(input__userdata input__v input__num_parameters input__utility input__direction)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  create a gradient search object
  _u                 :   utility function pointer

  </details>

  **C implementation:** [gradsearch.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgradsearch.c&lang=en#line-98)

  Source: [gradsearch.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgradsearch.c&lang=en#line-92) · [liquid.h:10177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10177) · [LMX adapter: audio.lm2:18358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18358)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_718f0315d49916a6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10183 (liquid_dsp: gradsearch_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10183) · [LMX adapter: audio.lm2:18358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18358)

- [`audio\dsp\gradsearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8981)

  Destroy a gradsearch object

  **Call shape [`gradsearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8981):**

  ```lm2
  audio\dsp\liquid_dsp\gradsearch_destroy(input__q)
  ```

  **C implementation:** [gradsearch.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgradsearch.c&lang=en#line-126)

  Source: [liquid.h:10189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10189) · [LMX adapter: audio.lm2:8976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8976) · [liquid.h:10190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10190) · [LMX adapter: audio.lm2:8976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8976)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d48ab9b984391b79).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10190 (liquid_dsp: gradsearch_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10190) · [LMX adapter: audio.lm2:8976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8976)

- [`audio\dsp\gradsearch_execute`](../../docs/core_catalog/bindings/audio.lm2#L14813)

  Execute the search for multiple iterations until stopping criteria are met

  **Call shape [`gradsearch_execute`](../../docs/core_catalog/bindings/audio.lm2#L14813):**

  ```lm2
  audio\dsp\liquid_dsp\gradsearch_execute(input__q input__max_iterations input__target_utility)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  batch execution of gradient search : run many steps and stop
  when criteria are met

  </details>

  **C implementation:** [gradsearch.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgradsearch.c&lang=en#line-218)

  Source: [gradsearch.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgradsearch.c&lang=en#line-216) · [liquid.h:10198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10198) · [LMX adapter: audio.lm2:14803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14803)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0353b1db4778515c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10202 (liquid_dsp: gradsearch_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10202) · [LMX adapter: audio.lm2:14803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14803)

- [`audio\dsp\gradsearch_print`](../../docs/core_catalog/bindings/audio.lm2#L8987)

  Prints current status of search

  **Call shape [`gradsearch_print`](../../docs/core_catalog/bindings/audio.lm2#L8987):**

  ```lm2
  audio\dsp\liquid_dsp\gradsearch_print(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  print status

  </details>

  **C implementation:** [gradsearch.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgradsearch.c&lang=en#line-136)

  Source: [gradsearch.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgradsearch.c&lang=en#line-135) · [liquid.h:10192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10192) · [LMX adapter: audio.lm2:8976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8976)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f653b3474fc45b69).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10193 (liquid_dsp: gradsearch_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10193) · [LMX adapter: audio.lm2:8976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8976)

- [`audio\dsp\gradsearch_step`](../../docs/core_catalog/bindings/audio.lm2#L8972)

  Iterate one single step, returning the current utility

  **Call shape [`gradsearch_step`](../../docs/core_catalog/bindings/audio.lm2#L8972):**

  ```lm2
  audio\dsp\liquid_dsp\gradsearch_step(input__q)
  ```

  **C implementation:** [gradsearch.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgradsearch.c&lang=en#line-163)

  Source: [liquid.h:10195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10195) · [LMX adapter: audio.lm2:8966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8966) · [liquid.h:10196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10196) · [LMX adapter: audio.lm2:8966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8966)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0ea29c50e10756b2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10196 (liquid_dsp: gradsearch_step)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10196) · [LMX adapter: audio.lm2:8966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8966)

- [`audio\dsp\qnsearch_create`](../../docs/core_catalog/bindings/audio.lm2#L18354)

  Create a simple qnsearch object; parameters are specified internally _get_utility : utility function pointer

  **Call shape [`qnsearch_create`](../../docs/core_catalog/bindings/audio.lm2#L18354):**

  ```lm2
  audio\dsp\liquid_dsp\qnsearch_create(input__userdata input__v input__num_parameters input__u input__direction)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  create quasi-newton method search object

  </details>

  **C implementation:** [qnsearch.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqnsearch.c&lang=en#line-69)

  Source: [qnsearch.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqnsearch.c&lang=en#line-68) · [liquid.h:10239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10239) · [LMX adapter: audio.lm2:18339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18339)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3f932a6d86775346).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10245 (liquid_dsp: qnsearch_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10245) · [LMX adapter: audio.lm2:18339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18339)

- [`audio\dsp\qnsearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28120)

  Destroy a qnsearch object

  **Call shape [`qnsearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28120):**

  ```lm2
  audio\dsp\liquid_dsp\qnsearch_destroy(input__g)
  ```

  **C implementation:** [qnsearch.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqnsearch.c&lang=en#line-108)

  Source: [liquid.h:10251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10251) · [LMX adapter: audio.lm2:28114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28114) · [liquid.h:10252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10252) · [LMX adapter: audio.lm2:28114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28114)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7ffb76280af57f9e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10252 (liquid_dsp: qnsearch_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10252) · [LMX adapter: audio.lm2:28114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28114)

- [`audio\dsp\qnsearch_execute`](../../docs/core_catalog/bindings/audio.lm2#L18005)

  Execute the search for multiple iterations until stopping criteria are met

  **Call shape [`qnsearch_execute`](../../docs/core_catalog/bindings/audio.lm2#L18005):**

  ```lm2
  audio\dsp\liquid_dsp\qnsearch_execute(input__q input__max_iterations input__target_utility)
  ```

  **C implementation:** [qnsearch.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqnsearch.c&lang=en#line-201)

  Source: [liquid.h:10263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10263) · [LMX adapter: audio.lm2:17995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17995) · [liquid.h:10267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10267) · [LMX adapter: audio.lm2:17995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17995)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_63282b56b529181b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10267 (liquid_dsp: qnsearch_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10267) · [LMX adapter: audio.lm2:17995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17995)

- [`audio\dsp\qnsearch_print`](../../docs/core_catalog/bindings/audio.lm2#L28126)

  Prints current status of search

  **Call shape [`qnsearch_print`](../../docs/core_catalog/bindings/audio.lm2#L28126):**

  ```lm2
  audio\dsp\liquid_dsp\qnsearch_print(input__g)
  ```

  **C implementation:** [qnsearch.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqnsearch.c&lang=en#line-121)

  Source: [liquid.h:10254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10254) · [LMX adapter: audio.lm2:28114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28114) · [liquid.h:10255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10255) · [LMX adapter: audio.lm2:28114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28114)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6f2d1c7838ff5316).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10255 (liquid_dsp: qnsearch_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10255) · [LMX adapter: audio.lm2:28114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28114)

- [`audio\dsp\qnsearch_reset`](../../docs/core_catalog/bindings/audio.lm2#L28132)

  Resets internal state

  **Call shape [`qnsearch_reset`](../../docs/core_catalog/bindings/audio.lm2#L28132):**

  ```lm2
  audio\dsp\liquid_dsp\qnsearch_reset(input__g)
  ```

  **C implementation:** [qnsearch.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqnsearch.c&lang=en#line-133)

  Source: [liquid.h:10257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10257) · [LMX adapter: audio.lm2:28114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28114) · [liquid.h:10258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10258) · [LMX adapter: audio.lm2:28114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28114)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2ff1c8464dbe6e8b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10258 (liquid_dsp: qnsearch_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10258) · [LMX adapter: audio.lm2:28114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28114)

- [`audio\dsp\qnsearch_step`](../../docs/core_catalog/bindings/audio.lm2#L28138)

  Iterate one single step, returning the current utility

  **Call shape [`qnsearch_step`](../../docs/core_catalog/bindings/audio.lm2#L28138):**

  ```lm2
  audio\dsp\liquid_dsp\qnsearch_step(input__g)
  ```

  <a id="worked-capi_1ebf5d099a40c097"></a>
  **LMX example · `qnsearch_step`**

  Compare the result of `qnsearch_step` with a reference value `expected` of the same type.

  ```lm2
  int: observed := audio\dsp\liquid_dsp\qnsearch_step(_g), matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [qnsearch.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqnsearch.c&lang=en#line-149)

  Source: [liquid.h:10260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10260) · [LMX adapter: audio.lm2:28114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28114) · [liquid.h:10261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10261) · [LMX adapter: audio.lm2:28114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28114)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1ebf5d099a40c097).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10261 (liquid_dsp: qnsearch_step)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10261) · [LMX adapter: audio.lm2:28114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28114)

<a id="family-dsp-test-objectives"></a>
### Search benchmark functions

| Arguments | Meaning and use |
| --- | --- |
| `_v`, `_n` | Vector of `_n` parameters for the test objective. |
| `_userdata` | Data passed to the objective by the calling algorithm. |

- [`audio\dsp\liquid_multimodal`](../../docs/core_catalog/bindings/audio.lm2#L18318)

  n-dimensional multimodal utility function (minimum at _v = {0,0,0...}

  **Call shape [`liquid_multimodal`](../../docs/core_catalog/bindings/audio.lm2#L18318):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_multimodal(input__userdata input__v input__n)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  n-dimensional multimodal utility function (minimum at _v = {0,0,0...}

  </details>

  **C implementation:** [utilities.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Futilities.c&lang=en#line-81)

  Source: [utilities.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Futilities.c&lang=en#line-77) · [liquid.h:10154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10154) · [LMX adapter: audio.lm2:18300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18300)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a256ca722ef5a9f2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10158 (liquid_dsp: liquid_multimodal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10158) · [LMX adapter: audio.lm2:18300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18300)

- [`audio\dsp\liquid_rosenbrock`](../../docs/core_catalog/bindings/audio.lm2#L18326)

  n-dimensional Rosenbrock utility function (minimum at _v = {1,1,1...}

  **Call shape [`liquid_rosenbrock`](../../docs/core_catalog/bindings/audio.lm2#L18326):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_rosenbrock(input__userdata input__v input__n)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  n-dimensional Rosenbrock utility function, minimum at _v = {1,1,1...}

  </details>

  **C implementation:** [utilities.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Futilities.c&lang=en#line-32)

  Source: [utilities.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Futilities.c&lang=en#line-31) · [liquid.h:10138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10138) · [LMX adapter: audio.lm2:18300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18300)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cf40c698549ba71e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10142 (liquid_dsp: liquid_rosenbrock)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10142) · [LMX adapter: audio.lm2:18300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18300)

- [`audio\dsp\liquid_spiral`](../../docs/core_catalog/bindings/audio.lm2#L18334)

  n-dimensional spiral utility function (minimum at _v = {0,0,0...}

  **Call shape [`liquid_spiral`](../../docs/core_catalog/bindings/audio.lm2#L18334):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_spiral(input__userdata input__v input__n)
  ```

  <a id="worked-capi_f3eeffc2015a3c50"></a>
  **LMX example · `liquid_spiral`**

  Measure how far the result of `liquid_spiral` lies from `reference`.

  ```lm2
  float:
      observed := audio\dsp\liquid_dsp\liquid_spiral(_userdata _v _n)
      difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  <details>
  <summary>Details from the library documentation</summary>

  n-dimensional spiral utility function (minimum at _v = {0,0,0...}

  </details>

  **C implementation:** [utilities.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Futilities.c&lang=en#line-108)

  Source: [utilities.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Futilities.c&lang=en#line-104) · [liquid.h:10162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10162) · [LMX adapter: audio.lm2:18300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18300)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f3eeffc2015a3c50).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10166 (liquid_dsp: liquid_spiral)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10166) · [LMX adapter: audio.lm2:18300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18300)

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
