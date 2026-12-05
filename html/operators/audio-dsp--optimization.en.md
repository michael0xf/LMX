# Optimization and genetic algorithms

Optimization and genetic algorithms — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Group: `audio\dsp`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | [Catalog](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx) |

<a id="purpose-optimization"></a>
## Optimization and genetic algorithms

- [`audio\dsp\chromosome_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L653) — copy existing chromosomes' internal traits (all other internal parameters must be equal)
- [`audio\dsp\chromosome_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L654) — create a chromosome object, variable bits/trait
- [`audio\dsp\chromosome_create_basic`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L655) — create a chromosome object, all traits same resolution
- [`audio\dsp\chromosome_create_clone`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L656) — create a chromosome object, cloning a parent
- [`audio\dsp\chromosome_crossover`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L657) — Resulting chromosome _c is a crossover of parents _p1 and _p2 at _threshold
- [`audio\dsp\chromosome_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L658) — Destroy a chromosome object
- [`audio\dsp\chromosome_get_num_traits`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L659) — get number of traits in chromosome
- [`audio\dsp\chromosome_init`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L660) — initialize chromosome on integer values
- [`audio\dsp\chromosome_init_random`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L661) — Initializes chromosome to random value
- [`audio\dsp\chromosome_initf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L662) — initialize chromosome on floating-point values
- [`audio\dsp\chromosome_mutate`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L663) — Mutates chromosome _c at _index
- [`audio\dsp\chromosome_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L664) — Print chromosome values to screen (binary representation)
- [`audio\dsp\chromosome_printf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L665) — Print chromosome values to screen (floating-point representation)
- [`audio\dsp\chromosome_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L666) — clear chromosome (set traits to zero)
- [`audio\dsp\chromosome_value`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L667)
- [`audio\dsp\chromosome_valuef`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L668)
- [`audio\dsp\gasearch_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1360) — Create a simple gasearch object; parameters are specified internally
- [`audio\dsp\gasearch_create_advanced`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1361) — Create a gasearch object, specifying search parameters
- [`audio\dsp\gasearch_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1362) — Destroy a gasearch object
- [`audio\dsp\gasearch_evolve`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1363) — Iterate over one evolution of the search algorithm
- [`audio\dsp\gasearch_getopt`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1364)
- [`audio\dsp\gasearch_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1365) — Print search parameter internals
- [`audio\dsp\gasearch_run`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1366) — Execute the search for a maximum number of iterations or target utility
- [`audio\dsp\gasearch_set_mutation_rate`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1367) — Set mutation rate for gasearch object
- [`audio\dsp\gasearch_set_population_size`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1368) — Set population/selection size
- [`audio\dsp\gradsearch_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1408) — Create a gradient search object
- [`audio\dsp\gradsearch_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1409) — Destroy a gradsearch object
- [`audio\dsp\gradsearch_execute`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1410) — Execute the search for multiple iterations until stopping criteria are met
- [`audio\dsp\gradsearch_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1411) — Prints current status of search
- [`audio\dsp\gradsearch_step`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1412) — Iterate one single step, returning the current utility
- [`audio\dsp\liquid_multimodal`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1733) — n-dimensional multimodal utility function (minimum at _v = {0,0,0...}
- [`audio\dsp\liquid_rosenbrock`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1756) — n-dimensional Rosenbrock utility function (minimum at _v = {1,1,1...}
- [`audio\dsp\liquid_spiral`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1760) — n-dimensional spiral utility function (minimum at _v = {0,0,0...}
- [`audio\dsp\qnsearch_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2276) — Create a simple qnsearch object; parameters are specified internally
- [`audio\dsp\qnsearch_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2277) — Destroy a qnsearch object
- [`audio\dsp\qnsearch_execute`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2278) — Execute the search for multiple iterations until stopping criteria are met
- [`audio\dsp\qnsearch_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2279) — Prints current status of search
- [`audio\dsp\qnsearch_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2280)
- [`audio\dsp\qnsearch_step`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2281) — Iterate one single step, returning the current utility
- [`audio\dsp\qs1dsearch_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2326)
- [`audio\dsp\qs1dsearch_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2327)
- [`audio\dsp\qs1dsearch_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2328)
- [`audio\dsp\qs1dsearch_execute`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2329)
- [`audio\dsp\qs1dsearch_get_num_steps`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2330)
- [`audio\dsp\qs1dsearch_get_opt_u`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2331)
- [`audio\dsp\qs1dsearch_get_opt_v`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2332)
- [`audio\dsp\qs1dsearch_init`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2333)
- [`audio\dsp\qs1dsearch_init_bounds`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2334)
- [`audio\dsp\qs1dsearch_init_direction`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2335)
- [`audio\dsp\qs1dsearch_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2336)
- [`audio\dsp\qs1dsearch_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2337)
- [`audio\dsp\qs1dsearch_step`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2338)

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
