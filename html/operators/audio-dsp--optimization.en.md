# Optimization and genetic algorithms

Optimization and genetic algorithms — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Group: `audio\dsp`.

An optimizer stores a current candidate and search settings. Provide an objective, perform individual steps or a complete run, then read the resulting parameters. A genetic algorithm additionally uses a population, selection and mutation.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | Streaming filters, modulation, resampling and signal-processing primitives. |

<a id="purpose-optimization"></a>
## Optimization and genetic algorithms


<a id="family-dsp-search1d"></a>
### One-dimensional search

- `audio\dsp\optim_threshold_switch`
- `audio\dsp\optim_sort` — sort candidate values by index
- `audio\dsp\qs1dsearch_copy`
- `audio\dsp\qs1dsearch_create`
- `audio\dsp\qs1dsearch_destroy`
- `audio\dsp\qs1dsearch_execute`
- `audio\dsp\qs1dsearch_get_num_steps`
- `audio\dsp\qs1dsearch_get_opt_u`
- `audio\dsp\qs1dsearch_get_opt_v`
- `audio\dsp\qs1dsearch_init`
- `audio\dsp\qs1dsearch_init_bounds`
- `audio\dsp\qs1dsearch_init_direction`
- `audio\dsp\qs1dsearch_print`
- `audio\dsp\qs1dsearch_reset`
- `audio\dsp\qs1dsearch_step`


<a id="family-dsp-genetic"></a>
### Genetic search

- `audio\dsp\chromosome_copy` — copy existing chromosomes' internal traits (all other internal parameters must be equal)
- `audio\dsp\chromosome_create` — create a chromosome object, variable bits/trait
- `audio\dsp\chromosome_create_basic` — create a chromosome object, all traits same resolution
- `audio\dsp\chromosome_create_clone` — create a chromosome object, cloning a parent
- `audio\dsp\chromosome_crossover` — Resulting chromosome _c is a crossover of parents _p1 and _p2 at _threshold
- `audio\dsp\chromosome_destroy` — Destroy a chromosome object
- `audio\dsp\chromosome_get_num_traits` — get number of traits in chromosome
- `audio\dsp\chromosome_init` — initialize chromosome on integer values
- `audio\dsp\chromosome_init_random` — Initializes chromosome to random value
- `audio\dsp\chromosome_initf` — initialize chromosome on floating-point values
- `audio\dsp\chromosome_mutate` — Mutates chromosome _c at _index
- `audio\dsp\chromosome_print` — Print chromosome values to screen (binary representation)
- `audio\dsp\chromosome_printf` — Print chromosome values to screen (floating-point representation)
- `audio\dsp\chromosome_reset` — clear chromosome (set traits to zero)
- `audio\dsp\chromosome_value`
- `audio\dsp\chromosome_valuef`
- `audio\dsp\gasearch_create` — Create a simple gasearch object; parameters are specified internally
- `audio\dsp\gasearch_create_advanced` — Create a gasearch object, specifying search parameters
- `audio\dsp\gasearch_destroy` — Destroy a gasearch object
- `audio\dsp\gasearch_evolve` — Iterate over one evolution of the search algorithm
- `audio\dsp\gasearch_getopt`
- `audio\dsp\gasearch_print` — Print search parameter internals
- `audio\dsp\gasearch_run` — Execute the search for a maximum number of iterations or target utility
- `audio\dsp\gasearch_set_mutation_rate` — Set mutation rate for gasearch object
- `audio\dsp\gasearch_set_population_size` — Set population/selection size


<a id="family-dsp-gradient"></a>
### Gradient-based search

- `audio\dsp\gradsearch_create` — Create a gradient search object
- `audio\dsp\gradsearch_destroy` — Destroy a gradsearch object
- `audio\dsp\gradsearch_execute` — Execute the search for multiple iterations until stopping criteria are met
- `audio\dsp\gradsearch_print` — Prints current status of search
- `audio\dsp\gradsearch_step` — Iterate one single step, returning the current utility
- `audio\dsp\qnsearch_create` — Create a simple qnsearch object; parameters are specified internally
- `audio\dsp\qnsearch_destroy` — Destroy a qnsearch object
- `audio\dsp\qnsearch_execute` — Execute the search for multiple iterations until stopping criteria are met
- `audio\dsp\qnsearch_print` — Prints current status of search
- `audio\dsp\qnsearch_reset`
- `audio\dsp\qnsearch_step` — Iterate one single step, returning the current utility


<a id="family-dsp-test-objectives"></a>
### Search benchmark functions

- `audio\dsp\liquid_multimodal` — n-dimensional multimodal utility function (minimum at _v = {0,0,0...}
- `audio\dsp\liquid_rosenbrock` — n-dimensional Rosenbrock utility function (minimum at _v = {1,1,1...}
- `audio\dsp\liquid_spiral` — n-dimensional spiral utility function (minimum at _v = {0,0,0...}


[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
