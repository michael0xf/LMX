# Source evidence for the native bindings

The executable adapter bodies are the `.lm2` files directly under `bindings/`.
They declare native arguments and results and call the selected `c.*` entry.
Their C declaration facts are under `bindings/native/`; their method guides are
under `bindings/help/`.

This directory retains the source material used to generate and review those
adapters:

- `catalog/` preserves the original C declarations, source positions, conditional
  variants, selected build profiles and stable API identities.
- `plans/` preserves the earlier ABI analysis, including callback shapes,
  argument direction, ownership questions and unresolved source facts.

These tables are generation inputs. An adapter call does not load them, look up
an API by its `capi_` identity, construct a `CallRequest` or invoke `BridgeLower`.
The route strings in the retained plans describe the preceding bridge draft;
the current source paths and native availability are recorded in
[`../index.json.gz`](../index.json.gz).

The `capi_` identity remains useful for tracing the same declaration through its
source record, generated native facts and documentation. It is neither a memory
address nor a runtime operation number. The compact table encoding is described
in [the catalogue format](../../CATALOG_FORMAT.ru.md).

Relocation preserves the source-table bytes. Reclassification requires evidence
from the actual header, implementation or selected build profile; an unavailable
local build alone does not authorize deleting a source declaration.
