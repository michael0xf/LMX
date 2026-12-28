# Optimization and genetic algorithms

Optimization and genetic algorithms — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio.dsp`.

An optimizer stores a current candidate and search settings. Provide an objective, perform individual steps or a complete run, then read the resulting parameters. A genetic algorithm additionally uses a population, selection and mutation.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Example](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4719) | Streaming filters, modulation, resampling and signal-processing primitives. |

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

- [`audio.dsp\optim_threshold_switch`](../../docs/core_catalog/bindings/audio.lm2#L14067)

  MODULE : optimization

  **Result:** (_u0 > _u1) if (_minimize == 1)
  (_u0 < _u1) otherwise

  **Call shape [`optim_threshold_switch`](../../docs/core_catalog/bindings/audio.lm2#L14067):**

  ```lm2
  audio.dsp\liquid_dsp\optim_threshold_switch(input__u0 input__u1 input__minimize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  optimization threshold switch

  optimization threshold switch

  </details>

  **C implementation:** [optim.common.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Foptim.common.c&lang=en#line-41)

  Source: [optim.common.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Foptim.common.c&lang=en#line-33) · [liquid.h:10103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10103) · [LMX adapter: audio.lm2:14057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14057)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f5e98ba5f6e6ed4a).

  <a id="reading-method-capi_f5e98ba5f6e6ed4a"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\optim_sort`](../../docs/core_catalog/bindings/audio.lm2#L19271)

  sort candidate values by index

  **Call shape [`optim_sort`](../../docs/core_catalog/bindings/audio.lm2#L19271):**

  ```lm2
  audio.dsp\liquid_dsp\optim_sort(input__v input__rank input__len input__descending)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sort values by index

  </details>

  **C implementation:** [optim.common.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Foptim.common.c&lang=en#line-53)

  Source: [optim.common.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Foptim.common.c&lang=en#line-48) · [liquid.h:10119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10119) · [LMX adapter: audio.lm2:19260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19260)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ef1decf81b95cb33).

  <a id="reading-method-capi_ef1decf81b95cb33"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qs1dsearch_copy`](../../docs/core_catalog/bindings/audio.lm2#L28350)

  **Call shape [`qs1dsearch_copy`](../../docs/core_catalog/bindings/audio.lm2#L28350):**

  ```lm2
  audio.dsp\liquid_dsp\qs1dsearch_copy(input__q)
  ```

  **C implementation:** [qs1dsearch.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=en#line-62)

  Source: [liquid.h:10223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10223) · [LMX adapter: audio.lm2:28345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28345)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c249b688db89f04c).

  <a id="reading-method-capi_c249b688db89f04c"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qs1dsearch_create`](../../docs/core_catalog/bindings/audio.lm2#L16657)

  create quasi-newton method search object

  **Call shape [`qs1dsearch_create`](../../docs/core_catalog/bindings/audio.lm2#L16657):**

  ```lm2
  audio.dsp\liquid_dsp\qs1dsearch_create(input__u input__userdata input__direction)
  ```

  **C implementation:** [qs1dsearch.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=en#line-43)

  Source: [qs1dsearch.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=en#line-42) · [liquid.h:10218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10218) · [LMX adapter: audio.lm2:16646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16646)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4fe267c3f3eb04ec).

  <a id="reading-method-capi_4fe267c3f3eb04ec"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qs1dsearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28373)

  **Call shape [`qs1dsearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28373):**

  ```lm2
  audio.dsp\liquid_dsp\qs1dsearch_destroy(input__q)
  ```

  **C implementation:** [qs1dsearch.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=en#line-68)

  Source: [liquid.h:10222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10222) · [LMX adapter: audio.lm2:28368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28368)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b75fc930a7858480).

  <a id="reading-method-capi_b75fc930a7858480"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qs1dsearch_execute`](../../docs/core_catalog/bindings/audio.lm2#L28378)

  **Call shape [`qs1dsearch_execute`](../../docs/core_catalog/bindings/audio.lm2#L28378):**

  ```lm2
  audio.dsp\liquid_dsp\qs1dsearch_execute(input__q)
  ```

  **C implementation:** [qs1dsearch.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=en#line-240)

  Source: [liquid.h:10230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10230) · [LMX adapter: audio.lm2:28368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28368)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_36d8471482c332e2).

  <a id="reading-method-capi_36d8471482c332e2"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qs1dsearch_get_num_steps`](../../docs/core_catalog/bindings/audio.lm2#L28402)

  **Call shape [`qs1dsearch_get_num_steps`](../../docs/core_catalog/bindings/audio.lm2#L28402):**

  ```lm2
  audio.dsp\liquid_dsp\qs1dsearch_get_num_steps(input__q)
  ```

  <a id="worked-capi_ce2b1f1072463abb"></a>
  **LMX example · `qs1dsearch_get_num_steps`**

  Compare the result of `qs1dsearch_get_num_steps` with a threshold of 16, including the boundary.

  ```lm2
  measured :uint audio.dsp\liquid_dsp\qs1dsearch_get_num_steps(_q)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [qs1dsearch.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=en#line-245)

  Source: [liquid.h:10231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10231) · [LMX adapter: audio.lm2:28397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28397)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ce2b1f1072463abb).

  <a id="reading-method-capi_ce2b1f1072463abb"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qs1dsearch_get_opt_u`](../../docs/core_catalog/bindings/audio.lm2#L28359)

  **Call shape [`qs1dsearch_get_opt_u`](../../docs/core_catalog/bindings/audio.lm2#L28359):**

  ```lm2
  audio.dsp\liquid_dsp\qs1dsearch_get_opt_u(input__q)
  ```

  **C implementation:** [qs1dsearch.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=en#line-255)

  Source: [liquid.h:10233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10233) · [LMX adapter: audio.lm2:28354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28354)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e6ea4fdc0dfed443).

  <a id="reading-method-capi_e6ea4fdc0dfed443"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qs1dsearch_get_opt_v`](../../docs/core_catalog/bindings/audio.lm2#L28364)

  **Call shape [`qs1dsearch_get_opt_v`](../../docs/core_catalog/bindings/audio.lm2#L28364):**

  ```lm2
  audio.dsp\liquid_dsp\qs1dsearch_get_opt_v(input__q)
  ```

  **C implementation:** [qs1dsearch.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=en#line-250)

  Source: [liquid.h:10232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10232) · [LMX adapter: audio.lm2:28354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28354)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5bea141e2ee8acb4).

  <a id="reading-method-capi_5bea141e2ee8acb4"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qs1dsearch_init`](../../docs/core_catalog/bindings/audio.lm2#L18206)

  perform initial search

  **Call shape [`qs1dsearch_init`](../../docs/core_catalog/bindings/audio.lm2#L18206):**

  ```lm2
  audio.dsp\liquid_dsp\qs1dsearch_init(input__q input__v0)
  ```

  **C implementation:** [qs1dsearch.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=en#line-97)

  Source: [qs1dsearch.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=en#line-96) · [liquid.h:10226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10226) · [LMX adapter: audio.lm2:18198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18198)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7a61d5e36111e1d2).

  <a id="reading-method-capi_7a61d5e36111e1d2"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qs1dsearch_init_bounds`](../../docs/core_catalog/bindings/audio.lm2#L18232)

  **Call shape [`qs1dsearch_init_bounds`](../../docs/core_catalog/bindings/audio.lm2#L18232):**

  ```lm2
  audio.dsp\liquid_dsp\qs1dsearch_init_bounds(input__q input__vn input__vp)
  ```

  **C implementation:** [qs1dsearch.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=en#line-174)

  Source: [liquid.h:10228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10228) · [LMX adapter: audio.lm2:18224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18224)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_094aa5efabebdfbc).

  <a id="reading-method-capi_094aa5efabebdfbc"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qs1dsearch_init_direction`](../../docs/core_catalog/bindings/audio.lm2#L18220)

  perform initial search along a particular direction

  **Call shape [`qs1dsearch_init_direction`](../../docs/core_catalog/bindings/audio.lm2#L18220):**

  ```lm2
  audio.dsp\liquid_dsp\qs1dsearch_init_direction(input__q input__v_init input__step)
  ```

  **C implementation:** [qs1dsearch.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=en#line-127)

  Source: [qs1dsearch.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=en#line-126) · [liquid.h:10227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10227) · [LMX adapter: audio.lm2:18211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18211)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_25b1e0b8637cb419).

  <a id="reading-method-capi_25b1e0b8637cb419"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qs1dsearch_print`](../../docs/core_catalog/bindings/audio.lm2#L28383)

  **Call shape [`qs1dsearch_print`](../../docs/core_catalog/bindings/audio.lm2#L28383):**

  ```lm2
  audio.dsp\liquid_dsp\qs1dsearch_print(input__q)
  ```

  **C implementation:** [qs1dsearch.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=en#line-77)

  Source: [liquid.h:10224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10224) · [LMX adapter: audio.lm2:28368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28368)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e65dc547f272989b).

  <a id="reading-method-capi_e65dc547f272989b"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qs1dsearch_reset`](../../docs/core_catalog/bindings/audio.lm2#L28388)

  **Call shape [`qs1dsearch_reset`](../../docs/core_catalog/bindings/audio.lm2#L28388):**

  ```lm2
  audio.dsp\liquid_dsp\qs1dsearch_reset(input__q)
  ```

  **C implementation:** [qs1dsearch.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=en#line-84)

  Source: [liquid.h:10225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10225) · [LMX adapter: audio.lm2:28368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28368)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d82b41198ef98a33).

  <a id="reading-method-capi_d82b41198ef98a33"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qs1dsearch_step`](../../docs/core_catalog/bindings/audio.lm2#L28393)

  **Call shape [`qs1dsearch_step`](../../docs/core_catalog/bindings/audio.lm2#L28393):**

  ```lm2
  audio.dsp\liquid_dsp\qs1dsearch_step(input__q)
  ```

  **C implementation:** [qs1dsearch.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=en#line-194)

  Source: [liquid.h:10229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10229) · [LMX adapter: audio.lm2:28368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28368)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4d87f2665c3ca8da).

  <a id="reading-method-capi_4d87f2665c3ca8da"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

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

- [`audio.dsp\chromosome_copy`](../../docs/core_catalog/bindings/audio.lm2#L5824)

  copy existing chromosomes' internal traits (all other internal parameters must be equal)

  **Call shape [`chromosome_copy`](../../docs/core_catalog/bindings/audio.lm2#L5824):**

  ```lm2
  audio.dsp\liquid_dsp\chromosome_copy(input__parent input__child)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  copy chromosome

  </details>

  **C implementation:** [gasearch.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-176)

  Source: [gasearch.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-175) · [liquid.h:10287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10287) · [LMX adapter: audio.lm2:5817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5817)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d18214b273954ff5).

  <a id="reading-method-capi_d18214b273954ff5"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\chromosome_create`](../../docs/core_catalog/bindings/audio.lm2#L22110)

  create a chromosome object, variable bits/trait

  **Call shape [`chromosome_create`](../../docs/core_catalog/bindings/audio.lm2#L22110):**

  ```lm2
  audio.dsp\liquid_dsp\chromosome_create(input__bits_per_trait input__num_traits)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  create chromosome with varying bits/trait

  </details>

  **C implementation:** [gasearch.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-101)

  Source: [gasearch.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-98) · [liquid.h:10276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10276) · [LMX adapter: audio.lm2:22102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22102)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0115a0f832a3024b).

  <a id="reading-method-capi_0115a0f832a3024b"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\chromosome_create_basic`](../../docs/core_catalog/bindings/audio.lm2#L31152)

  create a chromosome object, all traits same resolution

  **Call shape [`chromosome_create_basic`](../../docs/core_catalog/bindings/audio.lm2#L31152):**

  ```lm2
  audio.dsp\liquid_dsp\chromosome_create_basic(input__num_traits input__bits_per_trait)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  create basic chromosome

  </details>

  **C implementation:** [gasearch.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-139)

  Source: [gasearch.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-136) · [liquid.h:10280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10280) · [LMX adapter: audio.lm2:31145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31145)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_98d48f5d0a736501).

  <a id="reading-method-capi_98d48f5d0a736501"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\chromosome_create_clone`](../../docs/core_catalog/bindings/audio.lm2#L5813)

  create a chromosome object, cloning a parent

  **Call shape [`chromosome_create_clone`](../../docs/core_catalog/bindings/audio.lm2#L5813):**

  ```lm2
  audio.dsp\liquid_dsp\chromosome_create_clone(input__parent)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  create chromosome cloning a parent

  </details>

  **C implementation:** [gasearch.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-163)

  Source: [gasearch.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-162) · [liquid.h:10284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10284) · [LMX adapter: audio.lm2:5807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5807)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5a3d0ddd27d1e63d).

  <a id="reading-method-capi_5a3d0ddd27d1e63d"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\chromosome_crossover`](../../docs/core_catalog/bindings/audio.lm2#L10727)

  Resulting chromosome _c is a crossover of parents _p1 and _p2 at _threshold

  **Call shape [`chromosome_crossover`](../../docs/core_catalog/bindings/audio.lm2#L10727):**

  ```lm2
  audio.dsp\liquid_dsp\chromosome_crossover(input__p1 input__p2 input__c input__threshold)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  crossover parent chromosomes and store in child
  _q          :   child chromosome

  </details>

  **C implementation:** [gasearch.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-302)

  Source: [gasearch.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-297) · [liquid.h:10316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10316) · [LMX adapter: audio.lm2:10717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10717)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fe6de6a38f0e5944).

  <a id="reading-method-capi_fe6de6a38f0e5944"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\chromosome_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5769)

  Destroy a chromosome object

  **Call shape [`chromosome_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5769):**

  ```lm2
  audio.dsp\liquid_dsp\chromosome_destroy(input__c)
  ```

  **C implementation:** [gasearch.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-186)

  Source: [liquid.h:10291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10291) · [LMX adapter: audio.lm2:5763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5763) · [liquid.h:10292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10292) · [LMX adapter: audio.lm2:5763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5763)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f5414c3cf3088d77).

  <a id="reading-method-capi_f5414c3cf3088d77"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\chromosome_get_num_traits`](../../docs/core_catalog/bindings/audio.lm2#L5803)

  get number of traits in chromosome

  **Call shape [`chromosome_get_num_traits`](../../docs/core_catalog/bindings/audio.lm2#L5803):**

  ```lm2
  audio.dsp\liquid_dsp\chromosome_get_num_traits(input__c)
  ```

  <a id="worked-capi_35cf56ece392f5a1"></a>
  **LMX example · `chromosome_get_num_traits`**

  Compare the result of `chromosome_get_num_traits` with a threshold of 16, including the boundary.

  ```lm2
  measured :uint audio.dsp\liquid_dsp\chromosome_get_num_traits(_c)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [gasearch.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-195)

  Source: [liquid.h:10294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10294) · [LMX adapter: audio.lm2:5797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5797) · [liquid.h:10295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10295) · [LMX adapter: audio.lm2:5797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5797)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_35cf56ece392f5a1).

  <a id="reading-method-capi_35cf56ece392f5a1"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\chromosome_init`](../../docs/core_catalog/bindings/audio.lm2#L10753)

  initialize chromosome on integer values

  **Call shape [`chromosome_init`](../../docs/core_catalog/bindings/audio.lm2#L10753):**

  ```lm2
  audio.dsp\liquid_dsp\chromosome_init(input__c input__v)
  ```

  **C implementation:** [gasearch.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-238)

  Source: [gasearch.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-237) · [liquid.h:10306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10306) · [LMX adapter: audio.lm2:10745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10745)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cfbc6a9a220c8a4c).

  <a id="reading-method-capi_cfbc6a9a220c8a4c"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\chromosome_init_random`](../../docs/core_catalog/bindings/audio.lm2#L5775)

  Initializes chromosome to random value

  **Call shape [`chromosome_init_random`](../../docs/core_catalog/bindings/audio.lm2#L5775):**

  ```lm2
  audio.dsp\liquid_dsp\chromosome_init_random(input__c)
  ```

  **C implementation:** [gasearch.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-356)

  Source: [liquid.h:10322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10322) · [LMX adapter: audio.lm2:5763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5763) · [liquid.h:10323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10323) · [LMX adapter: audio.lm2:5763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5763)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_76b6164353499601).

  <a id="reading-method-capi_76b6164353499601"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\chromosome_initf`](../../docs/core_catalog/bindings/audio.lm2#L10740)

  initialize chromosome on floating-point values

  **Call shape [`chromosome_initf`](../../docs/core_catalog/bindings/audio.lm2#L10740):**

  ```lm2
  audio.dsp\liquid_dsp\chromosome_initf(input__c input__v)
  ```

  **C implementation:** [gasearch.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-253)

  Source: [gasearch.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-252) · [liquid.h:10310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10310) · [LMX adapter: audio.lm2:10732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10732)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5d326d6322b3a846).

  <a id="reading-method-capi_5d326d6322b3a846"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\chromosome_mutate`](../../docs/core_catalog/bindings/audio.lm2#L10779)

  Mutates chromosome _c at _index

  **Call shape [`chromosome_mutate`](../../docs/core_catalog/bindings/audio.lm2#L10779):**

  ```lm2
  audio.dsp\liquid_dsp\chromosome_mutate(input__c input__index)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mutate bit at _index

  </details>

  **C implementation:** [gasearch.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-271)

  Source: [gasearch.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-270) · [liquid.h:10313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10313) · [LMX adapter: audio.lm2:10770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10770)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a5f3b1f272915e83).

  <a id="reading-method-capi_a5f3b1f272915e83"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\chromosome_print`](../../docs/core_catalog/bindings/audio.lm2#L5781)

  Print chromosome values to screen (binary representation)

  **Call shape [`chromosome_print`](../../docs/core_catalog/bindings/audio.lm2#L5781):**

  ```lm2
  audio.dsp\liquid_dsp\chromosome_print(input__c)
  ```

  **C implementation:** [gasearch.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-200)

  Source: [liquid.h:10297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10297) · [LMX adapter: audio.lm2:5763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5763) · [liquid.h:10298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10298) · [LMX adapter: audio.lm2:5763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5763)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e7941fccf7b6cd9e).

  <a id="reading-method-capi_e7941fccf7b6cd9e"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\chromosome_printf`](../../docs/core_catalog/bindings/audio.lm2#L5787)

  Print chromosome values to screen (floating-point representation)

  **Call shape [`chromosome_printf`](../../docs/core_catalog/bindings/audio.lm2#L5787):**

  ```lm2
  audio.dsp\liquid_dsp\chromosome_printf(input__c)
  ```

  **C implementation:** [gasearch.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-218)

  Source: [liquid.h:10300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10300) · [LMX adapter: audio.lm2:5763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5763) · [liquid.h:10301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10301) · [LMX adapter: audio.lm2:5763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5763)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_308f5d3e6855fa8a).

  <a id="reading-method-capi_308f5d3e6855fa8a"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\chromosome_reset`](../../docs/core_catalog/bindings/audio.lm2#L5793)

  clear chromosome (set traits to zero)

  **Call shape [`chromosome_reset`](../../docs/core_catalog/bindings/audio.lm2#L5793):**

  ```lm2
  audio.dsp\liquid_dsp\chromosome_reset(input__c)
  ```

  **C implementation:** [gasearch.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-229)

  Source: [gasearch.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-228) · [liquid.h:10303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10303) · [LMX adapter: audio.lm2:5763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5763)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6b834b56fad854e0).

  <a id="reading-method-capi_6b834b56fad854e0"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\chromosome_value`](../../docs/core_catalog/bindings/audio.lm2#L10791)

  Returns integer representation of chromosome

  **Call shape [`chromosome_value`](../../docs/core_catalog/bindings/audio.lm2#L10791):**

  ```lm2
  audio.dsp\liquid_dsp\chromosome_value(input__c input__index)
  ```

  **C implementation:** [gasearch.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-374)

  Source: [liquid.h:10325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10325) · [LMX adapter: audio.lm2:10783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10783) · [liquid.h:10326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10326) · [LMX adapter: audio.lm2:10783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10783)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_01c1c0dfb9fba0ad).

  <a id="reading-method-capi_01c1c0dfb9fba0ad"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\chromosome_valuef`](../../docs/core_catalog/bindings/audio.lm2#L10766)

  Returns floating-point representation of chromosome

  **Call shape [`chromosome_valuef`](../../docs/core_catalog/bindings/audio.lm2#L10766):**

  ```lm2
  audio.dsp\liquid_dsp\chromosome_valuef(input__c input__index)
  ```

  **C implementation:** [gasearch.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-364)

  Source: [liquid.h:10329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10329) · [LMX adapter: audio.lm2:10758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10758) · [liquid.h:10330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10330) · [LMX adapter: audio.lm2:10758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10758)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fa01661c00d7d056).

  <a id="reading-method-capi_fa01661c00d7d056"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gasearch_create`](../../docs/core_catalog/bindings/audio.lm2#L14621)

  Create a simple gasearch object; parameters are specified internally _utility : chromosome fitness utility function

  **Call shape [`gasearch_create`](../../docs/core_catalog/bindings/audio.lm2#L14621):**

  ```lm2
  audio.dsp\liquid_dsp\gasearch_create(input__u input__userdata input__parent input__minmax)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create a simple gasearch object; parameters are specified internally
  _utility            :   chromosome fitness utility function

  </details>

  **C implementation:** [gasearch.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-390)

  Source: [gasearch.c:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-385) · [liquid.h:10339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10339) · [LMX adapter: audio.lm2:14608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14608)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_29352d152dae95f3).

  <a id="reading-method-capi_29352d152dae95f3"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gasearch_create_advanced`](../../docs/core_catalog/bindings/audio.lm2#L14642)

  Create a gasearch object, specifying search parameters

  **Call shape [`gasearch_create_advanced`](../../docs/core_catalog/bindings/audio.lm2#L14642):**

  ```lm2
  audio.dsp\liquid_dsp\gasearch_create_advanced(input__utility input__userdata input__parent input__minmax input__population_size input__mutation_rate)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create a gasearch object, specifying search parameters

  </details>

  **C implementation:** [gasearch.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-405)

  Source: [gasearch.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-398) · [liquid.h:10349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10349) · [LMX adapter: audio.lm2:14626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14626)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e35bd3226ebf1881).

  <a id="reading-method-capi_e35bd3226ebf1881"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gasearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8787)

  Destroy a gasearch object

  **Call shape [`gasearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8787):**

  ```lm2
  audio.dsp\liquid_dsp\gasearch_destroy(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  destroy a gasearch object

  </details>

  **C implementation:** [gasearch.c:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-472)

  Source: [gasearch.c:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-471) · [liquid.h:10364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10364) · [LMX adapter: audio.lm2:8781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8781)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_765cb2bf46b05db5).

  <a id="reading-method-capi_765cb2bf46b05db5"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gasearch_evolve`](../../docs/core_catalog/bindings/audio.lm2#L8793)

  Iterate over one evolution of the search algorithm

  **Call shape [`gasearch_evolve`](../../docs/core_catalog/bindings/audio.lm2#L8793):**

  ```lm2
  audio.dsp\liquid_dsp\gasearch_evolve(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  iterate over one evolution of the search algorithm

  </details>

  **C implementation:** [gasearch.c:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-575)

  Source: [gasearch.c:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-574) · [liquid.h:10390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10390) · [LMX adapter: audio.lm2:8781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8781)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9ef1287f6804543f).

  <a id="reading-method-capi_9ef1287f6804543f"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gasearch_getopt`](../../docs/core_catalog/bindings/audio.lm2#L14561)

  Get optimal chromosome

  **Call shape [`gasearch_getopt`](../../docs/core_catalog/bindings/audio.lm2#L14561):**

  ```lm2
  audio.dsp\liquid_dsp\gasearch_getopt(input__q input__c input__utility_opt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  get optimal chromosome
  _g              :   ga search object

  </details>

  **C implementation:** [gasearch.c:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-614)

  Source: [gasearch.c:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-610) · [liquid.h:10393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10393) · [LMX adapter: audio.lm2:14551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14551)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d06a34aa2f482fe2).

  <a id="reading-method-capi_d06a34aa2f482fe2"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gasearch_print`](../../docs/core_catalog/bindings/audio.lm2#L8799)

  Print search parameter internals

  **Call shape [`gasearch_print`](../../docs/core_catalog/bindings/audio.lm2#L8799):**

  ```lm2
  audio.dsp\liquid_dsp\gasearch_print(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  print search parameter internals

  </details>

  **C implementation:** [gasearch.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-488)

  Source: [gasearch.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-487) · [liquid.h:10367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10367) · [LMX adapter: audio.lm2:8781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8781)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9bf159d9bad7157e).

  <a id="reading-method-capi_9bf159d9bad7157e"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gasearch_run`](../../docs/core_catalog/bindings/audio.lm2#L14589)

  Execute the search for a maximum number of iterations or target utility

  **Call shape [`gasearch_run`](../../docs/core_catalog/bindings/audio.lm2#L14589):**

  ```lm2
  audio.dsp\liquid_dsp\gasearch_run(input__q input__max_iterations input__target_utility)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Execute the search
  _g              :   ga search object
  _tarutility :   target utility

  </details>

  **C implementation:** [gasearch.c:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-558)

  Source: [gasearch.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-554) · [liquid.h:10382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10382) · [LMX adapter: audio.lm2:14579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14579)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2ebd265335e861eb).

  <a id="reading-method-capi_2ebd265335e861eb"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gasearch_set_mutation_rate`](../../docs/core_catalog/bindings/audio.lm2#L14574)

  Set mutation rate for gasearch object

  **Call shape [`gasearch_set_mutation_rate`](../../docs/core_catalog/bindings/audio.lm2#L14574):**

  ```lm2
  audio.dsp\liquid_dsp\gasearch_set_mutation_rate(input__q input__mutation_rate)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  set mutation rate

  </details>

  **C implementation:** [gasearch.c:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-544)

  Source: [gasearch.c:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-543) · [liquid.h:10370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10370) · [LMX adapter: audio.lm2:14566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14566)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_13e6698285f35f65).

  <a id="reading-method-capi_13e6698285f35f65"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gasearch_set_population_size`](../../docs/core_catalog/bindings/audio.lm2#L14603)

  Set population/selection size

  **Call shape [`gasearch_set_population_size`](../../docs/core_catalog/bindings/audio.lm2#L14603):**

  ```lm2
  audio.dsp\liquid_dsp\gasearch_set_population_size(input__q input__population_size input__selection_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  set population/selection size

  </details>

  **C implementation:** [gasearch.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-504)

  Source: [gasearch.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-500) · [liquid.h:10374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10374) · [LMX adapter: audio.lm2:14594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14594)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_027dacff78d49925).

  <a id="reading-method-capi_027dacff78d49925"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

<a id="family-dsp-gradient"></a>
### Gradient-based search

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_v`, `_num_parameters` | Mutable search-parameter vector and its length. |
| `_u`, `_utility`, `_userdata`, `_direction` | Objective function, its data and search direction. |
| `_g` | Computed gradient vector. |
| `_max_iterations`, `_target_utility` | Stopping criteria: iteration count and target objective. |

- [`audio.dsp\gradsearch_create`](../../docs/core_catalog/bindings/audio.lm2#L18372)

  Create a gradient search object _u : utility function pointer

  **Call shape [`gradsearch_create`](../../docs/core_catalog/bindings/audio.lm2#L18372):**

  ```lm2
  audio.dsp\liquid_dsp\gradsearch_create(input__userdata input__v input__num_parameters input__utility input__direction)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  create a gradient search object
  _u                 :   utility function pointer

  </details>

  **C implementation:** [gradsearch.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgradsearch.c&lang=en#line-98)

  Source: [gradsearch.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgradsearch.c&lang=en#line-92) · [liquid.h:10177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10177) · [LMX adapter: audio.lm2:18357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18357)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_718f0315d49916a6).

  <a id="reading-method-capi_718f0315d49916a6"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gradsearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8980)

  Destroy a gradsearch object

  **Call shape [`gradsearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8980):**

  ```lm2
  audio.dsp\liquid_dsp\gradsearch_destroy(input__q)
  ```

  **C implementation:** [gradsearch.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgradsearch.c&lang=en#line-126)

  Source: [liquid.h:10189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10189) · [LMX adapter: audio.lm2:8975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8975) · [liquid.h:10190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10190) · [LMX adapter: audio.lm2:8975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8975)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d48ab9b984391b79).

  <a id="reading-method-capi_d48ab9b984391b79"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gradsearch_execute`](../../docs/core_catalog/bindings/audio.lm2#L14812)

  Execute the search for multiple iterations until stopping criteria are met

  **Call shape [`gradsearch_execute`](../../docs/core_catalog/bindings/audio.lm2#L14812):**

  ```lm2
  audio.dsp\liquid_dsp\gradsearch_execute(input__q input__max_iterations input__target_utility)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  batch execution of gradient search : run many steps and stop
  when criteria are met

  </details>

  **C implementation:** [gradsearch.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgradsearch.c&lang=en#line-218)

  Source: [gradsearch.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgradsearch.c&lang=en#line-216) · [liquid.h:10198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10198) · [LMX adapter: audio.lm2:14802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14802)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0353b1db4778515c).

  <a id="reading-method-capi_0353b1db4778515c"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gradsearch_print`](../../docs/core_catalog/bindings/audio.lm2#L8986)

  Prints current status of search

  **Call shape [`gradsearch_print`](../../docs/core_catalog/bindings/audio.lm2#L8986):**

  ```lm2
  audio.dsp\liquid_dsp\gradsearch_print(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  print status

  </details>

  **C implementation:** [gradsearch.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgradsearch.c&lang=en#line-136)

  Source: [gradsearch.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgradsearch.c&lang=en#line-135) · [liquid.h:10192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10192) · [LMX adapter: audio.lm2:8975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8975)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f653b3474fc45b69).

  <a id="reading-method-capi_f653b3474fc45b69"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gradsearch_step`](../../docs/core_catalog/bindings/audio.lm2#L8971)

  Iterate one single step, returning the current utility

  **Call shape [`gradsearch_step`](../../docs/core_catalog/bindings/audio.lm2#L8971):**

  ```lm2
  audio.dsp\liquid_dsp\gradsearch_step(input__q)
  ```

  **C implementation:** [gradsearch.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgradsearch.c&lang=en#line-163)

  Source: [liquid.h:10195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10195) · [LMX adapter: audio.lm2:8965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8965) · [liquid.h:10196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10196) · [LMX adapter: audio.lm2:8965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8965)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0ea29c50e10756b2).

  <a id="reading-method-capi_0ea29c50e10756b2"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qnsearch_create`](../../docs/core_catalog/bindings/audio.lm2#L18353)

  Create a simple qnsearch object; parameters are specified internally _get_utility : utility function pointer

  **Call shape [`qnsearch_create`](../../docs/core_catalog/bindings/audio.lm2#L18353):**

  ```lm2
  audio.dsp\liquid_dsp\qnsearch_create(input__userdata input__v input__num_parameters input__u input__direction)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  create quasi-newton method search object

  </details>

  **C implementation:** [qnsearch.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqnsearch.c&lang=en#line-69)

  Source: [qnsearch.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqnsearch.c&lang=en#line-68) · [liquid.h:10239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10239) · [LMX adapter: audio.lm2:18338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3f932a6d86775346).

  <a id="reading-method-capi_3f932a6d86775346"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qnsearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28119)

  Destroy a qnsearch object

  **Call shape [`qnsearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28119):**

  ```lm2
  audio.dsp\liquid_dsp\qnsearch_destroy(input__g)
  ```

  **C implementation:** [qnsearch.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqnsearch.c&lang=en#line-108)

  Source: [liquid.h:10251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10251) · [LMX adapter: audio.lm2:28113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28113) · [liquid.h:10252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10252) · [LMX adapter: audio.lm2:28113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28113)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7ffb76280af57f9e).

  <a id="reading-method-capi_7ffb76280af57f9e"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qnsearch_execute`](../../docs/core_catalog/bindings/audio.lm2#L18004)

  Execute the search for multiple iterations until stopping criteria are met

  **Call shape [`qnsearch_execute`](../../docs/core_catalog/bindings/audio.lm2#L18004):**

  ```lm2
  audio.dsp\liquid_dsp\qnsearch_execute(input__q input__max_iterations input__target_utility)
  ```

  **C implementation:** [qnsearch.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqnsearch.c&lang=en#line-201)

  Source: [liquid.h:10263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10263) · [LMX adapter: audio.lm2:17994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17994) · [liquid.h:10267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10267) · [LMX adapter: audio.lm2:17994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17994)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_63282b56b529181b).

  <a id="reading-method-capi_63282b56b529181b"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qnsearch_print`](../../docs/core_catalog/bindings/audio.lm2#L28125)

  Prints current status of search

  **Call shape [`qnsearch_print`](../../docs/core_catalog/bindings/audio.lm2#L28125):**

  ```lm2
  audio.dsp\liquid_dsp\qnsearch_print(input__g)
  ```

  **C implementation:** [qnsearch.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqnsearch.c&lang=en#line-121)

  Source: [liquid.h:10254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10254) · [LMX adapter: audio.lm2:28113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28113) · [liquid.h:10255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10255) · [LMX adapter: audio.lm2:28113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28113)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6f2d1c7838ff5316).

  <a id="reading-method-capi_6f2d1c7838ff5316"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qnsearch_reset`](../../docs/core_catalog/bindings/audio.lm2#L28131)

  Resets internal state

  **Call shape [`qnsearch_reset`](../../docs/core_catalog/bindings/audio.lm2#L28131):**

  ```lm2
  audio.dsp\liquid_dsp\qnsearch_reset(input__g)
  ```

  **C implementation:** [qnsearch.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqnsearch.c&lang=en#line-133)

  Source: [liquid.h:10257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10257) · [LMX adapter: audio.lm2:28113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28113) · [liquid.h:10258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10258) · [LMX adapter: audio.lm2:28113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28113)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2ff1c8464dbe6e8b).

  <a id="reading-method-capi_2ff1c8464dbe6e8b"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qnsearch_step`](../../docs/core_catalog/bindings/audio.lm2#L28137)

  Iterate one single step, returning the current utility

  **Call shape [`qnsearch_step`](../../docs/core_catalog/bindings/audio.lm2#L28137):**

  ```lm2
  audio.dsp\liquid_dsp\qnsearch_step(input__g)
  ```

  <a id="worked-capi_1ebf5d099a40c097"></a>
  **LMX example · `qnsearch_step`**

  Compare the result of `qnsearch_step` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := audio.dsp\liquid_dsp\qnsearch_step(_g), matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [qnsearch.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqnsearch.c&lang=en#line-149)

  Source: [liquid.h:10260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10260) · [LMX adapter: audio.lm2:28113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28113) · [liquid.h:10261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10261) · [LMX adapter: audio.lm2:28113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28113)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1ebf5d099a40c097).

  <a id="reading-method-capi_1ebf5d099a40c097"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

<a id="family-dsp-test-objectives"></a>
### Search benchmark functions

| Arguments | Meaning and use |
| --- | --- |
| `_v`, `_n` | Vector of `_n` parameters for the test objective. |
| `_userdata` | Data passed to the objective by the calling algorithm. |

- [`audio.dsp\liquid_multimodal`](../../docs/core_catalog/bindings/audio.lm2#L18317)

  n-dimensional multimodal utility function (minimum at _v = {0,0,0...}

  **Call shape [`liquid_multimodal`](../../docs/core_catalog/bindings/audio.lm2#L18317):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_multimodal(input__userdata input__v input__n)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  n-dimensional multimodal utility function (minimum at _v = {0,0,0...}

  </details>

  **C implementation:** [utilities.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Futilities.c&lang=en#line-81)

  Source: [utilities.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Futilities.c&lang=en#line-77) · [liquid.h:10154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10154) · [LMX adapter: audio.lm2:18299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18299)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a256ca722ef5a9f2).

  <a id="reading-method-capi_a256ca722ef5a9f2"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_rosenbrock`](../../docs/core_catalog/bindings/audio.lm2#L18325)

  n-dimensional Rosenbrock utility function (minimum at _v = {1,1,1...}

  **Call shape [`liquid_rosenbrock`](../../docs/core_catalog/bindings/audio.lm2#L18325):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_rosenbrock(input__userdata input__v input__n)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  n-dimensional Rosenbrock utility function, minimum at _v = {1,1,1...}

  </details>

  **C implementation:** [utilities.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Futilities.c&lang=en#line-32)

  Source: [utilities.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Futilities.c&lang=en#line-31) · [liquid.h:10138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10138) · [LMX adapter: audio.lm2:18299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18299)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cf40c698549ba71e).

  <a id="reading-method-capi_cf40c698549ba71e"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_spiral`](../../docs/core_catalog/bindings/audio.lm2#L18333)

  n-dimensional spiral utility function (minimum at _v = {0,0,0...}

  **Call shape [`liquid_spiral`](../../docs/core_catalog/bindings/audio.lm2#L18333):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_spiral(input__userdata input__v input__n)
  ```

  <a id="worked-capi_f3eeffc2015a3c50"></a>
  **LMX example · `liquid_spiral`**

  Measure how far the result of `liquid_spiral` lies from `reference`.

  ```lm2
  float:
      observed := audio.dsp\liquid_dsp\liquid_spiral(_userdata _v _n)
      difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  <details>
  <summary>Details from the library documentation</summary>

  n-dimensional spiral utility function (minimum at _v = {0,0,0...}

  </details>

  **C implementation:** [utilities.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Futilities.c&lang=en#line-108)

  Source: [utilities.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Futilities.c&lang=en#line-104) · [liquid.h:10162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10162) · [LMX adapter: audio.lm2:18299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18299)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f3eeffc2015a3c50).

  <a id="reading-method-capi_f3eeffc2015a3c50"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
