# Historical machine seed: bounded progress tracing

This diagnostic path uses the pinned `722b30dce0a9c71027494dffa232bb2bbf60c8a8`
frontend, with the already recorded pointer-truth normalization. It is separate
from the maintained frontend and from current-language acceptance. Its purpose
is to locate time spent in one recovery translation before considering any
performance repair.

## Prepare or build

The existing recovery directory must contain its successful `receipt.json`,
frozen `src` and `headers`, B0 `l1trans`, `l2_libc.c`, and original B0 includes.
A fresh run of `probe_historical_machine_seed.py --normalize-pointer-truth`
provides these inputs. A previously recorded successful
`optimize-receipt.json` is also accepted, but is not a prerequisite.
From the repository root:

```sh
python3 dev/linux_bootstrap/seed_recovery/prepare_trace_seed.py \
  --base build/linux_seed_recovery/snapshot_722b03 \
  --out build/linux_seed_recovery/snapshot_722b_trace02 \
  --build
```

Omit `--build` to prepare only. Every invocation needs a new output directory.
The optional build runs precisely two commands: historical B0 translates the
instrumented L1 source to C; GCC compiles it with `-O2 -fno-strict-aliasing`.
For a fresh base, the GCC command is the successful `build_frontend` command
in its receipt with those explicit optimization flags. The trace receipt
identifies which recorded command supplied the compiler and other arguments.
The result is `l2trans-trace-O2`. The script never starts a target L2 translation.
It hashes frozen inputs before and after and writes exact commands, hook locations
in the original source, and output hashes to `trace-receipt.json`.

The fresh-base route was executed in `build/linux_seed_recovery/repro_722b01`
and `repro_trace01`. The traced executable regenerated the small machine probe
with exactly the same L1 body bytes as the baseline executable; the actual
comparison is in `repro_trace01/source-reproduction-probe/receipt.json`.

To diagnose a target, substitute this executable for the producer in that
target's recorded invocation, retaining the input spelling, working directory,
environment and all export options, and choose fresh output/header paths. Keep
stderr in its own live log. The trace consists only of `fprintf(stderr, ...)`
and `fflush(stderr)` pairs; removing the 49 inserted pairs must recover the
original normalized L1 source byte for byte. No extra lookup, cache, phase skip,
short-circuit rewrite or change to the target output is part of tracing.

## Original hook locations

Line numbers below refer to the reviewed recovery `src/l2src/l2trans.lm1`
(SHA256 `4dba97dc5c6c1fdeaa7bc0c295d0be705498712cf9333d45132cd8d3f814b314`).
The receipt contains precise line numbers for every inserted pair.

| Original definition | Start line | Trace observation |
| --- | ---: | --- |
| `l2_translate` | 7183 | P0 parse, source tables/parts, unit analysis, emission |
| `l2_translate_unit` | 6876 | Analysis boundary after declarations have been collected |
| `l2_collect_method` | 34752 | Method collection, before and after its existing body collector |
| `l2_collect_asgn_method` | 17252 | Repeated per-method binding scans |
| `l2_parse_unit` | 39083 | Binding, dynamic locals, PAP, M2, each CHECK method, closing passes, signature interning |
| `l2_m2_method` | 37371 | Each closure body pass |
| `l2_m2_effects` | 37519 | Each effects fixed-point iteration |
| `l2_emit_machine_module` | 45300 | Validation and each machine method emission |
| `l2_machine_validate` | 45238 | Each validation method |

Indexes are printed as integers alongside method/own/namespace counts. Source
names are length-delimited parser text, so the trace does not pass them to `%s`.
An absent `.done` can mean an early diagnostic return or an unfinished phase;
read the ordinary diagnostic and process status before interpreting it.

## Why a broad joined unit can be expensive

The historical frontend performs common semantic analysis before selecting
machine emission. Its `l2_parse_unit` runs repeated declaration scans and M2
closure for the complete unit. `l2_m2_effects` iterates a method-by-method edge
matrix to a fixed point and unions slot sets on relevant edges. Several name
lookups (`l2_find_method`, `l2_own_find`, source-visible binding lookup) scan shared
method or own arrays. Predef documents are parsed once by `l2_snap_document`,
but `_has_type`, `_has_function` and `_result_ty` still scan their trees on
individual queries. Joining unrelated methods therefore increases work on many
otherwise local queries. Byte count alone is a poor predictor: long declaration
strings contribute bytes without adding the same number of semantic nodes.

There is also a precise late-stage invariant: `l2_machine_validate` calls
`l2_m_machine(i)` in the condition of its whole-unit own-row loop. That query
walks the root fields to recognize the same method on each iteration. With M
methods, O own rows and R root fields, this portion can perform order M×O×R
work. Its inner validation reads types and returns on refusal; it does not
change method `i`, method membership, the selected OS branch, or source-root
identity. Computing that membership once per outer method is a local candidate
repair, reducing this portion to order M×(O+R).

The tool writes the exact candidate as `validation-hoist.PROPOSAL.patch`.
It does **not** apply or validate the proposal. Preserve ordinary diagnostics
and compare accepted generated output before using any separately repaired seed.
This is not a proposal to disable common analysis or current `--graph` routes.

The full joined tool attempt contained 421 `fn` and 3 `sub` declarations in
1,260,476 source bytes. The observed O0/O2 attempts ultimately stopped with the
same located unsupported-cast diagnostic during CHECK. Thus their earlier zero
output was not evidence of a hang, and the later validation loop cannot explain
that specific elapsed time. Machine output files are opened only after both
analysis and machine validation; zero output before then is expected. A trace
is required to attribute time among the earlier passes.
