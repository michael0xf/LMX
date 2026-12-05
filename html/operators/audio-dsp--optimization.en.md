# Optimization and genetic algorithms

Optimization and genetic algorithms — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

An optimizer stores a current candidate and search settings. Provide an objective, perform individual steps or a complete run, then read the resulting parameters. A genetic algorithm additionally uses a population, selection and mutation.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L5157) | Streaming filters, modulation, resampling and signal-processing primitives. |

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

- [`audio\dsp\optim_threshold_switch`](../../docs/core_catalog/bindings/audio.lm2#L47729)
- [`audio\dsp\optim_sort`](../../docs/core_catalog/bindings/audio.lm2#L47728) — sort candidate values by index
- [`audio\dsp\qs1dsearch_copy`](../../docs/core_catalog/bindings/audio.lm2#L47913)
- [`audio\dsp\qs1dsearch_create`](../../docs/core_catalog/bindings/audio.lm2#L47914)
- [`audio\dsp\qs1dsearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47915)
- [`audio\dsp\qs1dsearch_execute`](../../docs/core_catalog/bindings/audio.lm2#L47916)
- [`audio\dsp\qs1dsearch_get_num_steps`](../../docs/core_catalog/bindings/audio.lm2#L47917)
- [`audio\dsp\qs1dsearch_get_opt_u`](../../docs/core_catalog/bindings/audio.lm2#L47918)
- [`audio\dsp\qs1dsearch_get_opt_v`](../../docs/core_catalog/bindings/audio.lm2#L47919)
- [`audio\dsp\qs1dsearch_init`](../../docs/core_catalog/bindings/audio.lm2#L47920)
- [`audio\dsp\qs1dsearch_init_bounds`](../../docs/core_catalog/bindings/audio.lm2#L47921)
- [`audio\dsp\qs1dsearch_init_direction`](../../docs/core_catalog/bindings/audio.lm2#L47922)
- [`audio\dsp\qs1dsearch_print`](../../docs/core_catalog/bindings/audio.lm2#L47923)
- [`audio\dsp\qs1dsearch_reset`](../../docs/core_catalog/bindings/audio.lm2#L47924)
- [`audio\dsp\qs1dsearch_step`](../../docs/core_catalog/bindings/audio.lm2#L47925)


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

- [`audio\dsp\chromosome_copy`](../../docs/core_catalog/bindings/audio.lm2#L46265) — copy existing chromosomes' internal traits (all other internal parameters must be equal)
- [`audio\dsp\chromosome_create`](../../docs/core_catalog/bindings/audio.lm2#L46266) — create a chromosome object, variable bits/trait
- [`audio\dsp\chromosome_create_basic`](../../docs/core_catalog/bindings/audio.lm2#L46267) — create a chromosome object, all traits same resolution
- [`audio\dsp\chromosome_create_clone`](../../docs/core_catalog/bindings/audio.lm2#L46268) — create a chromosome object, cloning a parent
- [`audio\dsp\chromosome_crossover`](../../docs/core_catalog/bindings/audio.lm2#L46269) — Resulting chromosome _c is a crossover of parents _p1 and _p2 at _threshold
- [`audio\dsp\chromosome_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46270) — Destroy a chromosome object
- [`audio\dsp\chromosome_get_num_traits`](../../docs/core_catalog/bindings/audio.lm2#L46271) — get number of traits in chromosome
- [`audio\dsp\chromosome_init`](../../docs/core_catalog/bindings/audio.lm2#L46272) — initialize chromosome on integer values
- [`audio\dsp\chromosome_init_random`](../../docs/core_catalog/bindings/audio.lm2#L46273) — Initializes chromosome to random value
- [`audio\dsp\chromosome_initf`](../../docs/core_catalog/bindings/audio.lm2#L46274) — initialize chromosome on floating-point values
- [`audio\dsp\chromosome_mutate`](../../docs/core_catalog/bindings/audio.lm2#L46275) — Mutates chromosome _c at _index
- [`audio\dsp\chromosome_print`](../../docs/core_catalog/bindings/audio.lm2#L46276) — Print chromosome values to screen (binary representation)
- [`audio\dsp\chromosome_printf`](../../docs/core_catalog/bindings/audio.lm2#L46277) — Print chromosome values to screen (floating-point representation)
- [`audio\dsp\chromosome_reset`](../../docs/core_catalog/bindings/audio.lm2#L46278) — clear chromosome (set traits to zero)
- [`audio\dsp\chromosome_value`](../../docs/core_catalog/bindings/audio.lm2#L46279)
- [`audio\dsp\chromosome_valuef`](../../docs/core_catalog/bindings/audio.lm2#L46280)
- [`audio\dsp\gasearch_create`](../../docs/core_catalog/bindings/audio.lm2#L46968) — Create a simple gasearch object; parameters are specified internally
- [`audio\dsp\gasearch_create_advanced`](../../docs/core_catalog/bindings/audio.lm2#L46969) — Create a gasearch object, specifying search parameters
- [`audio\dsp\gasearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46970) — Destroy a gasearch object
- [`audio\dsp\gasearch_evolve`](../../docs/core_catalog/bindings/audio.lm2#L46971) — Iterate over one evolution of the search algorithm
- [`audio\dsp\gasearch_getopt`](../../docs/core_catalog/bindings/audio.lm2#L46972)
- [`audio\dsp\gasearch_print`](../../docs/core_catalog/bindings/audio.lm2#L46973) — Print search parameter internals
- [`audio\dsp\gasearch_run`](../../docs/core_catalog/bindings/audio.lm2#L46974) — Execute the search for a maximum number of iterations or target utility
- [`audio\dsp\gasearch_set_mutation_rate`](../../docs/core_catalog/bindings/audio.lm2#L46975) — Set mutation rate for gasearch object
- [`audio\dsp\gasearch_set_population_size`](../../docs/core_catalog/bindings/audio.lm2#L46976) — Set population/selection size


<a id="family-dsp-gradient"></a>
### Gradient-based search

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_v`, `_num_parameters` | Mutable search-parameter vector and its length. |
| `_u`, `_utility`, `_userdata`, `_direction` | Objective function, its data and search direction. |
| `_g` | Computed gradient vector. |
| `_max_iterations`, `_target_utility` | Stopping criteria: iteration count and target objective. |

- [`audio\dsp\gradsearch_create`](../../docs/core_catalog/bindings/audio.lm2#L47015) — Create a gradient search object
- [`audio\dsp\gradsearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47016) — Destroy a gradsearch object
- [`audio\dsp\gradsearch_execute`](../../docs/core_catalog/bindings/audio.lm2#L47017) — Execute the search for multiple iterations until stopping criteria are met
- [`audio\dsp\gradsearch_print`](../../docs/core_catalog/bindings/audio.lm2#L47018) — Prints current status of search
- [`audio\dsp\gradsearch_step`](../../docs/core_catalog/bindings/audio.lm2#L47019) — Iterate one single step, returning the current utility
- [`audio\dsp\qnsearch_create`](../../docs/core_catalog/bindings/audio.lm2#L47863) — Create a simple qnsearch object; parameters are specified internally
- [`audio\dsp\qnsearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47864) — Destroy a qnsearch object
- [`audio\dsp\qnsearch_execute`](../../docs/core_catalog/bindings/audio.lm2#L47865) — Execute the search for multiple iterations until stopping criteria are met
- [`audio\dsp\qnsearch_print`](../../docs/core_catalog/bindings/audio.lm2#L47866) — Prints current status of search
- [`audio\dsp\qnsearch_reset`](../../docs/core_catalog/bindings/audio.lm2#L47867)
- [`audio\dsp\qnsearch_step`](../../docs/core_catalog/bindings/audio.lm2#L47868) — Iterate one single step, returning the current utility


<a id="family-dsp-test-objectives"></a>
### Search benchmark functions

| Arguments | Meaning and use |
| --- | --- |
| `_v`, `_n` | Vector of `_n` parameters for the test objective. |
| `_userdata` | Data passed to the objective by the calling algorithm. |

- [`audio\dsp\liquid_multimodal`](../../docs/core_catalog/bindings/audio.lm2#L47330) — n-dimensional multimodal utility function (minimum at _v = {0,0,0...}
- [`audio\dsp\liquid_rosenbrock`](../../docs/core_catalog/bindings/audio.lm2#L47353) — n-dimensional Rosenbrock utility function (minimum at _v = {1,1,1...}
- [`audio\dsp\liquid_spiral`](../../docs/core_catalog/bindings/audio.lm2#L47357) — n-dimensional spiral utility function (minimum at _v = {0,0,0...}


[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
