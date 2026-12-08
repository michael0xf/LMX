# Optimization and genetic algorithms

Optimization and genetic algorithms — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

An optimizer stores a current candidate and search settings. Provide an objective, perform individual steps or a complete run, then read the resulting parameters. A genetic algorithm additionally uses a population, selection and mutation.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4616) | Streaming filters, modulation, resampling and signal-processing primitives. |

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

- [`audio\dsp\optim_threshold_switch`](../../docs/core_catalog/bindings/audio.lm2#L15129)

  MODULE : optimization

  **Result:** (_u0 > _u1) if (_minimize == 1)
  (_u0 < _u1) otherwise

  **Call shape [`optim_threshold_switch`](../../docs/core_catalog/bindings/audio.lm2#L15129):**

  ```lm2
  audio\dsp\liquid_dsp\optim_threshold_switch(input__u0 input__u1 input__minimize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [optim.common.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Foptim.common.c&lang=en#line-41)

  Source: [optim.common.c:33](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/optim/src/optim.common.c#L33) · [liquid.h:10103](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10103)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f5e98ba5f6e6ed4a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: optim_threshold_switch](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10115)

- [`audio\dsp\optim_sort`](../../docs/core_catalog/bindings/audio.lm2#L20490)

  sort candidate values by index

  **Call shape [`optim_sort`](../../docs/core_catalog/bindings/audio.lm2#L20490):**

  ```lm2
  audio\dsp\liquid_dsp\optim_sort(input__v input__rank input__len input__descending)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [optim.common.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Foptim.common.c&lang=en#line-53)

  Source: [optim.common.c:48](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/optim/src/optim.common.c#L48) · [liquid.h:10119](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10119)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ef1decf81b95cb33).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: optim_sort](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10124)

- [`audio\dsp\qs1dsearch_copy`](../../docs/core_catalog/bindings/audio.lm2#L30169)

  **Call shape [`qs1dsearch_copy`](../../docs/core_catalog/bindings/audio.lm2#L30169):**

  ```lm2
  audio\dsp\liquid_dsp\qs1dsearch_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qs1dsearch.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=en#line-62)

  Source: [liquid.h:10223](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10223)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c249b688db89f04c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qs1dsearch_copy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10223)

- [`audio\dsp\qs1dsearch_create`](../../docs/core_catalog/bindings/audio.lm2#L17803)

  create quasi-newton method search object

  **Call shape [`qs1dsearch_create`](../../docs/core_catalog/bindings/audio.lm2#L17803):**

  ```lm2
  audio\dsp\liquid_dsp\qs1dsearch_create(input__u input__userdata input__direction)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qs1dsearch.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=en#line-43)

  Source: [qs1dsearch.c:42](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/optim/src/qs1dsearch.c#L42) · [liquid.h:10218](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10218)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4fe267c3f3eb04ec).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qs1dsearch_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10218)

- [`audio\dsp\qs1dsearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30192)

  **Call shape [`qs1dsearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30192):**

  ```lm2
  audio\dsp\liquid_dsp\qs1dsearch_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qs1dsearch.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=en#line-68)

  Source: [liquid.h:10222](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10222)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b75fc930a7858480).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qs1dsearch_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10222)

- [`audio\dsp\qs1dsearch_execute`](../../docs/core_catalog/bindings/audio.lm2#L30197)

  **Call shape [`qs1dsearch_execute`](../../docs/core_catalog/bindings/audio.lm2#L30197):**

  ```lm2
  audio\dsp\liquid_dsp\qs1dsearch_execute(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qs1dsearch.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=en#line-240)

  Source: [liquid.h:10230](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10230)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_36d8471482c332e2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qs1dsearch_execute](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10230)

- [`audio\dsp\qs1dsearch_get_num_steps`](../../docs/core_catalog/bindings/audio.lm2#L30221)

  **Call shape [`qs1dsearch_get_num_steps`](../../docs/core_catalog/bindings/audio.lm2#L30221):**

  ```lm2
  audio\dsp\liquid_dsp\qs1dsearch_get_num_steps(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qs1dsearch.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=en#line-245)

  Source: [liquid.h:10231](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10231)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ce2b1f1072463abb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qs1dsearch_get_num_steps](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10231)

- [`audio\dsp\qs1dsearch_get_opt_u`](../../docs/core_catalog/bindings/audio.lm2#L30178)

  **Call shape [`qs1dsearch_get_opt_u`](../../docs/core_catalog/bindings/audio.lm2#L30178):**

  ```lm2
  audio\dsp\liquid_dsp\qs1dsearch_get_opt_u(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qs1dsearch.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=en#line-255)

  Source: [liquid.h:10233](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10233)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e6ea4fdc0dfed443).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qs1dsearch_get_opt_u](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10233)

- [`audio\dsp\qs1dsearch_get_opt_v`](../../docs/core_catalog/bindings/audio.lm2#L30183)

  **Call shape [`qs1dsearch_get_opt_v`](../../docs/core_catalog/bindings/audio.lm2#L30183):**

  ```lm2
  audio\dsp\liquid_dsp\qs1dsearch_get_opt_v(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qs1dsearch.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=en#line-250)

  Source: [liquid.h:10232](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10232)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5bea141e2ee8acb4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qs1dsearch_get_opt_v](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10232)

- [`audio\dsp\qs1dsearch_init`](../../docs/core_catalog/bindings/audio.lm2#L19375)

  perform initial search

  **Call shape [`qs1dsearch_init`](../../docs/core_catalog/bindings/audio.lm2#L19375):**

  ```lm2
  audio\dsp\liquid_dsp\qs1dsearch_init(input__q input__v0)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qs1dsearch.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=en#line-97)

  Source: [qs1dsearch.c:96](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/optim/src/qs1dsearch.c#L96) · [liquid.h:10226](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10226)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7a61d5e36111e1d2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qs1dsearch_init](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10226)

- [`audio\dsp\qs1dsearch_init_bounds`](../../docs/core_catalog/bindings/audio.lm2#L19403)

  **Call shape [`qs1dsearch_init_bounds`](../../docs/core_catalog/bindings/audio.lm2#L19403):**

  ```lm2
  audio\dsp\liquid_dsp\qs1dsearch_init_bounds(input__q input__vn input__vp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qs1dsearch.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=en#line-174)

  Source: [liquid.h:10228](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10228)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_094aa5efabebdfbc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qs1dsearch_init_bounds](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10228)

- [`audio\dsp\qs1dsearch_init_direction`](../../docs/core_catalog/bindings/audio.lm2#L19390)

  perform initial search along a particular direction

  **Call shape [`qs1dsearch_init_direction`](../../docs/core_catalog/bindings/audio.lm2#L19390):**

  ```lm2
  audio\dsp\liquid_dsp\qs1dsearch_init_direction(input__q input__v_init input__step)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qs1dsearch.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=en#line-127)

  Source: [qs1dsearch.c:126](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/optim/src/qs1dsearch.c#L126) · [liquid.h:10227](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10227)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_25b1e0b8637cb419).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qs1dsearch_init_direction](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10227)

- [`audio\dsp\qs1dsearch_print`](../../docs/core_catalog/bindings/audio.lm2#L30202)

  **Call shape [`qs1dsearch_print`](../../docs/core_catalog/bindings/audio.lm2#L30202):**

  ```lm2
  audio\dsp\liquid_dsp\qs1dsearch_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qs1dsearch.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=en#line-77)

  Source: [liquid.h:10224](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10224)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e65dc547f272989b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qs1dsearch_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10224)

- [`audio\dsp\qs1dsearch_reset`](../../docs/core_catalog/bindings/audio.lm2#L30207)

  **Call shape [`qs1dsearch_reset`](../../docs/core_catalog/bindings/audio.lm2#L30207):**

  ```lm2
  audio\dsp\liquid_dsp\qs1dsearch_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qs1dsearch.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=en#line-84)

  Source: [liquid.h:10225](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10225)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d82b41198ef98a33).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qs1dsearch_reset](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10225)

- [`audio\dsp\qs1dsearch_step`](../../docs/core_catalog/bindings/audio.lm2#L30212)

  **Call shape [`qs1dsearch_step`](../../docs/core_catalog/bindings/audio.lm2#L30212):**

  ```lm2
  audio\dsp\liquid_dsp\qs1dsearch_step(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qs1dsearch.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=en#line-194)

  Source: [liquid.h:10229](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10229)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4d87f2665c3ca8da).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qs1dsearch_step](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10229)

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

- [`audio\dsp\chromosome_copy`](../../docs/core_catalog/bindings/audio.lm2#L5765)

  copy existing chromosomes' internal traits (all other internal parameters must be equal)

  **Call shape [`chromosome_copy`](../../docs/core_catalog/bindings/audio.lm2#L5765):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_copy(input__parent input__child)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gasearch.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-176)

  Source: [gasearch.c:175](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/optim/src/gasearch.c#L175) · [liquid.h:10287](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10287)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d18214b273954ff5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: chromosome_copy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10289)

- [`audio\dsp\chromosome_create`](../../docs/core_catalog/bindings/audio.lm2#L23451)

  create a chromosome object, variable bits/trait

  **Call shape [`chromosome_create`](../../docs/core_catalog/bindings/audio.lm2#L23451):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_create(input__bits_per_trait input__num_traits)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gasearch.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-101)

  Source: [gasearch.c:98](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/optim/src/gasearch.c#L98) · [liquid.h:10276](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10276)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0115a0f832a3024b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: chromosome_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10277)

- [`audio\dsp\chromosome_create_basic`](../../docs/core_catalog/bindings/audio.lm2#L33288)

  create a chromosome object, all traits same resolution

  **Call shape [`chromosome_create_basic`](../../docs/core_catalog/bindings/audio.lm2#L33288):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_create_basic(input__num_traits input__bits_per_trait)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gasearch.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-139)

  Source: [gasearch.c:136](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/optim/src/gasearch.c#L136) · [liquid.h:10280](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10280)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_98d48f5d0a736501).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: chromosome_create_basic](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10281)

- [`audio\dsp\chromosome_create_clone`](../../docs/core_catalog/bindings/audio.lm2#L5753)

  create a chromosome object, cloning a parent

  **Call shape [`chromosome_create_clone`](../../docs/core_catalog/bindings/audio.lm2#L5753):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_create_clone(input__parent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gasearch.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-163)

  Source: [gasearch.c:162](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/optim/src/gasearch.c#L162) · [liquid.h:10284](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10284)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5a3d0ddd27d1e63d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: chromosome_create_clone](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10285)

- [`audio\dsp\chromosome_crossover`](../../docs/core_catalog/bindings/audio.lm2#L11751)

  Resulting chromosome _c is a crossover of parents _p1 and _p2 at _threshold

  **Call shape [`chromosome_crossover`](../../docs/core_catalog/bindings/audio.lm2#L11751):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_crossover(input__p1 input__p2 input__c input__threshold)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gasearch.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-302)

  Source: [gasearch.c:297](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/optim/src/gasearch.c#L297) · [liquid.h:10316](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10316)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fe6de6a38f0e5944).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: chromosome_crossover](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10317)

- [`audio\dsp\chromosome_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5709)

  Destroy a chromosome object

  **Call shape [`chromosome_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5709):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_destroy(input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gasearch.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-186)

  Source: [liquid.h:10291](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10291) · [liquid.h:10292](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10292)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f5414c3cf3088d77).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: chromosome_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10292)

- [`audio\dsp\chromosome_get_num_traits`](../../docs/core_catalog/bindings/audio.lm2#L5743)

  get number of traits in chromosome

  **Call shape [`chromosome_get_num_traits`](../../docs/core_catalog/bindings/audio.lm2#L5743):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_get_num_traits(input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gasearch.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-195)

  Source: [liquid.h:10294](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10294) · [liquid.h:10295](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10295)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_35cf56ece392f5a1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: chromosome_get_num_traits](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10295)

- [`audio\dsp\chromosome_init`](../../docs/core_catalog/bindings/audio.lm2#L11777)

  initialize chromosome on integer values

  **Call shape [`chromosome_init`](../../docs/core_catalog/bindings/audio.lm2#L11777):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_init(input__c input__v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gasearch.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-238)

  Source: [gasearch.c:237](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/optim/src/gasearch.c#L237) · [liquid.h:10306](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10306)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cfbc6a9a220c8a4c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: chromosome_init](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10307)

- [`audio\dsp\chromosome_init_random`](../../docs/core_catalog/bindings/audio.lm2#L5715)

  Initializes chromosome to random value

  **Call shape [`chromosome_init_random`](../../docs/core_catalog/bindings/audio.lm2#L5715):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_init_random(input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gasearch.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-356)

  Source: [liquid.h:10322](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10322) · [liquid.h:10323](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10323)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_76b6164353499601).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: chromosome_init_random](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10323)

- [`audio\dsp\chromosome_initf`](../../docs/core_catalog/bindings/audio.lm2#L11764)

  initialize chromosome on floating-point values

  **Call shape [`chromosome_initf`](../../docs/core_catalog/bindings/audio.lm2#L11764):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_initf(input__c input__v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gasearch.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-253)

  Source: [gasearch.c:252](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/optim/src/gasearch.c#L252) · [liquid.h:10310](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10310)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5d326d6322b3a846).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: chromosome_initf](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10311)

- [`audio\dsp\chromosome_mutate`](../../docs/core_catalog/bindings/audio.lm2#L11802)

  Mutates chromosome _c at _index

  **Call shape [`chromosome_mutate`](../../docs/core_catalog/bindings/audio.lm2#L11802):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_mutate(input__c input__index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gasearch.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-271)

  Source: [gasearch.c:270](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/optim/src/gasearch.c#L270) · [liquid.h:10313](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10313)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a5f3b1f272915e83).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: chromosome_mutate](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10314)

- [`audio\dsp\chromosome_print`](../../docs/core_catalog/bindings/audio.lm2#L5721)

  Print chromosome values to screen (binary representation)

  **Call shape [`chromosome_print`](../../docs/core_catalog/bindings/audio.lm2#L5721):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_print(input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gasearch.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-200)

  Source: [liquid.h:10297](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10297) · [liquid.h:10298](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10298)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e7941fccf7b6cd9e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: chromosome_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10298)

- [`audio\dsp\chromosome_printf`](../../docs/core_catalog/bindings/audio.lm2#L5727)

  Print chromosome values to screen (floating-point representation)

  **Call shape [`chromosome_printf`](../../docs/core_catalog/bindings/audio.lm2#L5727):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_printf(input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gasearch.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-218)

  Source: [liquid.h:10300](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10300) · [liquid.h:10301](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10301)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_308f5d3e6855fa8a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: chromosome_printf](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10301)

- [`audio\dsp\chromosome_reset`](../../docs/core_catalog/bindings/audio.lm2#L5733)

  clear chromosome (set traits to zero)

  **Call shape [`chromosome_reset`](../../docs/core_catalog/bindings/audio.lm2#L5733):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_reset(input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gasearch.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-229)

  Source: [gasearch.c:228](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/optim/src/gasearch.c#L228) · [liquid.h:10303](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10303)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6b834b56fad854e0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: chromosome_reset](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10304)

- [`audio\dsp\chromosome_value`](../../docs/core_catalog/bindings/audio.lm2#L11814)

  Returns integer representation of chromosome

  **Call shape [`chromosome_value`](../../docs/core_catalog/bindings/audio.lm2#L11814):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_value(input__c input__index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gasearch.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-374)

  Source: [liquid.h:10325](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10325) · [liquid.h:10326](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10326)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_01c1c0dfb9fba0ad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: chromosome_value](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10326)

- [`audio\dsp\chromosome_valuef`](../../docs/core_catalog/bindings/audio.lm2#L11790)

  Returns floating-point representation of chromosome

  **Call shape [`chromosome_valuef`](../../docs/core_catalog/bindings/audio.lm2#L11790):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_valuef(input__c input__index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gasearch.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-364)

  Source: [liquid.h:10329](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10329) · [liquid.h:10330](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10330)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fa01661c00d7d056).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: chromosome_valuef](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10330)

- [`audio\dsp\gasearch_create`](../../docs/core_catalog/bindings/audio.lm2#L15689)

  Create a simple gasearch object; parameters are specified internally _utility : chromosome fitness utility function

  **Call shape [`gasearch_create`](../../docs/core_catalog/bindings/audio.lm2#L15689):**

  ```lm2
  audio\dsp\liquid_dsp\gasearch_create(input__u input__userdata input__parent input__minmax)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gasearch.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-390)

  Source: [gasearch.c:385](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/optim/src/gasearch.c#L385) · [liquid.h:10339](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10339)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_29352d152dae95f3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: gasearch_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10344)

- [`audio\dsp\gasearch_create_advanced`](../../docs/core_catalog/bindings/audio.lm2#L15710)

  Create a gasearch object, specifying search parameters

  **Call shape [`gasearch_create_advanced`](../../docs/core_catalog/bindings/audio.lm2#L15710):**

  ```lm2
  audio\dsp\liquid_dsp\gasearch_create_advanced(input__utility input__userdata input__parent input__minmax input__population_size input__mutation_rate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gasearch.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-405)

  Source: [gasearch.c:398](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/optim/src/gasearch.c#L398) · [liquid.h:10349](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10349)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e35bd3226ebf1881).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: gasearch_create_advanced](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10356)

- [`audio\dsp\gasearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9389)

  Destroy a gasearch object

  **Call shape [`gasearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9389):**

  ```lm2
  audio\dsp\liquid_dsp\gasearch_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gasearch.c:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-472)

  Source: [gasearch.c:471](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/optim/src/gasearch.c#L471) · [liquid.h:10364](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10364)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_765cb2bf46b05db5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: gasearch_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10365)

- [`audio\dsp\gasearch_evolve`](../../docs/core_catalog/bindings/audio.lm2#L9395)

  Iterate over one evolution of the search algorithm

  **Call shape [`gasearch_evolve`](../../docs/core_catalog/bindings/audio.lm2#L9395):**

  ```lm2
  audio\dsp\liquid_dsp\gasearch_evolve(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gasearch.c:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-575)

  Source: [gasearch.c:574](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/optim/src/gasearch.c#L574) · [liquid.h:10390](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10390)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9ef1287f6804543f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: gasearch_evolve](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10391)

- [`audio\dsp\gasearch_getopt`](../../docs/core_catalog/bindings/audio.lm2#L15628)

  Get optimal chromosome

  **Call shape [`gasearch_getopt`](../../docs/core_catalog/bindings/audio.lm2#L15628):**

  ```lm2
  audio\dsp\liquid_dsp\gasearch_getopt(input__q input__c input__utility_opt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gasearch.c:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-614)

  Source: [gasearch.c:610](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/optim/src/gasearch.c#L610) · [liquid.h:10393](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10393)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d06a34aa2f482fe2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: gasearch_getopt](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10397)

- [`audio\dsp\gasearch_print`](../../docs/core_catalog/bindings/audio.lm2#L9401)

  Print search parameter internals

  **Call shape [`gasearch_print`](../../docs/core_catalog/bindings/audio.lm2#L9401):**

  ```lm2
  audio\dsp\liquid_dsp\gasearch_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gasearch.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-488)

  Source: [gasearch.c:487](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/optim/src/gasearch.c#L487) · [liquid.h:10367](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10367)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9bf159d9bad7157e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: gasearch_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10368)

- [`audio\dsp\gasearch_run`](../../docs/core_catalog/bindings/audio.lm2#L15656)

  Execute the search for a maximum number of iterations or target utility

  **Call shape [`gasearch_run`](../../docs/core_catalog/bindings/audio.lm2#L15656):**

  ```lm2
  audio\dsp\liquid_dsp\gasearch_run(input__q input__max_iterations input__target_utility)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gasearch.c:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-558)

  Source: [gasearch.c:554](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/optim/src/gasearch.c#L554) · [liquid.h:10382](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10382)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2ebd265335e861eb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: gasearch_run](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10386)

- [`audio\dsp\gasearch_set_mutation_rate`](../../docs/core_catalog/bindings/audio.lm2#L15641)

  Set mutation rate for gasearch object

  **Call shape [`gasearch_set_mutation_rate`](../../docs/core_catalog/bindings/audio.lm2#L15641):**

  ```lm2
  audio\dsp\liquid_dsp\gasearch_set_mutation_rate(input__q input__mutation_rate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gasearch.c:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-544)

  Source: [gasearch.c:543](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/optim/src/gasearch.c#L543) · [liquid.h:10370](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10370)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_13e6698285f35f65).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: gasearch_set_mutation_rate](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10371)

- [`audio\dsp\gasearch_set_population_size`](../../docs/core_catalog/bindings/audio.lm2#L15671)

  Set population/selection size

  **Call shape [`gasearch_set_population_size`](../../docs/core_catalog/bindings/audio.lm2#L15671):**

  ```lm2
  audio\dsp\liquid_dsp\gasearch_set_population_size(input__q input__population_size input__selection_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gasearch.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=en#line-504)

  Source: [gasearch.c:500](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/optim/src/gasearch.c#L500) · [liquid.h:10374](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10374)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_027dacff78d49925).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: gasearch_set_population_size](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10378)

<a id="family-dsp-gradient"></a>
### Gradient-based search

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_v`, `_num_parameters` | Mutable search-parameter vector and its length. |
| `_u`, `_utility`, `_userdata`, `_direction` | Objective function, its data and search direction. |
| `_g` | Computed gradient vector. |
| `_max_iterations`, `_target_utility` | Stopping criteria: iteration count and target objective. |

- [`audio\dsp\gradsearch_create`](../../docs/core_catalog/bindings/audio.lm2#L19541)

  Create a gradient search object _u : utility function pointer

  **Call shape [`gradsearch_create`](../../docs/core_catalog/bindings/audio.lm2#L19541):**

  ```lm2
  audio\dsp\liquid_dsp\gradsearch_create(input__userdata input__v input__num_parameters input__utility input__direction)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gradsearch.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgradsearch.c&lang=en#line-98)

  Source: [gradsearch.c:92](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/optim/src/gradsearch.c#L92) · [liquid.h:10177](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10177)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_718f0315d49916a6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: gradsearch_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10183)

- [`audio\dsp\gradsearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9642)

  Destroy a gradsearch object

  **Call shape [`gradsearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9642):**

  ```lm2
  audio\dsp\liquid_dsp\gradsearch_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gradsearch.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgradsearch.c&lang=en#line-126)

  Source: [liquid.h:10189](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10189) · [liquid.h:10190](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10190)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d48ab9b984391b79).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: gradsearch_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10190)

- [`audio\dsp\gradsearch_execute`](../../docs/core_catalog/bindings/audio.lm2#L15882)

  Execute the search for multiple iterations until stopping criteria are met

  **Call shape [`gradsearch_execute`](../../docs/core_catalog/bindings/audio.lm2#L15882):**

  ```lm2
  audio\dsp\liquid_dsp\gradsearch_execute(input__q input__max_iterations input__target_utility)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gradsearch.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgradsearch.c&lang=en#line-218)

  Source: [gradsearch.c:216](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/optim/src/gradsearch.c#L216) · [liquid.h:10198](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10198)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0353b1db4778515c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: gradsearch_execute](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10202)

- [`audio\dsp\gradsearch_print`](../../docs/core_catalog/bindings/audio.lm2#L9648)

  Prints current status of search

  **Call shape [`gradsearch_print`](../../docs/core_catalog/bindings/audio.lm2#L9648):**

  ```lm2
  audio\dsp\liquid_dsp\gradsearch_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gradsearch.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgradsearch.c&lang=en#line-136)

  Source: [gradsearch.c:135](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/optim/src/gradsearch.c#L135) · [liquid.h:10192](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10192)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f653b3474fc45b69).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: gradsearch_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10193)

- [`audio\dsp\gradsearch_step`](../../docs/core_catalog/bindings/audio.lm2#L9633)

  Iterate one single step, returning the current utility

  **Call shape [`gradsearch_step`](../../docs/core_catalog/bindings/audio.lm2#L9633):**

  ```lm2
  audio\dsp\liquid_dsp\gradsearch_step(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gradsearch.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgradsearch.c&lang=en#line-163)

  Source: [liquid.h:10195](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10195) · [liquid.h:10196](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10196)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0ea29c50e10756b2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: gradsearch_step](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10196)

- [`audio\dsp\qnsearch_create`](../../docs/core_catalog/bindings/audio.lm2#L19523)

  Create a simple qnsearch object; parameters are specified internally _get_utility : utility function pointer

  **Call shape [`qnsearch_create`](../../docs/core_catalog/bindings/audio.lm2#L19523):**

  ```lm2
  audio\dsp\liquid_dsp\qnsearch_create(input__userdata input__v input__num_parameters input__u input__direction)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qnsearch.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqnsearch.c&lang=en#line-69)

  Source: [qnsearch.c:68](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/optim/src/qnsearch.c#L68) · [liquid.h:10239](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10239)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3f932a6d86775346).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qnsearch_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10245)

- [`audio\dsp\qnsearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29898)

  Destroy a qnsearch object

  **Call shape [`qnsearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29898):**

  ```lm2
  audio\dsp\liquid_dsp\qnsearch_destroy(input__g)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qnsearch.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqnsearch.c&lang=en#line-108)

  Source: [liquid.h:10251](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10251) · [liquid.h:10252](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10252)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7ffb76280af57f9e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qnsearch_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10252)

- [`audio\dsp\qnsearch_execute`](../../docs/core_catalog/bindings/audio.lm2#L19168)

  Execute the search for multiple iterations until stopping criteria are met

  **Call shape [`qnsearch_execute`](../../docs/core_catalog/bindings/audio.lm2#L19168):**

  ```lm2
  audio\dsp\liquid_dsp\qnsearch_execute(input__q input__max_iterations input__target_utility)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qnsearch.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqnsearch.c&lang=en#line-201)

  Source: [liquid.h:10263](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10263) · [liquid.h:10267](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10267)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_63282b56b529181b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qnsearch_execute](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10267)

- [`audio\dsp\qnsearch_print`](../../docs/core_catalog/bindings/audio.lm2#L29904)

  Prints current status of search

  **Call shape [`qnsearch_print`](../../docs/core_catalog/bindings/audio.lm2#L29904):**

  ```lm2
  audio\dsp\liquid_dsp\qnsearch_print(input__g)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qnsearch.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqnsearch.c&lang=en#line-121)

  Source: [liquid.h:10254](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10254) · [liquid.h:10255](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10255)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6f2d1c7838ff5316).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qnsearch_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10255)

- [`audio\dsp\qnsearch_reset`](../../docs/core_catalog/bindings/audio.lm2#L29910)

  Resets internal state

  **Call shape [`qnsearch_reset`](../../docs/core_catalog/bindings/audio.lm2#L29910):**

  ```lm2
  audio\dsp\liquid_dsp\qnsearch_reset(input__g)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qnsearch.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqnsearch.c&lang=en#line-133)

  Source: [liquid.h:10257](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10257) · [liquid.h:10258](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10258)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2ff1c8464dbe6e8b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qnsearch_reset](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10258)

- [`audio\dsp\qnsearch_step`](../../docs/core_catalog/bindings/audio.lm2#L29916)

  Iterate one single step, returning the current utility

  **Call shape [`qnsearch_step`](../../docs/core_catalog/bindings/audio.lm2#L29916):**

  ```lm2
  audio\dsp\liquid_dsp\qnsearch_step(input__g)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qnsearch.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqnsearch.c&lang=en#line-149)

  Source: [liquid.h:10260](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10260) · [liquid.h:10261](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10261)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1ebf5d099a40c097).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qnsearch_step](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10261)

<a id="family-dsp-test-objectives"></a>
### Search benchmark functions

| Arguments | Meaning and use |
| --- | --- |
| `_v`, `_n` | Vector of `_n` parameters for the test objective. |
| `_userdata` | Data passed to the objective by the calling algorithm. |

- [`audio\dsp\liquid_multimodal`](../../docs/core_catalog/bindings/audio.lm2#L19488)

  n-dimensional multimodal utility function (minimum at _v = {0,0,0...}

  **Call shape [`liquid_multimodal`](../../docs/core_catalog/bindings/audio.lm2#L19488):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_multimodal(input__userdata input__v input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [utilities.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Futilities.c&lang=en#line-81)

  Source: [utilities.c:77](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/optim/src/utilities.c#L77) · [liquid.h:10154](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10154)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a256ca722ef5a9f2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_multimodal](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10158)

- [`audio\dsp\liquid_rosenbrock`](../../docs/core_catalog/bindings/audio.lm2#L19496)

  n-dimensional Rosenbrock utility function (minimum at _v = {1,1,1...}

  **Call shape [`liquid_rosenbrock`](../../docs/core_catalog/bindings/audio.lm2#L19496):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_rosenbrock(input__userdata input__v input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [utilities.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Futilities.c&lang=en#line-32)

  Source: [utilities.c:31](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/optim/src/utilities.c#L31) · [liquid.h:10138](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10138)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cf40c698549ba71e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_rosenbrock](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10142)

- [`audio\dsp\liquid_spiral`](../../docs/core_catalog/bindings/audio.lm2#L19504)

  n-dimensional spiral utility function (minimum at _v = {0,0,0...}

  **Call shape [`liquid_spiral`](../../docs/core_catalog/bindings/audio.lm2#L19504):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_spiral(input__userdata input__v input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [utilities.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Futilities.c&lang=en#line-108)

  Source: [utilities.c:104](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/optim/src/utilities.c#L104) · [liquid.h:10162](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10162)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f3eeffc2015a3c50).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_spiral](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10166)

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
