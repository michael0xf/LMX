# Optimization and genetic algorithms

Optimization and genetic algorithms — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

An optimizer stores a current candidate and search settings. Provide an objective, perform individual steps or a complete run, then read the resulting parameters. A genetic algorithm additionally uses a population, selection and mutation.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | Streaming filters, modulation, resampling and signal-processing primitives. |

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

- [`audio\dsp\optim_threshold_switch`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43801)
- [`audio\dsp\optim_sort`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43786) — sort candidate values by index
- [`audio\dsp\qs1dsearch_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46271)
- [`audio\dsp\qs1dsearch_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46283)
- [`audio\dsp\qs1dsearch_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46297)
- [`audio\dsp\qs1dsearch_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46309)
- [`audio\dsp\qs1dsearch_get_num_steps`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46321)
- [`audio\dsp\qs1dsearch_get_opt_u`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46333)
- [`audio\dsp\qs1dsearch_get_opt_v`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46345)
- [`audio\dsp\qs1dsearch_init`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46357)
- [`audio\dsp\qs1dsearch_init_bounds`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46370)
- [`audio\dsp\qs1dsearch_init_direction`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46384)
- [`audio\dsp\qs1dsearch_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46398)
- [`audio\dsp\qs1dsearch_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46410)
- [`audio\dsp\qs1dsearch_step`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46422)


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

- [`audio\dsp\chromosome_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24268) — copy existing chromosomes' internal traits (all other internal parameters must be equal)
- [`audio\dsp\chromosome_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24281) — create a chromosome object, variable bits/trait
- [`audio\dsp\chromosome_create_basic`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24294) — create a chromosome object, all traits same resolution
- [`audio\dsp\chromosome_create_clone`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24307) — create a chromosome object, cloning a parent
- [`audio\dsp\chromosome_crossover`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24319) — Resulting chromosome _c is a crossover of parents _p1 and _p2 at _threshold
- [`audio\dsp\chromosome_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24334) — Destroy a chromosome object
- [`audio\dsp\chromosome_get_num_traits`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24346) — get number of traits in chromosome
- [`audio\dsp\chromosome_init`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24358) — initialize chromosome on integer values
- [`audio\dsp\chromosome_init_random`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24371) — Initializes chromosome to random value
- [`audio\dsp\chromosome_initf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24383) — initialize chromosome on floating-point values
- [`audio\dsp\chromosome_mutate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24396) — Mutates chromosome _c at _index
- [`audio\dsp\chromosome_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24409) — Print chromosome values to screen (binary representation)
- [`audio\dsp\chromosome_printf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24421) — Print chromosome values to screen (floating-point representation)
- [`audio\dsp\chromosome_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24433) — clear chromosome (set traits to zero)
- [`audio\dsp\chromosome_value`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24445)
- [`audio\dsp\chromosome_valuef`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24458)
- [`audio\dsp\gasearch_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L33451) — Create a simple gasearch object; parameters are specified internally
- [`audio\dsp\gasearch_create_advanced`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L33466) — Create a gasearch object, specifying search parameters
- [`audio\dsp\gasearch_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L33483) — Destroy a gasearch object
- [`audio\dsp\gasearch_evolve`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L33495) — Iterate over one evolution of the search algorithm
- [`audio\dsp\gasearch_getopt`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L33507)
- [`audio\dsp\gasearch_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L33521) — Print search parameter internals
- [`audio\dsp\gasearch_run`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L33533) — Execute the search for a maximum number of iterations or target utility
- [`audio\dsp\gasearch_set_mutation_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L33547) — Set mutation rate for gasearch object
- [`audio\dsp\gasearch_set_population_size`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L33560) — Set population/selection size


<a id="family-dsp-gradient"></a>
### Gradient-based search

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_v`, `_num_parameters` | Mutable search-parameter vector and its length. |
| `_u`, `_utility`, `_userdata`, `_direction` | Objective function, its data and search direction. |
| `_g` | Computed gradient vector. |
| `_max_iterations`, `_target_utility` | Stopping criteria: iteration count and target objective. |

- [`audio\dsp\gradsearch_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34060) — Create a gradient search object
- [`audio\dsp\gradsearch_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34076) — Destroy a gradsearch object
- [`audio\dsp\gradsearch_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34088) — Execute the search for multiple iterations until stopping criteria are met
- [`audio\dsp\gradsearch_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34102) — Prints current status of search
- [`audio\dsp\gradsearch_step`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34114) — Iterate one single step, returning the current utility
- [`audio\dsp\qnsearch_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45635) — Create a simple qnsearch object; parameters are specified internally
- [`audio\dsp\qnsearch_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45651) — Destroy a qnsearch object
- [`audio\dsp\qnsearch_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45663) — Execute the search for multiple iterations until stopping criteria are met
- [`audio\dsp\qnsearch_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45677) — Prints current status of search
- [`audio\dsp\qnsearch_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45689)
- [`audio\dsp\qnsearch_step`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45701) — Iterate one single step, returning the current utility


<a id="family-dsp-test-objectives"></a>
### Search benchmark functions

| Arguments | Meaning and use |
| --- | --- |
| `_v`, `_n` | Vector of `_n` parameters for the test objective. |
| `_userdata` | Data passed to the objective by the calling algorithm. |

- [`audio\dsp\liquid_multimodal`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L38315) — n-dimensional multimodal utility function (minimum at _v = {0,0,0...}
- [`audio\dsp\liquid_rosenbrock`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L38617) — n-dimensional Rosenbrock utility function (minimum at _v = {1,1,1...}
- [`audio\dsp\liquid_spiral`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L38669) — n-dimensional spiral utility function (minimum at _v = {0,0,0...}


[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
